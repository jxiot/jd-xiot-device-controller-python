# jd-xiot-device-controller-python
JD xIoT device controller library for Python 3.10+

This package depends on [`jd-xiot-core`](https://pypi.org/project/jd-xiot-core/)
(the import package name is `jd_xiot_core`).

# Install
```bash
pip install jd-xiot-device-controller-python

# or install from source
pip install -e .
```

# Run tests
```bash
python tests/jd_xiot_device_controller/test_codec.py
```

# Publish
Releases are automated with GitHub Actions: pushes to `main` build and test the
project, and pushes of `v*` tags build and publish to PyPI via Trusted
Publishing.

```bash
git tag v0.1.1
git push origin v0.1.1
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
- When a model has multiple versions, only the highest version is kept: the
  generator writes all versions into the same model directory, so service
  files from different versions would overwrite each other.
- Only subdirectories (organization directories) of the target package are
  deleted; `__init__.py` is rebuilt and `device_mapping.py` is overwritten by
  the generated result.
