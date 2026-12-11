import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import update_devices  # noqa: E402
import xiot_codegen  # noqa: E402


def make_spec(device_version: int, property_version: int) -> dict:
    """构造同一型号的两个版本：服务/动作/事件版本不变，只有属性升级。"""
    model = "demo"
    return {
        "type": f"urn:jd-spec:device:demo:00000001:demo:{model}:{device_version}",
        "description": {"en-US": "Demo", "zh-CN": "演示设备"},
        "services": [
            {
                "iid": 1,
                "description": {"en-US": "Demo Service", "zh-CN": "演示服务"},
                # 服务自身始终是版本 1，随设备版本升级不会变
                "type": f"urn:jd-spec:service:demo:00000001:demo:{model}:1",
                "properties": [
                    {
                        "access": ["read", "write", "notify"],
                        "iid": 1,
                        "format": "bool",
                        "description": {"en-US": "On", "zh-CN": "开关"},
                        "type": (
                            f"urn:jd-spec:property:on:00000002:demo:{model}:"
                            f"{property_version}"
                        ),
                    }
                ],
                "actions": [
                    {
                        "iid": 1,
                        "arguments-in": [],
                        "description": {"en-US": "Run", "zh-CN": "运行"},
                        "type": f"urn:jd-spec:action:run:00000003:demo:{model}:1",
                    }
                ],
                "events": [
                    {
                        "iid": 1,
                        "arguments": [],
                        "description": {"en-US": "Done", "zh-CN": "完成"},
                        "type": f"urn:jd-spec:event:done:00000004:demo:{model}:1",
                    }
                ],
            }
        ],
    }


class TestMultiVersionCodegen(unittest.TestCase):
    def test_versions_share_model_folder(self) -> None:
        v1 = make_spec(1, 1)
        v2 = make_spec(2, 2)
        namespaces = {v1["type"]: 1, v2["type"]: 2}

        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            entries = xiot_codegen.generate([v1, v2], out, namespaces)

            model_dir = out / "demo" / "_demo" / "_demo"
            service_dir = model_dir / "_demo"
            properties_dir = service_dir / "properties"

            # 设备类按版本后缀区分，放在同一型号目录
            self.assertTrue((model_dir / "device_demo.py").is_file())
            self.assertTrue((model_dir / "device_demo_v2.py").is_file())
            # 服务/属性也按设备版本命名，低版本文件不会被高版本覆盖
            self.assertTrue((service_dir / "service_demo.py").is_file())
            self.assertTrue((service_dir / "service_demo_v2.py").is_file())
            self.assertTrue((properties_dir / "property_on.py").is_file())
            self.assertTrue((properties_dir / "property_on_v2.py").is_file())

            v1_device = (model_dir / "device_demo.py").read_text(encoding="utf-8")
            v2_device = (model_dir / "device_demo_v2.py").read_text(encoding="utf-8")
            self.assertIn("from ._demo.service_demo import ServiceDemo", v1_device)
            self.assertIn(
                "from ._demo.service_demo_v2 import ServiceDemoV2", v2_device
            )
            self.assertIn("class DeviceDemo(DeviceController)", v1_device)
            self.assertIn("class DeviceDemoV2(DeviceController)", v2_device)

            # v2 服务引用的是 v2 的属性，且服务自身 TYPE 仍指向真实的 URN 版本 1
            v2_service = (service_dir / "service_demo_v2.py").read_text(encoding="utf-8")
            self.assertIn(
                "from .properties.property_on_v2 import PropertyOnV2", v2_service
            )
            self.assertIn("urn:jd-spec:service:demo:00000001:demo:demo:1", v2_service)

            self.assertEqual(
                entries,
                [
                    ("demo._demo._demo.device_demo", "DeviceDemo"),
                    ("demo._demo._demo.device_demo_v2", "DeviceDemoV2"),
                ],
            )

    def test_single_version_keeps_original_naming(self) -> None:
        v2 = make_spec(2, 2)
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            xiot_codegen.generate([v2], out)

            model_dir = out / "demo" / "_demo" / "_demo"
            # 没有版本冲突时不加统一后缀，保持与 xiot-codegen 一致的命名
            self.assertTrue((model_dir / "_demo" / "service_demo.py").is_file())
            self.assertFalse((model_dir / "_demo" / "service_demo_v2.py").exists())


class TestPlanNamespaceVersions(unittest.TestCase):
    def test_multi_version_gets_namespaced(self) -> None:
        v1 = "urn:jd-spec:device:demo:00000001:demo:demo:1"
        v2 = "urn:jd-spec:device:demo:00000001:demo:demo:2"
        other = "urn:jd-spec:device:demo:00000001:demo:other:1"

        plan = update_devices.plan_namespace_versions({v1: "released", v2: "released", other: "released"})

        self.assertEqual(plan, {v1: 1, v2: 2})

    def test_single_version_not_namespaced(self) -> None:
        only = "urn:jd-spec:device:demo:00000001:demo:demo:2"
        self.assertEqual(
            update_devices.plan_namespace_versions({only: "released"}), {}
        )

    def test_non_xiot_urn_ignored(self) -> None:
        legacy = "urn:miot-spec-v2:device:demo:0000A001:1"
        self.assertEqual(
            update_devices.plan_namespace_versions({legacy: "released"}), {}
        )


class TestDevicesDoc(unittest.TestCase):
    def test_render_lists_sorted_device_types(self) -> None:
        v2 = "urn:jd-spec:device:demo:00000001:demo:demo:2"
        v1 = "urn:jd-spec:device:demo:00000001:demo:demo:1"

        doc = update_devices.render_devices_doc({v2: "released", v1: "preview"})

        self.assertIn("Currently supported device types (2)", doc)
        # 没有产品档案时用 URN 里的组织/型号兜底
        self.assertIn(f"| 1 | demo | demo | - | `{v1}` | preview |", doc)
        self.assertIn(f"| 2 | demo | demo | - | `{v2}` | released |", doc)

    def test_render_prefers_product_meta(self) -> None:
        v1 = "urn:jd-spec:device:light:00000012:jd:jdznsd04sy:1"
        meta = update_devices.collect_product_meta(
            [
                {
                    "brand": "jdshj",
                    "model": "jdznsd04sy",
                    "name": "京东生活家智能磁吸轨道射灯",
                    "instances": [{"type": v1, "lifecycle": "released"}],
                }
            ]
        )

        doc = update_devices.render_devices_doc({v1: "released"}, meta)

        self.assertIn("| Brand | Model | Product |", doc)
        self.assertIn(
            f"| 1 | jdshj | jdznsd04sy | 京东生活家智能磁吸轨道射灯 | `{v1}` | released |",
            doc,
        )

    def test_render_escapes_pipes_and_blank_cells(self) -> None:
        legacy = "urn:miot-spec-v2:device:demo:0000A001:1"
        doc = update_devices.render_devices_doc({legacy: "released"})
        self.assertIn(f"| 1 | - | - | - | `{legacy}` | released |", doc)

    def test_write_is_idempotent(self) -> None:
        devices = {"urn:jd-spec:device:demo:00000001:demo:demo:1": "released"}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "docs" / "DEVICES.md"
            update_devices.write_devices_doc(path, devices)
            first = path.read_text(encoding="utf-8")
            update_devices.write_devices_doc(path, devices)
            self.assertEqual(path.read_text(encoding="utf-8"), first)


if __name__ == "__main__":
    unittest.main()
