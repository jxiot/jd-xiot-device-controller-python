#!/usr/bin/env python3
"""从京东 xIoT API 拉取产品功能定义并重新生成控制端设备代码。

流程：
    1. 调用京东 Joy API 的 V1_xiot_getProducts 拉取全部产品；
    2. 按 lifecycle 过滤产品下的功能定义（instance）；
    3. 调用 V1_xiot_getInstance 逐个拉取功能定义；
    4. 用内置的 xiot_codegen 模块生成 Python 控制端代码（与
       xiot-support-code-generator-python 的输出逐字节一致，无需安装 Java CLI；
       同一型号有多个版本时会把各版本一起生成，见 plan_namespace_versions）；
    5. 删除目标包下的旧设备代码并写入新代码，同时重建 __init__.py 注册文件；
    6. 重新生成设备类型清单文档（默认 DEVICES.md），列举当前生成的 device type。

用法示例：
    ./update                                  # 只生成已上线（released）设备
    ./update lifecycle=development,preview,released
    ./update --lifecycle published --dry-run  # published 是 released 的别名
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from xiot_codegen import generate

# ---------------------------------------------------------------------------
# 默认配置（与 IDEA 插件访问京东 API 的方式一致）
# ---------------------------------------------------------------------------

DEFAULT_HOST = "api.m.jd.com"
DEFAULT_APPID = "product-simulator"
DEFAULT_SECRET = "00f9a2e96f4e40a194f11f968e47ce5c"

# 京东 API 实际使用的 lifecycle 取值
LIFECYCLES = ("development", "preview", "released")
# 用户可能使用的别名
LIFECYCLE_ALIASES = {
    "published": "released",
    "release": "released",
    "online": "released",
    "dev": "development",
    "pre": "preview",
}
DEFAULT_LIFECYCLES = ("released",)

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = REPO_ROOT / "src" / "jd_xiot_device_controller"
DEFAULT_DOC = REPO_ROOT / "DEVICES.md"


def log(message: str) -> None:
    print(message, file=sys.stderr)


class JoyApiError(RuntimeError):
    def __init__(self, function_id: str, code: str | None, message: str | None) -> None:
        self.function_id = function_id
        self.code = code
        self.message = message
        super().__init__(f"{function_id} 调用失败: code={code!r} message={message!r}")


class JoyClient:
    """京东 Joy API 客户端（HMAC-SHA256 签名）。"""

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        appid: str = DEFAULT_APPID,
        secret: str = DEFAULT_SECRET,
        timeout: float = 20.0,
        retries: int = 3,
    ) -> None:
        self.host = host
        self.appid = appid
        self.secret = secret
        self.timeout = timeout
        self.retries = retries

    def _sign(self, params: dict[str, str]) -> str:
        # 与 JoySignMaker.generateSign 一致：去掉 sign/ep/ef/bef 和空值，
        # 按参数名排序后拼接参数值，再做 HMAC-SHA256。
        values = [
            value
            for key, value in sorted(params.items())
            if key not in ("sign", "ep", "ef", "bef") and value
        ]
        message = "&".join(values)
        return hmac.new(
            self.secret.encode("utf-8"), message.encode("utf-8"), hashlib.sha256
        ).hexdigest()

    def _signed_params(
        self, function_id: str, extra: dict[str, str] | None = None
    ) -> dict[str, str]:
        params = {
            "functionId": function_id,
            "appid": self.appid,
            "t": str(int(time.time() * 1000)),
        }
        if extra:
            params.update(extra)
        params["sign"] = self._sign(params)
        return params

    def _request(
        self, function_id: str, extra: dict[str, str] | None = None, post: bool = False
    ) -> dict:
        params = self._signed_params(function_id, extra)
        url = f"http://{self.host}/api?" + urllib.parse.urlencode(params)
        data = b"{}" if post else None
        request = urllib.request.Request(
            url,
            data=data,
            method="POST" if post else "GET",
            headers={
                "Content-Type": "application/json",
                "Referer": "http://www.jd.com",
            },
        )

        last_error: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                if payload.get("code") != "SUCCESS":
                    raise JoyApiError(
                        function_id, payload.get("code"), payload.get("message")
                    )
                return payload
            except JoyApiError:
                raise
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                last_error = exc
                if attempt < self.retries:
                    log(f"[warn] {function_id} 第 {attempt} 次请求失败，重试: {exc}")
                    time.sleep(attempt)

        raise RuntimeError(f"{function_id} 请求失败: {last_error}") from last_error

    def get_products(self) -> list[dict]:
        payload = self._request("V1_xiot_getProducts", post=True)
        return (payload.get("data") or {}).get("products") or []

    def get_instance(self, device_type: str) -> dict:
        payload = self._request("V1_xiot_getInstance", {"type": device_type})
        data = payload.get("data") or {}
        if not data.get("definition"):
            raise JoyApiError("V1_xiot_getInstance", "NO_DEFINITION", device_type)
        return data


# ---------------------------------------------------------------------------
# 参数解析
# ---------------------------------------------------------------------------


def normalize_lifecycles(raw_values: list[str]) -> list[str]:
    result: list[str] = []
    for raw in raw_values:
        for item in raw.split(","):
            name = item.strip().lower()
            if not name:
                continue
            if name == "all":
                for lifecycle in LIFECYCLES:
                    if lifecycle not in result:
                        result.append(lifecycle)
                continue
            name = LIFECYCLE_ALIASES.get(name, name)
            if name not in LIFECYCLES:
                raise SystemExit(
                    f"不支持的 lifecycle: {item!r}（可选 {', '.join(LIFECYCLES)}，"
                    f"或 all；published 视为 released）"
                )
            if name not in result:
                result.append(name)
    if not result:
        result.extend(DEFAULT_LIFECYCLES)
    return result


def parse_assignments(values: list[str]) -> dict[str, str]:
    """解析 lifecycle=released 这类 key=value 位置参数。"""
    assignments: dict[str, str] = {}
    for value in values:
        if "=" not in value:
            raise SystemExit(f"无法解析参数: {value!r}（应为 key=value，例如 lifecycle=released）")
        key, _, val = value.partition("=")
        assignments[key.strip()] = val.strip()
    return assignments


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="update",
        description="从京东 API 重新生成 jd_xiot_device_controller 下的设备代码。",
    )
    parser.add_argument(
        "assignments",
        nargs="*",
        metavar="key=value",
        help="位置参数，支持 lifecycle=a,b（也可用 --lifecycle）和 org=jd,arrow（也可用 --org）",
    )
    parser.add_argument(
        "--lifecycle",
        action="append",
        metavar="STATES",
        help="按功能定义状态过滤，逗号分隔：development,preview,released（published 视为 released，all 表示全部）",
    )
    parser.add_argument(
        "--org",
        action="append",
        metavar="ORGS",
        help="只处理指定组织（organization），逗号分隔，例如 jd,arrow",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help=f"目标包目录（默认 {DEFAULT_OUT}）",
    )
    parser.add_argument(
        "--doc",
        type=Path,
        default=DEFAULT_DOC,
        help=f"设备类型清单文档路径（默认 {DEFAULT_DOC}）",
    )
    parser.add_argument("--host", default=DEFAULT_HOST, help=f"京东 API 主机（默认 {DEFAULT_HOST}）")
    parser.add_argument("--appid", default=DEFAULT_APPID, help="京东 API appid")
    parser.add_argument("--secret", default=DEFAULT_SECRET, help="京东 API 签名密钥")
    parser.add_argument(
        "--dry-run", action="store_true", help="只拉取和生成到临时目录，不修改目标包"
    )
    parser.add_argument(
        "--keep-temp", action="store_true", help="保留临时生成目录，便于排查"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="目标目录不像设备包（缺少 device_mapping.py）时也强制写入",
    )
    args = parser.parse_args(argv)

    assignments = parse_assignments(args.assignments)
    unknown = set(assignments) - {"lifecycle", "org"}
    if unknown:
        parser.error(f"不支持的参数: {', '.join(sorted(unknown))}")

    lifecycle_values = args.lifecycle or []
    if "lifecycle" in assignments:
        lifecycle_values.append(assignments["lifecycle"])
    args.lifecycles = normalize_lifecycles(lifecycle_values)

    org_values = args.org or []
    if "org" in assignments:
        org_values.append(assignments["org"])
    args.orgs = {
        item.strip().lower()
        for raw in org_values
        for item in raw.split(",")
        if item.strip()
    }
    return args


# ---------------------------------------------------------------------------
# 生成与落地
# ---------------------------------------------------------------------------


def select_instances(
    products: list[dict], lifecycles: list[str], orgs: set[str]
) -> "dict[str, str]":
    """返回 type -> lifecycle，保持 API 返回顺序。"""
    selected: dict[str, str] = {}
    for product in products:
        organization = (product.get("organization") or "").lower()
        if orgs and organization not in orgs:
            continue
        for instance in product.get("instances") or []:
            device_type = instance.get("type")
            lifecycle = (instance.get("lifecycle") or "undefined").lower()
            if not device_type or lifecycle not in lifecycles:
                continue
            selected.setdefault(device_type, lifecycle)
    return selected


def type_folder_key(device_type: str) -> "tuple[tuple[str, str, str], int] | tuple[None, int]":
    """解析 codegen 使用的 <组织>/<类型>/<型号> 目录键和 URN 版本。

    形如 urn:jd-spec:device:light:00000012:jd:jdznsd04sy:1 的 xiot 风格 URN 返回
    ((jd, light, jdznsd04sy), 1)；其它风格返回 (None, 0)（不做合并）。
    """
    parts = device_type.split(":")
    if len(parts) < 8 or not parts[7].isdigit():
        return None, 0
    key = (
        parts[5].replace("-", "").lower(),
        parts[3].replace("-", "").replace("_", "").lower(),
        parts[6].replace("-", "").replace("_", "").lower(),
    )
    return key, int(parts[7])


def plan_namespace_versions(selected: "dict[str, str]") -> "dict[str, int]":
    """同一 <组织>/<类型>/<型号> 有多个版本时，返回各设备 URN 的命名版本号。

    xiot-codegen 默认按元件（服务/属性/动作/事件）自身 URN 的版本号命名文件，
    同一型号的多个版本会写进同一个型号目录，版本号相同的元件文件相互覆盖，
    导致低版本设备 import 到高版本的服务类而失败。

    因此对多版本型号，这里让每个版本下的元件统一使用设备自身的版本号命名：
    V1 仍是不带后缀（get_file_name 对版本 1 不加后缀），V2 起加 _v2/V2 后缀。
    这样设备类（device_<型号>_v2.py）与它引用的服务文件后缀一致、互不覆盖，
    多个版本可以放在同一型号目录中。只有一个版本时返回空，保持原有命名。
    """
    groups: dict[tuple[str, str, str], list[tuple[int, str]]] = {}
    for device_type in selected:
        key, version = type_folder_key(device_type)
        if key is None:
            continue
        groups.setdefault(key, []).append((version, device_type))

    namespaces: dict[str, int] = {}
    for key, members in groups.items():
        versions = sorted({version for version, _ in members})
        if len(versions) < 2:
            continue
        folder = "/".join(key)
        log(f"[multi-version] {folder}: 生成 {len(members)} 个版本 {versions}")
        for version, device_type in members:
            namespaces[device_type] = version
    return namespaces


def collect_product_meta(products: list[dict]) -> "dict[str, tuple[str, str, str]]":
    """返回 type -> (brand, model, name)，取自产品档案。

    优先用产品档案里的 brand，因为 URN 里的组织字段（如 jd）并不总是真实品牌
    （京东生活家的产品 URN 是 jd，档案 brand 是 jdshj）；model 两者一致。
    name 是产品的友好名称（如「京东生活家智能磁吸轨道射灯」）。
    """
    meta: dict[str, tuple[str, str, str]] = {}
    for product in products:
        brand = (product.get("brand") or "").strip()
        model = (product.get("model") or "").strip()
        name = (product.get("name") or "").strip()
        for instance in product.get("instances") or []:
            device_type = instance.get("type")
            if device_type:
                meta.setdefault(device_type, (brand, model, name))
    return meta


def urn_brand_model(device_type: str) -> "tuple[str, str]":
    """从 xiot 风格 URN 中兜底解析 (组织, 型号)；其它风格返回空串。"""
    parts = device_type.split(":")
    if len(parts) >= 8:
        return parts[5], parts[6]
    return "", ""


def fetch_specs(client: JoyClient, selected: dict[str, str]) -> "dict[str, dict]":
    """拉取功能定义。返回 type -> spec。"""
    specs: dict[str, dict] = {}
    total = len(selected)
    for index, (device_type, expected_lifecycle) in enumerate(selected.items(), 1):
        log(f"[{index}/{total}] 拉取功能定义: {device_type}")
        try:
            data = client.get_instance(device_type)
        except (JoyApiError, RuntimeError) as exc:
            log(f"[skip] {device_type}: {exc}")
            continue

        definition = data.get("definition") or {}
        lifecycle = (data.get("lifecycle") or expected_lifecycle or "").lower()
        spec = dict(definition)
        spec.setdefault("type", device_type)
        if lifecycle:
            spec["lifecycle"] = lifecycle
        specs[device_type] = spec
    return specs


def _is_importable_module(module: str) -> bool:
    return all(part.isidentifier() for part in module.split("."))


def render_init(entries: "list[tuple[str, str]]") -> str:
    """按 xiot-codegen 的 __init__.py 模板渲染注册文件。

    组织目录可能以数字开头（如 41192832），无法写成 `from .41192832...`，
    这类条目改用 importlib.import_module。
    """
    lines = [
        '"""JD xIoT 设备类注册模块.',
        "",
        "用于统一注册各类京东智能设备类到 device_mapping 中",
        '"""',
        "",
    ]
    if not all(_is_importable_module(module) for module, _ in entries):
        lines.extend(["import importlib", ""])
    lines.append("# 注册设备类到device_mapping中")
    for module, class_name in entries:
        if _is_importable_module(module):
            lines.append(f"from .{module} import {class_name}")
        else:
            lines.append(
                f'{class_name} = importlib.import_module(".{module}", __name__).{class_name}'
            )
    lines.append("")
    lines.append("__all__ = [")
    lines.extend(f'    "{class_name}",' for _, class_name in entries)
    lines.append("]")
    return "\n".join(lines) + "\n"


