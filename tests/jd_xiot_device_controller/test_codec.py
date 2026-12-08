import unittest

from jd_xiot_core.spec.codec.instance.device_instance_codec import DeviceInstanceCodec
from jd_xiot_device_controller import DeviceJdznxtd01sy

class TestDeviceInstanceCodec(unittest.TestCase):

    def test_codec(self) -> None:
        """Test DeviceInstanceCodec"""

        device: DeviceJdznxtd01sy = DeviceJdznxtd01sy()

        # 编解码测试
        encoded_json = DeviceInstanceCodec.encode(device)

        # print("old => ", original_json)
        print("new => ", encoded_json)

        # 断言编解码前后内容一致
        # self.assertEqual(original_json, encoded_json,f"编解码不一致: {file_path.name}")

if __name__ == "__main__":
    unittest.main()