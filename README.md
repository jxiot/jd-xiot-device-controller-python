# jd-xiot-device-controller-python
JD xIoT device controller library for python 3.10+

依赖 [`jd-xiot-core`](https://pypi.org/project/jd-xiot-core/)（导入包名为 `jd_xiot_core`）。

# install lib
```bash
pip install jd-xiot-device-controller-python

# 或从源码安装
pip install -e .
```

# run test
```bash
python tests/jd_xiot_device_controller/test_codec.py
```

# run publish
发布由 GitHub Actions 自动完成：推送 `main` 触发构建与测试，推送 `v*` 标签
触发构建并发布到 PyPI（Trusted Publishing）。

```bash
git tag v0.1.0
git push origin v0.1.0
```

也可以本地手动发布：

```bash
python -m build
twine upload dist/*
```

# update device code
从京东 xIoT API 拉取产品功能定义，删除并重新生成 `src/jd_xiot_device_controller`
下的控制端设备代码。

代码生成由 `scripts/xiot_codegen.py` 内置实现（`xiot-codegen` 的纯 Python 重写，
除 import 包名改为 `jd_xiot_core` 外，输出与 Java 版逐字节一致），无需安装 Java CLI。

```bash
# 默认只生成已上线（released）设备
./update

# 按功能定义状态过滤（development / preview / released；published 视为 released，all 表示全部）
./update lifecycle=development,preview,released

# 只处理指定组织，先预览不落盘
./update --org jd,arrow --dry-run
```

说明：

- 过滤依据是每个设备功能定义（instance）自身的 lifecycle。
- 同一型号存在多个版本时只保留最高版本：生成器把所有版本写在同一个型号目录里，
  不同版本的服务文件会相互覆盖。
- 仅会删除目标包下的子目录（组织目录），并重建 `__init__.py`；
  `device_mapping.py` 由生成结果覆盖。