def apply_outputs(
    generated_root: Path,
    target: Path,
    entries: "list[tuple[str, str]]",
) -> "list[tuple[str, str]]":
    """删除目标包中的旧设备代码并写入新生成结果，重建 __init__.py。"""
    target.mkdir(parents=True, exist_ok=True)

    # 只删除子目录（组织目录，含其下所有设备代码），保留 device_mapping.py / __init__.py 等文件
    for child in target.iterdir():
        if child.is_dir():
            shutil.rmtree(child)

    # 复制生成结果（跳过 __init__.py，稍后按登记顺序重建）
    for child in generated_root.iterdir():
        if child.name == "__init__.py":
            continue
        destination = target / child.name
        if child.is_dir():
            if destination.exists():
                shutil.rmtree(destination)
            shutil.copytree(child, destination)
        else:
            shutil.copy2(child, destination)

    (target / "__init__.py").write_text(render_init(entries), encoding="utf-8")
    return entries


def _md_cell(value: str) -> str:
    """转义 Markdown 表格单元格中的竖线，空值显示为 -。"""
    value = (value or "").replace("|", "\\|").strip()
    return value or "-"


def render_devices_doc(
    devices: "dict[str, str]",
    product_meta: "dict[str, tuple[str, str, str]] | None" = None,
) -> str:
    """渲染设备类型清单文档，devices 为 device type（URN）-> lifecycle。

    product_meta 为 type -> (brand, model, name)；缺失时从 URN 兜底解析品牌与型号。
    """
    meta = product_meta or {}
    lines = [
        "# Device types",
        "",
        "<!-- Generated by ./update; do not edit by hand. -->",
        "",
        f"Currently supported device types ({len(devices)}), i.e. the `urn:` strings:",
        "",
        "| # | Brand | Model | Product | Device type | Lifecycle |",
        "|---|-------|-------|---------|-------------|-----------|",
    ]
    for index, (device_type, lifecycle) in enumerate(sorted(devices.items()), 1):
        brand, model, name = meta.get(device_type) or (*urn_brand_model(device_type), "")
        lines.append(
            f"| {index} | {_md_cell(brand)} | {_md_cell(model)} | {_md_cell(name)} | "
            f"`{device_type}` | {lifecycle} |"
        )
    return "\n".join(lines) + "\n"


