#!/usr/bin/env python3
"""xiot-codegen（Python / controller）的纯 Python 实现。

对应 Java 工程 xiot-core 中 xiot-support-code-generator-python 的
DeviceControllerPythonGenerator：读取产品功能定义（DeviceInstance JSON），
生成 <out>/<组织>/<类型>/<型号>/ 下的控制端设备代码。

为了与 Java 生成结果逐字节一致，这里刻意复刻了：

* Java HashMap 的迭代顺序（服务/属性/动作/事件/参数/描述顺序）；
* SpecTypeUtils / DeviceClazz 的命名规则；
* 各 FreeMarker 模板的空白处理结果（含模板自身的 bug）。

与 Java 版唯一的差异：生成的 import 使用 `jd_xiot_core`（PyPI 包 jd-xiot-core）。

generate() 另有一个可选的 namespace_versions 参数：命中时该设备下的元件统一按
设备版本命名，用来让同一型号的多个版本共存于同一目录（Java 版没有这个能力，
默认不传，因此单版本输出仍与 Java 逐字节一致）。

用法（主要用于调试比对）：

    python3 scripts/xiot_codegen.py --spec <json|dir> --out <dir>
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from decimal import Decimal
from pathlib import Path

# ---------------------------------------------------------------------------
# Java 基础类型模拟
# ---------------------------------------------------------------------------

URNTYPES = {
    "undefined",
    "property",
    "action",
    "event",
    "service",
    "device",
    "group",
    "format",
    "unit",
}

INT_FORMATS = {
    "uint8",
    "uint16",
    "uint32",
    "int8",
    "int16",
    "int32",
    "int64",
    "timestamp",
}

DATA_FORMATS = INT_FORMATS | {
    "bool",
    "float",
    "string",
    "hex",
    "tlv8",
    "combination",
    "array",
}

PYTHON_FORMATS = {
    "bool": "bool",
    "uint8": "int",
    "uint16": "int",
    "uint32": "int",
    "int8": "int",
    "int16": "int",
    "int32": "int",
    "int64": "int",
    "timestamp": "int",
    "float": "float",
    "string": "str",
    "hex": "str",
    "tlv8": "str",
    "combination": "dict",
    "array": "list",
}


class SpecError(RuntimeError):
    pass


def java_string_hash(text: str) -> int:
    h = 0
    for ch in text:
        h = (31 * h + ord(ch)) & 0xFFFFFFFF
    return h


def _java_hash(key) -> int:
    if isinstance(key, str):
        return java_string_hash(key)
    return int(key) & 0xFFFFFFFF


class JavaHashMap:
    """模拟 java.util.HashMap 的迭代顺序（默认容量 16，负载因子 0.75）。"""

    __slots__ = ("_entries", "_index", "_capacity")

    def __init__(self) -> None:
        self._entries: list[list] = []  # [key, value]
        self._index: dict = {}
        self._capacity = 16

    def put(self, key, value) -> None:
        if key in self._index:
            self._entries[self._index[key]][1] = value
            return
        self._index[key] = len(self._entries)
        self._entries.append([key, value])
        if len(self._entries) > int(self._capacity * 0.75):
            self._capacity *= 2

    def get(self, key, default=None):
        index = self._index.get(key)
        if index is None:
            return default
        return self._entries[index][1]

    def __contains__(self, key) -> bool:
        return key in self._index

    def __len__(self) -> int:
        return len(self._entries)

    def values(self) -> list:
        return [value for _, value in self.items()]

    def items(self) -> list:
        capacity = self._capacity
        ordered = []
        for position, (key, value) in enumerate(self._entries):
            h = _java_hash(key)
            spread = (h ^ (h >> 16)) & 0xFFFFFFFF
            ordered.append((spread & (capacity - 1), position, key, value))
        ordered.sort(key=lambda item: (item[0], item[1]))
        return [(key, value) for _, _, key, value in ordered]


# ---------------------------------------------------------------------------
# URN
# ---------------------------------------------------------------------------


class Urn:
    def __init__(self, string: str) -> None:
        self.ns = ""
        self.type_name = "undefined"
        self.name = ""
        self.value = 0
        self.v1modified: str | None = None
        self.v2modified: str | None = None
        self.v2template: str | None = None
        self.organization: str | None = None
        self.model: str | None = None
        self.version = 0
        self.style = "SPEC"
        self.valid = True
        self._parse(string)

    def _fail(self, message: str) -> None:
        self.valid = False
        raise SpecError(message)

    def _parse(self, string: str) -> None:
        a = string.split(":")
        if len(a) < 5:
            self._fail(f"invalid type: {string}")
        if a[0] != "urn" or not a[1] or not a[2] or not a[3] or not a[4]:
            self._fail(f"invalid type: {string}")
        if a[2] not in URNTYPES:
            self._fail(f"invalid type: {string}")

        self.ns = a[1]
        self.type_name = a[2]
        self.name = a[3].lower()
        self.value = int(a[4], 16)

        if len(a) == 5:
            self.style = "SPEC"
        elif len(a) == 6:
            self.style = "V1"
            self.v1modified = a[5].lower()
        elif len(a) == 7:
            self.style = "V2"
            self.v2modified = a[5].lower()
            self.version = int(a[6], 10)
        elif len(a) == 8:
            if a[7].startswith("0000"):
                self.style = "V2_TEMPLATE"
                self.v2modified = a[5].lower()
                self.version = int(a[6], 10)
                self.v2template = a[7].lower()
            else:
                self.style = "XIOT"
                self.organization = a[5].lower()
                self.model = a[6].lower()
                self.version = int(a[7], 10)
                if not self.organization:
                    self._fail("invalid urn, field: organization is empty")
                if not self.model:
                    self._fail("invalid urn, field: model is empty")

    def short_uuid(self) -> str:
        pattern = "%08X" if self.ns.startswith("miot-spec") else "%08x"
        return pattern % self.value

    def __str__(self) -> str:
        if self.style == "SPEC":
            return f"urn:{self.ns}:{self.type_name}:{self.name}:{self.short_uuid()}"
        if self.style == "V1":
            return (
                f"urn:{self.ns}:{self.type_name}:{self.name}:{self.short_uuid()}:"
                f"{self.v1modified}"
            )
        if self.style == "V2":
            return (
                f"urn:{self.ns}:{self.type_name}:{self.name}:{self.short_uuid()}:"
                f"{self.v2modified}:{self.version}"
            )
        if self.style == "V2_TEMPLATE":
            return (
                f"urn:{self.ns}:{self.type_name}:{self.name}:{self.short_uuid()}:"
                f"{self.v2modified}:{self.version}:{self.v2template}"
            )
        if self.style == "XIOT":
            return (
                f"urn:{self.ns}:{self.type_name}:{self.name}:{self.short_uuid()}:"
                f"{self.organization}:{self.model}:{self.version}"
            )
        return ""


# ---------------------------------------------------------------------------
# 命名规则（SpecTypeUtils / DeviceClazz）
# ---------------------------------------------------------------------------


def _java_split(text: str, separator: str) -> list[str]:
    parts = text.split(separator)
    while parts and parts[-1] == "":
        parts.pop()
    if not parts:
        parts = [""]
    return parts


def _fragments(type_name: str, name: str) -> list[str]:
    text = f"{type_name}_{name}".replace("_", "-").replace(".", "-")
    return _java_split(text, "-")


def _sanitize_identifier(text: str) -> str:
    """把不能出现在 Python 标识符中的字符替换为下划线。

    URN 名称偶尔包含空格（如 `brewer-clean- level`），Java 生成器会原样写入，
    产生无法 import 的代码；这里做最小修正。
    """
    return "".join(ch if ("x" + ch).isidentifier() else "_" for ch in text)


def _name_from(type_name: str, name: str, capital: bool) -> str:
    fragments = [_sanitize_identifier(item) for item in _fragments(type_name, name)]
    if capital:
        fragments = [fragment[:1].upper() + fragment[1:] for fragment in fragments]
        return "".join(fragments)
    result = "_".join(fragments)
    if result and result[0].isdigit():
        return "x_" + result
    return result


def get_file_name(type_name: str, name: str, version: int) -> str:
    base = _name_from(type_name, name, capital=False)
    return base if version == 1 else f"{base}_v{version}"


def get_class_name(type_name: str, name: str, version: int) -> str:
    base = _name_from(type_name, name, capital=True)
    return base if version == 1 else f"{base}V{version}"


def get_instance_name(type_name: str, name: str) -> str:
    return _name_from(type_name, name, capital=False)


def _with_digit_prefix(name: str) -> str:
    return "x_" + name if name[:1].isdigit() else name


class DeviceClazz:
    def __init__(self, urn: Urn) -> None:
        if urn.organization is None or urn.model is None:
            raise SpecError(f"设备 URN 不是 xiot 风格，无法确定目录: {urn}")
        self.organization = _sanitize_identifier(urn.organization.replace("-", ""))
        self.type = "_" + _sanitize_identifier(
            urn.name.replace("-", "").replace("_", "")
        )
        self.model = "_" + _sanitize_identifier(
            urn.model.replace("-", "").replace("_", "")
        )
        self.name = get_class_name(urn.type_name, urn.model, urn.version)
        self.file_name = get_file_name(urn.type_name, urn.model, urn.version)
        self.folder = f"{self.organization}/{self.type}/{self.model}"


# ---------------------------------------------------------------------------
# 数据模型
# ---------------------------------------------------------------------------


def decode_description(value) -> JavaHashMap:
    description = JavaHashMap()
    if isinstance(value, str):
        description.put("en-US", value)
    elif isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, str):
                description.put(key, item)
    return description


def decode_access(value) -> set[str]:
    result: set[str] = set()
    if isinstance(value, list):
        for item in value:
            if isinstance(item, str):
                result.add(item)
    return result


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def create_value(fmt: str, raw):
    """对应 DataFormat.createValue；返回 None 表示类型不匹配。"""
    if raw is None:
        return None

    if fmt == "bool":
        if isinstance(raw, bool):
            return raw
        if _is_int(raw):
            return raw == 1
        return None

    if fmt in INT_FORMATS:
        if _is_int(raw):
            return raw
        return None

    if fmt == "float":
        if isinstance(raw, float):
            return raw
        # Vfloat.valueOf 只接受 Float/Double/Integer（Long 不接受）。
        # 注意保留 Integer 原样：模板里打印的是 rawValue()，Java 中
        # 整数入参打印为 "0" 而不是 "0.0"。
        if _is_int(raw) and -(2**31) <= raw <= 2**31 - 1:
            return raw
        return None

    if fmt in ("string", "hex", "tlv8"):
        return raw if isinstance(raw, str) else None

    if fmt == "combination":
        return raw if isinstance(raw, dict) else None

    if fmt == "array":
        return raw if isinstance(raw, list) else None

    return None


class ValueRange:
    def __init__(self, fmt: str, items: list) -> None:
        if len(items) == 2:
            minimum, maximum, step = items[0], items[1], None
        elif len(items) == 3:
            minimum, maximum, step = items[0], items[1], items[2]
        else:
            raise SpecError("value range is null")

        self.format = fmt
        self.min_raw = minimum
        self.max_raw = maximum
        self.step_raw = step
        self.min_value = create_value(fmt, minimum)
        self.max_value = create_value(fmt, maximum)
        if self.min_value is None:
            raise SpecError(f"minValue invalid: {minimum!r}")
        if self.max_value is None:
            raise SpecError(f"maxValue invalid: {maximum!r}")
        if step is not None:
            self.step_value = create_value(fmt, step)
            if self.step_value is None:
                raise SpecError(f"stepValue invalid: {step!r}")
        else:
            self.step_value = None

        if not self._less_equals(self.min_value, self.max_value):
            raise SpecError(f"check(min, max, step) failed: {minimum!r}, {maximum!r}")

    def _less_equals(self, left, right) -> bool:
        if self.format == "hex":
            return int(left, 16) <= int(right, 16)
        return left <= right

    def validate(self, value) -> bool:
        fmt = self.format
        if fmt == "hex":
            try:
                value = int(value, 16)
                minimum = int(self.min_value, 16)
                maximum = int(self.max_value, 16)
                step = int(self.step_value, 16) if self.step_value is not None else None
            except (TypeError, ValueError):
                return False
        else:
            minimum = self.min_value
            maximum = self.max_value
            step = self.step_value

        if value < minimum or value > maximum:
            return False
        if step is None:
            return True

        if fmt == "float":
            return _float_step_valid(value, minimum, step)
        if _is_int(value) and _is_int(minimum) and _is_int(step):
            if _is_int(minimum) and _is_int(maximum) and maximum - minimum > 1_000_000:
                # 避免超大区间遍历（Java 实现是循环；这里等价取模）
                pass
            if step == 0:
                return False
            return (value - minimum) % step == 0
        return False


def _to_long_java(num: float) -> int:
    """Vfloat.toLong 的 Java 实现（含 double->long 截断语义）。"""
    result = int(num * 10000000)  # Java (long) 截断
    return (result + 1) // 10 * 10


def _float_step_valid(value: float, minimum: float, step: float) -> bool:
    min_long = _to_long_java(minimum)
    step_long = _to_long_java(step)
    value_long = _to_long_java(value)
    if step_long == 0:
        return False
    return (value_long - min_long) % step_long == 0


class ValueList:
    def __init__(self, fmt: str, items: list) -> None:
        self.format = fmt
        self.items: list[tuple[object, JavaHashMap]] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            value = create_value(fmt, item.get("value"))
            if value is None:
                raise SpecError("value invalid")
            self.items.append((value, decode_description(item.get("description"))))

    def validate(self, value) -> bool:
        for item_value, _ in self.items:
            if type(item_value) is type(value) and item_value == value:
                return True
        return False


class ValueLength:
    def __init__(self, items: list) -> None:
        minimum = items[0] if len(items) > 0 else None
        maximum = items[1] if len(items) > 1 else None
        if minimum is None or not _is_int(minimum) or minimum < 0:
            raise SpecError(f"minLength invalid: {minimum!r}")
        if maximum is None or not _is_int(maximum) or maximum <= 0:
            raise SpecError(f"maxLength invalid: {maximum!r}")
        if minimum > maximum:
            raise SpecError(f"check(min, max) failed: {minimum}, {maximum}")
        self.min_length = minimum
        self.max_length = maximum

    def validate(self, value) -> bool:
        if not isinstance(value, str):
            return False
        return self.min_length <= len(value) <= self.max_length


class SpecProperty:
    def __init__(self, data: dict) -> None:
        self.iid = int(data.get("iid") or 0)
        self.urn = Urn(data.get("type") or "")
        self.description = decode_description(data.get("description"))
        self.format = data.get("format") or ""
        if self.format not in DATA_FORMATS:
            raise SpecError(f"DataFormat invalid: {self.format!r}")
        self.access = decode_access(data.get("access"))
        self.members: list[int] = []
        self.constraint = None
        self.default = None

        if self.format == "combination":
            members = data.get("members") or []
            self.members = [item for item in members if _is_int(item)]
        elif self.format == "array":
            pass
        else:
            if "value-list" in data and "value-range" in data:
                raise SpecError("value-list & value-range both exist!")
            if "value-list" in data:
                self.constraint = ValueList(self.format, data.get("value-list") or [])
            if "value-range" in data:
                self.constraint = ValueRange(self.format, data.get("value-range") or [])
            if "value-length" in data:
                self.constraint = ValueLength(data.get("value-length") or [])

        self._apply_default(data.get("default-value"))

    def _apply_default(self, raw) -> None:
        if raw is None:
            return
        value = create_value(self.format, raw)
        if value is None:
            return
        if self.constraint is not None and not self.constraint.validate(value):
            return
        self.default = value

    def comment(self) -> str:
        text = self.description.get("zh-CN")
        if text is None or not text.strip():
            text = self.description.get("en-US")
        return text or ""


class SpecArgument:
    def __init__(self, piid: int, minimum: int, maximum: int) -> None:
        self.piid = piid
        self.min_repeat = minimum
        self.max_repeat = maximum


def _decode_arguments(value) -> JavaHashMap:
    arguments = JavaHashMap()
    if isinstance(value, list):
        for item in value:
            if _is_int(item):
                arguments.put(item, SpecArgument(item, 1, 1))
            elif isinstance(item, dict):
                piid = int(item.get("piid") or 0)
                minimum = 0
                maximum = 0
                repeat = item.get("repeat")
                if isinstance(repeat, list) and len(repeat) == 2:
                    minimum = int(repeat[0])
                    maximum = int(repeat[1])
                arguments.put(piid, SpecArgument(piid, minimum, maximum))
    return arguments


class SpecAction:
    def __init__(self, data: dict) -> None:
        self.iid = int(data.get("iid") or -1)
        self.urn = Urn(data.get("type") or "")
        self.description = decode_description(data.get("description"))
        self.arguments_in = _decode_arguments(data.get("in"))
        self.arguments_out = _decode_arguments(data.get("out"))

    def comment(self) -> str:
        text = self.description.get("zh-CN")
        if text is None or not text.strip():
            text = self.description.get("en-US")
        return text or ""


class SpecEvent:
    def __init__(self, data: dict) -> None:
        self.iid = int(data.get("iid") or -1)
        self.urn = Urn(data.get("type") or "")
        self.description = decode_description(data.get("description"))
        self.arguments = _decode_arguments(data.get("arguments"))

    def comment(self) -> str:
        text = self.description.get("zh-CN")
        if text is None or not text.strip():
            text = self.description.get("en-US")
        return text or ""


class SpecService:
    def __init__(self, data: dict) -> None:
        self.iid = int(data.get("iid") or -1)
        self.urn = Urn(data.get("type") or "")
        self.description = decode_description(data.get("description"))
        self.properties = JavaHashMap()
        self.actions = JavaHashMap()
        self.events = JavaHashMap()

        for item in data.get("properties") or []:
            if isinstance(item, dict):
                prop = SpecProperty(item)
                self.properties.put(prop.iid, prop)
        for item in data.get("actions") or []:
            if isinstance(item, dict):
                action = SpecAction(item)
                self.actions.put(action.iid, action)
        for item in data.get("events") or []:
            if isinstance(item, dict):
                event = SpecEvent(item)
                self.events.put(event.iid, event)

    def comment(self) -> str:
        text = self.description.get("zh-CN")
        if text is None or not text.strip():
            text = self.description.get("en-US")
        return text or ""


class SpecDevice:
    def __init__(self, data: dict) -> None:
        self.urn = Urn(data.get("type") or "")
        self.description = decode_description(data.get("description"))
        self.services = JavaHashMap()
        for item in data.get("services") or []:
            if isinstance(item, dict):
                service = SpecService(item)
                self.services.put(service.iid, service)

    def comment(self) -> str:
        text = self.description.get("zh-CN")
        if text is None or not text.strip():
            text = self.description.get("en-US")
        return text or ""


# ---------------------------------------------------------------------------
# FTL 视图对象
# ---------------------------------------------------------------------------


def _repeated_iids(values) -> set[int]:
    repeated: set[int] = set()
    seen: dict[str, int] = {}
    for item in values:
        name = item.urn.name
        if name in seen:
            repeated.add(item.iid)
            repeated.add(seen[name])
        else:
            seen[name] = item.iid
    return repeated


class PropertyView:
    # version 不为 None 时用它替代元件自身 URN 的版本号做命名，
    # 使同一型号的多个版本可以在同一目录下共存（见 generate 的 namespace_versions）。
    def __init__(
        self, prop: SpecProperty, repeated: bool, version: int | None = None
    ) -> None:
        self.prop = prop
        self.repeated = repeated
        self._version = version

    def _name_version(self) -> int:
        version = self._version
        return self.prop.urn.version if version is None else version

    def _type_name(self) -> str:
        urn = self.prop.urn
        return f"{urn.name}{self.prop.iid}" if self.repeated else urn.name

    def file_name(self) -> str:
        urn = self.prop.urn
        name = get_file_name(urn.type_name, self._type_name(), self._name_version())
        return _with_digit_prefix(name)

    def class_name(self) -> str:
        urn = self.prop.urn
        name = get_class_name(urn.type_name, self._type_name(), self._name_version())
        return _with_digit_prefix(name)

    def instance_name(self) -> str:
        urn = self.prop.urn
        name = get_instance_name(urn.type_name, self._type_name())
        return _with_digit_prefix(name)

    def iid(self) -> int:
        return self.prop.iid

    def python_format(self) -> str:
        return PYTHON_FORMATS[self.prop.format]

    def data_format(self) -> str:
        return self.prop.format.upper()

    def combination(self) -> bool:
        return self.prop.format == "combination"

    def has_member(self) -> bool:
        return bool(self.prop.members)

    def members(self) -> list[int]:
        return self.prop.members

    def readable(self) -> bool:
        return "read" in self.prop.access

    def writable(self) -> bool:
        return "write" in self.prop.access

    def notifiable(self) -> bool:
        return "notify" in self.prop.access

    def has_default(self) -> bool:
        return self.prop.default is not None

    def default_literal(self) -> str:
        fmt = self.prop.format
        value = self.prop.default
        if fmt == "bool":
            return "True" if str(value).lower() == "true" else "False"
        if fmt in ("string", "hex", "tlv8"):
            return f'"{value}"'
        return _raw_to_string(fmt, value)

    def comment(self) -> str:
        return self.prop.comment()

    def constraint(self):
        return self.prop.constraint

    def descriptions(self) -> list[tuple[str, str]]:
        return self.prop.description.items()


class ArgumentView(PropertyView):
    def __init__(
        self,
        prop: SpecProperty,
        repeated: bool,
        minimum: int,
        maximum: int,
        version: int | None = None,
    ) -> None:
        super().__init__(prop, repeated, version)
        self.min_repeat = minimum
        self.max_repeat = maximum

    def optional(self) -> bool:
        return self.min_repeat == 0

    def list(self) -> bool:
        return self.max_repeat > 1

    def format_string(self) -> bool:
        return self.python_format() == "str"


class ActionView:
    def __init__(
        self,
        action: SpecAction,
        repeated: bool,
        properties: dict[int, PropertyView],
        version: int | None = None,
    ) -> None:
        self.action = action
        self.repeated = repeated
        self._properties = properties
        self._version = version

    def _name_version(self) -> int:
        version = self._version
        return self.action.urn.version if version is None else version

    def _type_name(self) -> str:
        urn = self.action.urn
        return f"{urn.name}{self.action.iid}" if self.repeated else urn.name

    def file_name(self) -> str:
        urn = self.action.urn
        return get_file_name(urn.type_name, self._type_name(), self._name_version())

    def class_name(self) -> str:
        urn = self.action.urn
        return get_class_name(urn.type_name, self._type_name(), self._name_version())

    def instance_name(self) -> str:
        urn = self.action.urn
        return get_instance_name(urn.type_name, self._type_name())

    def iid(self) -> int:
        return self.action.iid

    def comment(self) -> str:
        return self.action.comment()

    def descriptions(self) -> list[tuple[str, str]]:
        return self.action.description.items()

    def _arguments(self, arguments: JavaHashMap) -> list[ArgumentView]:
        result: list[ArgumentView] = []
        for piid, argument in arguments.items():
            prop = self._properties.get(piid)
            if prop is None:
                print(f"error, argument not found: {piid}", file=sys.stderr)
                continue
            result.append(
                ArgumentView(
                    prop.prop,
                    prop.repeated,
                    argument.min_repeat,
                    argument.max_repeat,
                    self._version,
                )
            )
        return result

    def arguments_in(self) -> list[ArgumentView]:
        return self._arguments(self.action.arguments_in)

    def arguments_out(self) -> list[ArgumentView]:
        return self._arguments(self.action.arguments_out)

    def has_arguments_out(self) -> bool:
        return bool(self.action.arguments_out)

    def arguments_in_for_invoke(self) -> str:
        parts: list[str] = []
        for arg in self.arguments_in():
            if arg.list():
                inner = f"{arg.class_name()}Value" if arg.has_member() else arg.python_format()
                parts.append(f"{arg.instance_name()}s: Optional[list[{inner}]]")
            else:
                inner = f"{arg.class_name()}Value" if arg.has_member() else arg.python_format()
                parts.append(f"{arg.instance_name()}: Optional[{inner}]")
        return ", ".join(parts)


class EventView:
    def __init__(
        self,
        event: SpecEvent,
        repeated: bool,
        properties: dict[int, PropertyView],
        version: int | None = None,
    ) -> None:
        self.event = event
        self.repeated = repeated
        self._properties = properties
        self._version = version

    def _name_version(self) -> int:
        version = self._version
        return self.event.urn.version if version is None else version

    def _type_name(self) -> str:
        urn = self.event.urn
        return f"{urn.name}{self.event.iid}" if self.repeated else urn.name

    def file_name(self) -> str:
        urn = self.event.urn
        return get_file_name(urn.type_name, self._type_name(), self._name_version())

    def class_name(self) -> str:
        urn = self.event.urn
        return get_class_name(urn.type_name, self._type_name(), self._name_version())

    def instance_name(self) -> str:
        urn = self.event.urn
        return get_instance_name(urn.type_name, self._type_name())

    def iid(self) -> int:
        return self.event.iid

    def comment(self) -> str:
        return self.event.comment()

    def descriptions(self) -> list[tuple[str, str]]:
        return self.event.description.items()

    def arguments(self) -> list[ArgumentView]:
        result: list[ArgumentView] = []
        for piid, argument in self.event.arguments.items():
            prop = self._properties.get(piid)
            if prop is None:
                print(f"error, argument not found: {piid}", file=sys.stderr)
                continue
            result.append(
                ArgumentView(
                    prop.prop,
                    prop.repeated,
                    argument.min_repeat,
                    argument.max_repeat,
                    self._version,
                )
            )
        return result

    def observer(self) -> str:
        arguments = self.arguments()
        if not arguments:
            return "Callable[[None], None]"
        parts: list[str] = []
        for arg in arguments:
            argument_type = (
                f"{arg.class_name()}Value" if arg.combination() else arg.python_format()
            )
            if arg.list():
                argument_type = f"list[{argument_type}]"
            if arg.optional():
                argument_type = f"Optional[{argument_type}]"
            parts.append(argument_type)
        return f"Callable[[{', '.join(parts)}], None]"

    def arguments_in_for_event(self) -> str:
        arguments = self.arguments()
        if not arguments:
            return "None"
        return ", ".join(
            f"{arg.instance_name()}s" if arg.list() else arg.instance_name()
            for arg in arguments
        )


class ServiceView:
    def __init__(
        self, service: SpecService, repeated: bool, version: int | None = None
    ) -> None:
        self.service = service
        self.repeated = repeated
        self._version = version
        self._property_views: list[PropertyView] = []
        repeated_props = _repeated_iids(service.properties.values())
        for prop in service.properties.values():
            self._property_views.append(
                PropertyView(prop, prop.iid in repeated_props, version)
            )
        self._property_map = {view.iid(): view for view in self._property_views}

        repeated_actions = _repeated_iids(service.actions.values())
        self._action_views = [
            ActionView(action, action.iid in repeated_actions, self._property_map, version)
            for action in service.actions.values()
        ]

        repeated_events = _repeated_iids(service.events.values())
        self._event_views = [
            EventView(event, event.iid in repeated_events, self._property_map, version)
            for event in service.events.values()
        ]

    def _type_name(self) -> str:
        urn = self.service.urn
        return f"{urn.name}{self.service.iid}" if self.repeated else urn.name

    def folder_name(self) -> str:
        return "_" + _sanitize_identifier(self._type_name().replace("-", ""))

    def file_name(self) -> str:
        urn = self.service.urn
        version = urn.version if self._version is None else self._version
        return get_file_name(urn.type_name, self._type_name(), version)

    def class_name(self) -> str:
        urn = self.service.urn
        if self._version is not None:
            return get_class_name(urn.type_name, self._type_name(), self._version)
        version = urn.version
        for prop in self.service.properties.values():
            version = max(version, prop.urn.version)
        for action in self.service.actions.values():
            version = max(version, action.urn.version)
        for event in self.service.events.values():
            version = max(version, event.urn.version)
        return get_class_name(urn.type_name, self._type_name(), version)

    def iid(self) -> int:
        return self.service.iid

    def service_type(self) -> str:
        return str(self.service.urn)

    def comment(self) -> str:
        return self.service.comment()

    def descriptions(self) -> list[tuple[str, str]]:
        return self.service.description.items()

    def properties(self) -> list[PropertyView]:
        return self._property_views

    def actions(self) -> list[ActionView]:
        return self._action_views

    def events(self) -> list[EventView]:
        return self._event_views

    def member_properties(self, prop: PropertyView) -> list[PropertyView]:
        result: list[PropertyView] = []
        for iid in prop.members():
            member = self._property_map.get(iid)
            if member is not None:
                result.append(member)
        return result


class DeviceView:
    def __init__(self, device: SpecDevice, version: int | None = None) -> None:
        self.device = device
        self.clazz = DeviceClazz(device.urn)
        repeated = _repeated_iids(device.services.values())
        self._services = [
            ServiceView(service, service.iid in repeated, version)
            for service in device.services.values()
        ]

    def services(self) -> list[ServiceView]:
        return self._services

    def comment(self) -> str:
        return self.device.comment()

    def descriptions(self) -> list[tuple[str, str]]:
        return self.device.description.items()


# ---------------------------------------------------------------------------
# 值格式化
# ---------------------------------------------------------------------------


def _raw_to_string(fmt: str, value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        return _java_double_string(value)
    return str(value)


def _java_double_string(value: float) -> str:
    # FreeMarker 的 "computer" 数字格式：按 Java Double.toString 得到十进制串，
    # 去掉末尾多余的 0，再用普通十进制（不用科学计数法）输出。
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "Infinity" if value > 0 else "-Infinity"
    if value == 0.0:
        return "0"
    decimal = Decimal(repr(float(value))).normalize()
    return format(decimal, "f")


# ---------------------------------------------------------------------------
# 模板渲染
# ---------------------------------------------------------------------------


def _render(lines: list[str]) -> str:
    return "".join(line + "\n" for line in lines)


def render_device(view: DeviceView) -> str:
    clazz = view.clazz
    lines: list[str] = []
    lines.append("from ....device_mapping import register_device")
    lines.append("")
    lines.append("from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType")
    lines.append(
        "from jd_xiot_core.support.typedef.controller.device_controller import DeviceController"
    )
    lines.append("")
    for service in view.services():
        lines.append(
            f"from .{service.folder_name()}.{service.file_name()} import {service.class_name()}"
        )
    lines.append("")
    lines.append(f"# {view.comment()}")
    lines.append("@register_device")
    lines.append(f"class {clazz.name}(DeviceController):")
    lines.append(f'    TYPE: str = "{view.device.urn}"')
    lines.append("")
    lines.append("    def __init__(self):")
    lines.append("        super().__init__(DeviceType(string = self.TYPE))")
    lines.append("")
    for name, value in view.descriptions():
        lines.append(f'        self.description["{name}"] = "{value}"')
    lines.append("")
    for service in view.services():
        lines.append(
            f"        self.services[{service.class_name()}.IID] = {service.class_name()}()"
        )
    lines.append("")
    for service in view.services():
        lines.append(f"    # {service.comment()}")
        lines.append(f"    def {service.file_name()}(self) -> {service.class_name()}:")
        lines.append(
            f"        return self.services[{service.class_name()}.IID] # type: ignore[no-any-return]"
        )
        lines.append("")
    return _render(lines)


def render_service(view: ServiceView, member_properties) -> str:
    class_name = view.class_name()
    lines: list[str] = []
    lines.append("from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType")
    lines.append(
        "from jd_xiot_core.support.typedef.controller.service_controller import ServiceController"
    )
    lines.append("")

    for action in view.actions():
        if action.class_name() != class_name:
            lines.append(f"from .actions.{action.file_name()} import {action.class_name()}")
        else:
            lines.append(
                f"from .actions.{action.file_name()} import {action.class_name()} as Action{action.class_name()}"
            )
    lines.append("")

    for event in view.events():
        if event.class_name() != class_name:
            lines.append(f"from .events.{event.file_name()} import {event.class_name()}")
        else:
            lines.append(
                f"from .events.{event.file_name()} import {event.class_name()} as Event{event.class_name()}"
            )
    lines.append("")

    for prop in view.properties():
        if prop.class_name() != class_name:
            lines.append(f"from .properties.{prop.file_name()} import {prop.class_name()}")
        else:
            lines.append(
                f"from .properties.{prop.file_name()} import {prop.class_name()} as Property{prop.class_name()}"
            )
    lines.append("")

    lines.append(f"# {view.comment()}")
    lines.append(f"class {class_name}(ServiceController):")
    lines.append(f"    IID: int = {view.iid()}")
    lines.append(f'    TYPE: str = "{view.service_type()}"')
    lines.append("")
    lines.append("    def __init__(self):")
    lines.append("        super().__init__(self.IID, ServiceType(string = self.TYPE))")
    lines.append("")
    for name, value in view.descriptions():
        lines.append(f'        self.description["{name}"] = "{value}"')
    lines.append("")

    for prop in view.properties():
        if prop.class_name() != class_name:
            lines.append(f"        self.properties[{prop.class_name()}.IID] = {prop.class_name()}()")
        else:
            lines.append(
                f"        self.properties[Property{prop.class_name()}.IID] = Property{prop.class_name()}()"
            )
    lines.append("")

    for action in view.actions():
        if action.class_name() != class_name:
            lines.append(f"        self.actions[{action.class_name()}.IID] = {action.class_name()}()")
        else:
            lines.append(
                f"        self.actions[Action{action.class_name()}.IID] = Action{action.class_name()}()"
            )
    lines.append("")

    for event in view.events():
        if event.class_name() != class_name:
            lines.append(f"        self.events[{event.class_name()}.IID] = {event.class_name()}()")
        else:
            lines.append(
                f"        self.events[Event{event.class_name()}.IID] = Event{event.class_name()}()"
            )
    lines.append("")

    for prop in view.properties():
        lines.append(f"    # {prop.comment()}")
        if prop.class_name() != class_name:
            lines.append(f"    def {prop.file_name()}(self) -> {prop.class_name()}:")
            lines.append(
                f"        return self.properties[{prop.class_name()}.IID] # type: ignore[no-any-return]"
            )
        else:
            lines.append(f"    def {prop.file_name()}(self) -> Property{prop.class_name()}:")
            lines.append(
                f"        return self.properties[Property{prop.class_name()}.IID] # type: ignore[no-any-return]"
            )
        lines.append("")
    lines.append("")

    for action in view.actions():
        lines.append(f"    # {action.comment()}")
        if action.class_name() != class_name:
            lines.append(f"    def {action.file_name()}(self) -> {action.class_name()}:")
            lines.append(
                f"        return self.actions[{action.class_name()}.IID] # type: ignore[no-any-return]"
            )
        else:
            lines.append(f"    def {action.file_name()}(self) -> Action{action.class_name()}:")
            lines.append(
                f"        return self.actions[Action{action.class_name()}.IID] # type: ignore[no-any-return]"
            )
        lines.append("")
    lines.append("")

    for event in view.events():
        lines.append(f"    # {event.comment()}")
        if event.class_name() != class_name:
            lines.append(f"    def {event.file_name()}(self) -> {event.class_name()}:")
            lines.append(
                f"        return self.events[{event.class_name()}.IID] # type: ignore[no-any-return]"
            )
        else:
            lines.append(f"    def {event.file_name()}(self) -> Event{event.class_name()}:")
            lines.append(
                f"        return self.events[Event{event.class_name()}.IID] # type: ignore[no-any-return]"
            )
        lines.append("")

    return _render(lines)


def render_property(prop: PropertyView, members: list[PropertyView]) -> str:
    combo = prop.combination()
    lines: list[str] = []
    lines.append("from typing import Optional, Dict")
    lines.append("")
    lines.append("from jd_xiot_core.spec.typedef.definition.property.access import Access")
    lines.append(
        "from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat"
    )
    if combo:
        lines.append(
            "from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination"
        )
    lines.append(
        "from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange"
    )
    lines.append("from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList")
    lines.append(
        "from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition"
    )
    lines.append(
        "from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType"
    )
    lines.append(
        "from jd_xiot_core.support.typedef.controller.property_controller import PropertyController"
    )
    lines.append("")
    if combo:
        for member in members:
            lines.append(f"from .{member.file_name()} import {member.class_name()}")
    lines.append("")

    if combo:
        lines.append(f"class {prop.class_name()}Value:")
        for member in members:
            lines.append(
                f"    {member.instance_name()}: {member.class_name()} = {member.class_name()}()"
            )
        lines.append("")
        lines.append("    def __init__(self, value: Optional[Dict[int, object]]) -> None:")
        lines.append("        if value is not None:")
        for member in members:
            lines.append(
                f"            self.{member.instance_name()}.put_value(value[{member.class_name()}.IID])"
            )
        lines.append("        return")
        lines.append("")
        lines.append("    def to_map(self) -> Dict[int, object]:")
        lines.append("        _map: Dict[int, object] = {")
        for member in members:
            if member.combination():
                lines.append(
                    f"            {member.class_name()}.IID: self.{member.instance_name()}.to_map(self.{member.instance_name()}.get_value()),"
                )
            else:
                lines.append(
                    f"            {member.class_name()}.IID: self.{member.instance_name()}.get_value(),"
                )
        lines.append("        }")
        lines.append("        return _map")
    lines.append("")

    lines.append(f"# {prop.comment()}")
    if combo:
        lines.append(f"class {prop.class_name()}(PropertyController[{prop.class_name()}Value]):")
    else:
        lines.append(f"class {prop.class_name()}(PropertyController[{prop.python_format()}]):")
    lines.append(f"    IID: int = {prop.iid()}")
    lines.append(f'    TYPE: str = "{prop.prop.urn}"')
    lines.append("")
    lines.append("    def __init__(self):")
    lines.append("        super().__init__(")
    lines.append("            iid = self.IID,")
    lines.append("            type_ = PropertyType(string = self.TYPE),")
    lines.append(
        "            access = Access(readable=%s, writable=%s, notifiable=%s),"
        % (prop.readable(), prop.writable(), prop.notifiable())
    )
    lines.append(f"            fmt = DataFormat.{prop.data_format()}")
    lines.append("        )")
    for name, value in prop.descriptions():
        lines.append(f'        self.description["{name}"] = "{value}"')
    lines.append("")

    constraint = prop.constraint()
    if isinstance(constraint, ValueRange):
        lines.append(f"        self.constraint_value = ValueRange(DataFormat.{prop.data_format()},")
        lines.append(f"            min_ = {_raw_to_string(prop.prop.format, constraint.min_value)},")
        lines.append(f"            max_ = {_raw_to_string(prop.prop.format, constraint.max_value)},")
        if constraint.step_value is None:
            lines.append("            step_ = 1")
        else:
            lines.append(
                f"            step_ = {_raw_to_string(prop.prop.format, constraint.step_value)}"
            )
        lines.append("        )")
    elif isinstance(constraint, ValueList):
        lines.append(f"        value_list: list[ValueDefinition[{prop.python_format()}]] = []")
        for index, (value, description) in enumerate(constraint.items):
            lines.append(f"        desc_{index}: Dict[str, str] = {{")
            for name, text in description.items():
                lines.append(f'            "{name}": "{text}",')
            lines.append("        }")
            lines.append(
                f"        value_list.append(ValueDefinition(fmt = DataFormat.{prop.data_format()}, "
                f"raw_value = {_raw_to_string(prop.prop.format, value)}, description = desc_{index}))"
            )
            lines.append("")
        lines.append("        self.constraint_value = ValueList(value_list)")
    lines.append("")

    if prop.has_default():
        lines.append(f"        self.defaultValue = {prop.default_literal()}")
    lines.append("")

    if combo:
        lines.append(
            f"    def to_map(self, value: Optional[{prop.class_name()}Value]) -> Dict[int, object]:"
        )
        lines.append("        if value is not None:")
        lines.append("            return value.to_map()")
        lines.append("        return {}")

    return _render(lines)


def render_action(action: ActionView) -> str:
    arguments_in = action.arguments_in()
    arguments_out = action.arguments_out()
    has_out = action.has_arguments_out()
    lines: list[str] = []
    lines.append("from typing import Optional, Dict")
    lines.append("")
    lines.append(
        "from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper"
    )
    lines.append(
        "from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation"
    )
    lines.append("from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType")
    lines.append(
        "from jd_xiot_core.support.typedef.controller.action_controller import ActionController"
    )
    lines.append("")
    for arg in arguments_in:
        lines.append(f"from ..properties.{arg.file_name()} import {arg.class_name()}")
        if arg.combination():
            lines.append(
                f"from ..properties.{arg.file_name()} import {arg.class_name()}Value"
            )
    lines.append("")
    for arg in arguments_out:
        lines.append(f"from ..properties.{arg.file_name()} import {arg.class_name()}")
        if arg.combination():
            lines.append(
                f"from ..properties.{arg.file_name()} import {arg.class_name()}Value"
            )
    lines.append("")
    lines.append("import logging")
    lines.append("")
    lines.append("_LOGGER = logging.getLogger(__name__)")
    lines.append("")
    lines.append(f"# {action.comment()}")
    lines.append(f"class {action.class_name()}(ActionController):")
    lines.append(f"    IID: int = {action.iid()}")
    lines.append(f'    TYPE: str = "{action.action.urn}"')
    lines.append("")
    lines.append("    def __init__(self):")
    lines.append("        super().__init__(self.IID, ActionType(string = self.TYPE))")
    for name, value in action.descriptions():
        lines.append(f'        self.description["{name}"] = "{value}"')
    lines.append("")

    if has_out:
        lines.append("    # Action 出参")
        lines.append("    class Result:")
        for arg in arguments_out:
            if arg.list():
                lines.append(f"        # {arg.comment()}列表")
                if arg.has_member():
                    lines.append(f"        {arg.instance_name()}s: list[{arg.class_name()}Value]")
                else:
                    lines.append(f"        {arg.instance_name()}s: list[{arg.python_format()}]")
            else:
                lines.append(f"        # {arg.comment()}")
                if arg.has_member():
                    lines.append(f"        {arg.instance_name()}: {arg.class_name()}Value")
                else:
                    lines.append(f"        {arg.instance_name()}: {arg.python_format()}")
        lines.append("")
        lines.append("        def __init__(self, result: Dict[int, ArgumentOperation]):")
        for arg in arguments_out:
            lines.append(
                f"            _{arg.iid()}: Optional[ArgumentOperation] = result[{arg.class_name()}.IID]"
            )
            lines.append(f"            if _{arg.iid()} is not None:")
            if arg.list():
                if arg.format_string():
                    lines.append(
                        f"                self.{arg.instance_name()}s = "
                        f"[{arg.python_format()}(item) for item in _{arg.iid()}.values]"
                    )
                elif arg.python_format() != "dict":
                    lines.append(
                        f"                self.{arg.instance_name()}s = "
                        f"[{arg.python_format()}(str(item)) for item in _{arg.iid()}.values]"
                    )
                else:
                    if arg.has_member():
                        lines.append(
                            f"                self.{arg.instance_name()}s = "
                            f"[{arg.class_name()}Value(value=v) for v in _{arg.iid()}.values "
                            f"if isinstance(v, dict)]"
                        )
                    else:
                        lines.append(
                            f"                self.{arg.instance_name()}s = list[_{arg.iid()}.values()]"
                        )
            else:
                lines.append(f"                v = _{arg.iid()}.values[0]")
                if arg.format_string():
                    lines.append(f"                if isinstance(v, {arg.python_format()}):")
                    lines.append(f"                    self.{arg.instance_name()} = v")
                elif arg.python_format() != "dict":
                    lines.append(f"                if isinstance(v, {arg.python_format()}):")
                    lines.append(f"                    self.{arg.instance_name()} = v")
                else:
                    if arg.has_member():
                        lines.append("                if isinstance(v, dict):")
                        lines.append(
                            f"                    self.{arg.instance_name()} = {arg.class_name()}Value(v)"
                        )
                    else:
                        lines.append(
                            f"                    self.{arg.instance_name()} = "
                            f"{arg.python_format()}.valueOf(_{arg.iid()}.values().get(0).toString())"
                        )
            lines.append("            else:")
            lines.append(
                f'                _LOGGER.error("result error, not found: %s.IID}}", {arg.class_name()})'
            )
            lines.append("")
        lines.append("            return")
    lines.append("")

    lines.append("    # 执行 Action 调用")
    if has_out:
        lines.append(f"    async def invoke(self, {action.arguments_in_for_invoke()}) -> Result:")
    else:
        lines.append(f"    async def invoke(self, {action.arguments_in_for_invoke()}):")
    lines.append("        arguments: Dict[int, ArgumentOperation] = {}")
    for arg in arguments_in:
        lines.append("")
        suffix = "s" if arg.list() else ""
        name = arg.instance_name()
        if arg.optional():
            lines.append(f"        if {name}{suffix} is None:")
            if arg.list():
                if arg.has_member():
                    lines.append(
                        f"            arguments[{arg.class_name()}.IID] = ArgumentOperation("
                        f"{arg.class_name()}.IID, values = {name}s.stream().map("
                        f"{arg.class_name()}Value::toMap).collect(Collectors.toList())))"
                    )
                else:
                    lines.append(
                        f"            arguments[{arg.class_name()}.IID] = ArgumentOperation("
                        f"{arg.class_name()}.IID, values = {name}s))"
                    )
            else:
                if arg.has_member():
                    lines.append(
                        f"            arguments[{arg.class_name()}.IID] = ArgumentOperation("
                        f"{arg.class_name()}.IID, value = {name}.to_map()))"
                    )
                else:
                    lines.append(
                        f"            arguments[{arg.class_name()}.IID] = ArgumentOperation("
                        f"{arg.class_name()}.IID, value = {name})"
                    )
        else:
            condition = f"{name}{suffix} is None"
            if arg.list():
                condition += f" or len({name}s) == 0"
            lines.append(f"        if {condition}:")
            lines.append(f'            raise ValueError("参数{name}{suffix}不能为空")')
            if arg.list():
                if arg.has_member():
                    lines.append(
                        f"        arguments[{arg.class_name()}.IID] = ArgumentOperation(piid = "
                        f"{arg.class_name()}.IID, values = {name}s.stream().map("
                        f"{arg.class_name()}Value::toMap).collect(Collectors.toList())))"
                    )
                else:
                    lines.append(
                        f"        arguments[{arg.class_name()}.IID] = ArgumentOperation(piid = "
                        f"{arg.class_name()}.IID, values = {name}s)"
                    )
            else:
                if arg.has_member():
                    lines.append(
                        f"        arguments[{arg.class_name()}.IID] = ArgumentOperation(piid = "
                        f"{arg.class_name()}.IID, value = {name}.to_map())"
                    )
                else:
                    lines.append(
                        f"        arguments[{arg.class_name()}.IID] = ArgumentOperation(piid = "
                        f"{arg.class_name()}.IID, value = {name})"
                    )
    lines.append("")
    lines.append("        invocation: Optional[ActionInvokerWrapper] = self.invoker")
    lines.append("        if invocation is None:")
    lines.append('            raise ValueError("invoker is None")')
    lines.append("")
    if has_out:
        lines.append(
            "        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)"
        )
        lines.append(f"        return {action.class_name()}.Result(out)")
    else:
        lines.append("        await invocation.call(self.iid, arguments)")
    return _render(lines)


def render_event(event: EventView) -> str:
    arguments = event.arguments()
    lines: list[str] = []
    lines.append("from typing import Optional, Callable")
    lines.append("")
    lines.append("from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType")
    lines.append(
        "from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation"
    )
    lines.append("from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation")
    lines.append(
        "from jd_xiot_core.support.typedef.controller.event_controller import EventController"
    )
    lines.append("")
    for arg in arguments:
        lines.append(f"from ..properties.{arg.file_name()} import {arg.class_name()}")
        if arg.combination():
            lines.append(f"from ..properties.{arg.file_name()} import {arg.class_name()}Value")
    lines.append("")
    lines.append(f"# {event.comment()}")
    lines.append(f"class {event.class_name()}(EventController):")
    lines.append(f"    IID: int = {event.iid()}")
    lines.append(f'    TYPE: str = "{event.event.urn}"')
    lines.append("")
    lines.append("    def __init__(self):")
    lines.append("        super().__init__(self.IID, EventType(string = self.TYPE))")
    lines.append("")
    for name, value in event.descriptions():
        lines.append(f'        self.description["{name}"] = "{value}"')
    lines.append("")
    lines.append(f"        self._observer: {event.observer()} | None = None")
    lines.append("")
    lines.append("    def handle_event_occurred(self, o: EventOperation) -> None:")
    lines.append("        if self._observer is not None:")
    for arg in arguments:
        if arg.combination():
            if arg.list():
                lines.append(
                    f"            {arg.instance_name()}s: list[{arg.class_name()}Value]"
                    f"  = self.__{arg.instance_name()}s(o)"
                )
            else:
                lines.append(
                    f"            {arg.instance_name()} = self.__{arg.instance_name()}(o)"
                )
        else:
            if arg.list():
                lines.append(
                    f"            {arg.instance_name()}s: list[{arg.python_format()}]"
                    f" = self.__{arg.instance_name()}s(o)"
                )
            else:
                lines.append(
                    f"            {arg.instance_name()} = self.__{arg.instance_name()}(o)"
                )
    lines.append(f"            self._observer({event.arguments_in_for_event()})")
    lines.append("")
    lines.append(f"    def observer(self, observer: {event.observer()}) -> None:")
    lines.append("        self._observer = observer")
    lines.append("")

    for arg in arguments:
        name = arg.instance_name()
        class_name = arg.class_name()
        iid = f"{class_name}.IID"
        if arg.combination():
            if arg.list():
                lines.append("    @staticmethod")
                lines.append(
                    f"    def __{name}s(o: EventOperation) -> list[{class_name}Value]:"
                )
                lines.append(f"        argument: ArgumentOperation = o.arguments[{iid}]")
                lines.append("        if argument is None:")
                lines.append(
                    f'            raise ValueError("argument not found: " + str({iid}))'
                )
                lines.append("")
                lines.append("        objects: list[object] = argument.values")
                lines.append("        if len(objects) == 0:")
                lines.append(
                    f'            raise ValueError("argument values is empty: " + str({iid}))'
                )
                lines.append("")
                lines.append(f"        values: list[{class_name}Value] = []")
                lines.append("        for item in objects:")
                lines.append("            if isinstance(item, dict):")
                lines.append(f"                values.append({class_name}Value(item))")
                lines.append("            else:")
                lines.append(
                    '                _LOGGER.error("argument value invalid: %s", type(item).__name__)'
                )
                lines.append("")
                lines.append("        return values")
            else:
                lines.append("    @staticmethod")
                if arg.optional():
                    lines.append(
                        f"    def __{name}(o: EventOperation) -> Optional[{class_name}Value]:"
                    )
                else:
                    lines.append(
                        f"    def __{name}(o: EventOperation) -> {class_name}Value:"
                    )
                lines.append(f"        argument: ArgumentOperation = o.arguments[{iid}]")
                lines.append("        if argument is None:")
                if arg.optional():
                    lines.append("            return None")
                else:
                    lines.append(
                        f'            raise ValueError("argument not found: " + str({iid}))'
                    )
                lines.append("")
                lines.append("        objects: list[object] = argument.values")
                lines.append("        if len(objects) == 0:")
                lines.append(
                    f'            raise ValueError("argument values is empty: " + str({iid}))'
                )
                lines.append("")
                lines.append("        # max: 1")
                lines.append("        if len(objects) > 1:")
                lines.append(
                    f'            raise ValueError("argument values.size > 1: " + str({iid}))'
                )
                lines.append("")
                lines.append("        value: object = objects[0]")
                lines.append("        if (! (value instanceof Map):")
                lines.append(
                    '            raise ValueError("argument value invalid: " + value.getClass().getName())'
                )
                lines.append("")
                lines.append(f"        return new {class_name}Value((Dict<int, Object>)value)")
        else:
            if arg.list():
                lines.append("    @staticmethod")
                lines.append(
                    f"    def __{name}s(o: EventOperation) -> list[{arg.python_format()}]:"
                )
                lines.append(
                    f"        argument: Optional[ArgumentOperation] = o.arguments[{iid}]"
                )
                lines.append("        if argument is None:")
                lines.append(
                    f'            raise ValueError("argument not found: " + str({iid}))'
                )
                lines.append("")
                lines.append("        objects: list[object] = argument.values")
                lines.append("        if len(objects) == 0:")
                lines.append(
                    f'            raise ValueError("argument values is empty: " + str({iid}))'
                )
                lines.append("")
                lines.append(f"        values: list[{arg.python_format()}] = []")
                lines.append("")
                lines.append("        for o in objects:")
                lines.append(f"            if isinstance(o, {arg.python_format()}):")
                lines.append(
                    f"                values.append({arg.python_format()}(o))"
                )
                lines.append("            else:")
                lines.append(
                    '                _LOGGER.error("argument value invalid: %", type(o).__name__)'
                )
                lines.append("")
                lines.append("        return values")
            else:
                lines.append("    @staticmethod")
                if arg.optional():
                    lines.append(
                        f"    def __{name}(o: EventOperation) -> Optional[{arg.python_format()}] :"
                    )
                else:
                    lines.append(
                        f"    def __{name}(o: EventOperation) -> {arg.python_format()} :"
                    )
                lines.append(f"        argument: ArgumentOperation = o.arguments[{iid}]")
                lines.append("        if argument is None:")
                if arg.optional():
                    lines.append("            return None")
                else:
                    lines.append(
                        f'            raise ValueError("argument not found: " + str({iid}))'
                    )
                lines.append("")
                lines.append("        objects: list[object] = argument.values")
                lines.append("        if len(objects) == 0:")
                lines.append(
                    f'            raise ValueError("argument values is empty: " + str({iid}))'
                )
                lines.append("")
                lines.append("        # max: 1")
                lines.append("        if len(objects) > 1:")
                lines.append(
                    f'            raise ValueError("argument values.size > 1: " + str({iid}))'
                )
                lines.append("")
                lines.append("        value: object = objects[0]")
                lines.append(
                    f"        if not isinstance(value, {arg.python_format()}):"
                )
                lines.append(
                    '            raise TypeError(f"Expected int, got {type(value).__name__}")'
                )
                lines.append("")
                lines.append("        return value")
        lines.append("")

    return _render(lines)


DEVICE_MAPPING_PY = (
    '"""JD xIoT 设备类注册接口.\n'
    "\n"
    "用于统一注册各类京东智能设备类到 device_mapping 中\n"
    '"""\n'
    "\n"
    "from typing import Optional\n"
    "\n"
    "import logging\n"
    "\n"
    "from jd_xiot_core.support.typedef.controller.device_controller import DeviceController\n"
    "\n"
    "_LOGGER = logging.getLogger(__name__)\n"
    "\n"
    "_registry: dict[str, type[DeviceController]] = {}\n"
    "\n"
    "def register_device(cls):\n"
    '    """注册设备类到设备映射注册表中.\n'
    "\n"
    "    Args:\n"
    "        cls: 待注册的设备控制器类，需包含 TYPE 类属性\n"
    "\n"
    "    Returns:\n"
    "        传入的设备控制器类\n"
    '    """\n'
    '    _LOGGER.info("Register Device: %s", cls.TYPE)\n'
    "    _registry[cls.TYPE] = cls\n"
    "    return cls\n"
    "\n"
    "def create_device_controller(device_type: str, *args, **kwargs) -> Optional[DeviceController]:\n"
    '    """根据 TYPE 字符串创建设备实例.\n'
    "\n"
    "    Args:\n"
    "        device_type: 设备类型字符串\n"
    "        *args: 设备类初始化位置参数\n"
    "        **kwargs: 设备类初始化关键字参数\n"
    "\n"
    "    Returns:\n"
    "        初始化后的设备控制器实例，若设备类型不存在则返回 None\n"
    '    """\n'
    '    _LOGGER.info("Create Device Controller: %s (device classes: %d)", device_type, len(_registry))\n'
    "    device_class = _registry.get(device_type)\n"
    "    if device_class is None:\n"
    '        _LOGGER.info("Unknown device type: %s", device_type)\n'
    "        return None\n"
    "    else:\n"
    "        return device_class(*args, **kwargs)"
)

