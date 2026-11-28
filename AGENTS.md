# Agent notes (lab fixture)

- This is a src-layout package. Tests import `shipping.address`. That import
  comes from the installed copy in the virtualenv unless you reinstall or use
  an editable install.
- Before validating a new SHA, run:
  `python -m pip install --force-reinstall --no-deps .`
  in a venv created for that job, or use `pip install -e .` in a fresh venv.
- Do not treat a green `pytest` on a standing machine as proof if you skipped
  the reinstall.
- `scripts/import_source_gate.py` must exit 0 before merge.