def write_devices_doc(
    path: Path,
    devices: "dict[str, str]",
    product_meta: "dict[str, tuple[str, str, str]] | None" = None,
) -> None:
    """写入设备类型清单文档（内容不变时不改动文件，避免无意义 diff）。"""
    content = render_devices_doc(devices, product_meta)
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])

    log(f"lifecycle 过滤: {', '.join(args.lifecycles)}")
    if args.orgs:
        log(f"organization 过滤: {', '.join(sorted(args.orgs))}")

    client = JoyClient(
        host=args.host, appid=args.appid, secret=args.secret
    )
    log("拉取产品列表...")
    products = client.get_products()
    log(f"共 {len(products)} 个产品")

    selected = select_instances(products, args.lifecycles, args.orgs)
    product_meta = collect_product_meta(products)
    if not selected:
        raise SystemExit("没有符合 lifecycle 条件的功能定义，未做任何修改。")
    log(f"命中 {len(selected)} 个功能定义")

    namespace_versions = plan_namespace_versions(selected)

    missing: list[str] = []
    generated: "dict[str, dict[str, str]]" = {}
    entries: "list[tuple[str, str]]" = []
    with tempfile.TemporaryDirectory(prefix="xiot-update-") as temp:
        temp_dir = Path(temp)
        out_dir = temp_dir / "out"
        out_dir.mkdir(parents=True)

        specs = fetch_specs(client, selected)
        if not specs:
            raise SystemExit("未能拉取到任何功能定义，未做任何修改。")

        for device_type in selected:
            spec = specs.get(device_type)
            if spec is None:
                continue
            try:
                module, class_name = generate([spec], out_dir, namespace_versions)[0]
            except Exception as exc:  # 与 CLI 一致：单个实例失败不影响其它设备
                log(f"[skip] {device_type}: 生成失败: {exc}")
                continue
            entries.append((module, class_name))
            generated[device_type] = {"module": module, "class": class_name}

        if not generated:
            raise SystemExit("没有生成任何设备代码，未做任何修改。")

        if not (out_dir / "device_mapping.py").is_file():
            raise SystemExit(
                f"生成结果不完整：{out_dir / 'device_mapping.py'} 不存在，未做任何修改。"
            )

        missing = [t for t in specs if t not in generated]
        if missing:
            log(f"[warn] 以下 {len(missing)} 个功能定义未生成（生成器跳过了该实例）:")
            for device_type in missing:
                log(f"        {device_type}")

        doc_devices = {device_type: selected[device_type] for device_type in generated}

        if args.dry_run:
            log(
                f"[dry-run] 将生成 {len(entries)} 个设备，目标目录 {args.out} 未修改；"
                f"设备类型清单 {args.doc} 未修改"
            )
        else:
            if (
                not args.force
                and args.out.exists()
                and any(args.out.iterdir())
                and not (args.out / "device_mapping.py").is_file()
            ):
                raise SystemExit(
                    f"目标目录 {args.out} 已存在且不像设备包（缺少 device_mapping.py），"
                    "为避免误删已中止；确认无误可加 --force。"
                )
            apply_outputs(out_dir, args.out, entries)
            write_devices_doc(args.doc, doc_devices, product_meta)
            log(f"已写入 {len(entries)} 个设备到 {args.out}，设备类型清单 {args.doc}")

        if args.keep_temp:
            keep = REPO_ROOT / ".xiot-update-temp"
            if keep.exists():
                shutil.rmtree(keep)
            shutil.copytree(temp_dir, keep)
            log(f"临时目录已保留: {keep}")

    print(
        f"完成：产品 {len(products)} 个，命中功能定义 {len(selected)} 个，"
        f"生成设备 {len(generated)} 个，未生成 {len(missing)} 个。"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