ORGANIZATION_INIT_PY = '"""Device class."""\n'


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def generate(
    instances: list[dict],
    out_root: Path,
    namespace_versions: dict[str, int] | None = None,
) -> list[tuple[str, str]]:
    """生成设备代码，返回 [(module, class), ...]（按输入顺序）。

    namespace_versions 以设备 URN 为键、版本号为值。命中时该设备下的服务/属性/
    动作/事件统一用这个版本号命名（而不用各自 URN 里的版本号），使同一型号的
    多个版本可以落在同一目录而不互相覆盖。键未命中时保持与 xiot-codegen 一致
    的命名。
    """
    out_root = Path(out_root)
    out_root.mkdir(parents=True, exist_ok=True)
    _write(out_root / "device_mapping.py", DEVICE_MAPPING_PY)

    namespace_versions = namespace_versions or {}
    entries: list[tuple[str, str]] = []
    for data in instances:
        device = SpecDevice(data)
        # 先按规范化后的 URN 查找，再退回原始 type 字段（大小写可能不同）。
        version = namespace_versions.get(str(device.urn))
        if version is None:
            version = namespace_versions.get(str(data.get("type") or ""))
        view = DeviceView(device, version)
        clazz = view.clazz

        organization_dir = out_root / clazz.organization
        type_dir = organization_dir / clazz.type
        model_dir = type_dir / clazz.model

        _write(organization_dir / "__init__.py", ORGANIZATION_INIT_PY)
        _write(type_dir / "__init__.py", "")
        _write(model_dir / "__init__.py", "")
        _write(model_dir / f"{clazz.file_name}.py", render_device(view))

        for service in view.services():
            service_dir = model_dir / service.folder_name()
            _write(service_dir / "__init__.py", "")
            _write(
                service_dir / f"{service.file_name()}.py",
                render_service(service, service.properties()),
            )

            properties_dir = service_dir / "properties"
            actions_dir = service_dir / "actions"
            events_dir = service_dir / "events"
            if service.properties():
                _write(properties_dir / "__init__.py", "")
            for prop in service.properties():
                _write(
                    properties_dir / f"{prop.file_name()}.py",
                    render_property(prop, service.member_properties(prop)),
                )
            if service.actions():
                _write(actions_dir / "__init__.py", "")
            for action in service.actions():
                _write(actions_dir / f"{action.file_name()}.py", render_action(action))
            if service.events():
                _write(events_dir / "__init__.py", "")
            for event in service.events():
                _write(events_dir / f"{event.file_name()}.py", render_event(event))

        module = ".".join(
            [clazz.organization, clazz.type, clazz.model, clazz.file_name]
        )
        entries.append((module, clazz.name))

    return entries


def load_specs(spec: Path) -> list[dict]:
    if spec.is_dir():
        specs = []
        for path in sorted(spec.glob("*.json")):
            specs.append(json.loads(path.read_text(encoding="utf-8")))
        return specs
    return [json.loads(spec.read_text(encoding="utf-8"))]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成 Python 控制端设备代码")
    parser.add_argument("--spec", required=True, type=Path, help="spec JSON 文件或目录")
    parser.add_argument("--out", required=True, type=Path, help="输出根目录")
    args = parser.parse_args(argv)

    entries = generate(load_specs(args.spec), args.out)
    for module, class_name in entries:
        print(f"{module} -> {class_name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
