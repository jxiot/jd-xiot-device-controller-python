# jd-xiot-device-controller
JD xIoT device controller library for Python 3.10+

This package depends on [`jd-xiot-core`](https://pypi.org/project/jd-xiot-core/)
(the import package name is `jd_xiot_core`).

# Install
```bash
pip install jd-xiot-device-controller

# or install from source
pip install -e .
```

# Run tests
```bash
python tests/jd_xiot_device_controller/test_codec.py
python tests/jd_xiot_device_controller/test_xiot_codegen.py
```

# Publish
Releases are automated with GitHub Actions: pushes to `main` build and test the
project, and pushes of `v*` tags build and publish to PyPI via Trusted
Publishing.

```bash
git tag v0.1.2
git push origin v0.1.2
```

You can also publish manually:

```bash
python -m build
twine upload dist/*
```

# Update device code
The update script pulls product function definitions from the JD xIoT API,
deletes and regenerates the controller device code under
`src/jd_xiot_device_controller`.

Code generation is implemented in `scripts/xiot_codegen.py`, a pure-Python
rewrite of `xiot-codegen`. Its output is byte-identical to the Java version
except that imports use `jd_xiot_core`. No Java CLI is required.

```bash
# Generate released devices only (default)
./update

# Filter by function definition lifecycle
# (development / preview / released; "published" is treated as "released",
# and "all" means every lifecycle)
./update lifecycle=development,preview,released

# Process only the given organizations, preview without writing files
./update --org jd,arrow --dry-run
```

Notes:

- Filtering is based on the lifecycle of each device function definition
  (instance).
- When a model has multiple versions (for example V1 and V2 with the same
  `<organization>/<type>/<model>` folder), every selected version is generated
  into that same model directory. The elements under each version are named
  with the device version suffix, so `device_foo.py` and `device_foo_v2.py`
  reference `service_bar.py` and `service_bar_v2.py` respectively and do not
  overwrite each other. A model with a single version keeps the original
  codegen naming.
- To pick up versions that are not released yet, include their lifecycle, e.g.
  `./update lifecycle=released,preview`.
- Only subdirectories (organization directories) of the target package are
  deleted; `__init__.py` is rebuilt and `device_mapping.py` is overwritten by
  the generated result.
- The device type list in [`DEVICES.md`](DEVICES.md) is regenerated as well,
  one row per generated device type (the `urn:` URN) with its brand, model,
  product name and lifecycle. Use `--doc PATH` to write it elsewhere.
