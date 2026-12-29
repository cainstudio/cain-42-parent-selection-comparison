# Run 8: plan published, no result yet
[`PLAN8.md`](PLAN8.md) was frozen at the time in `FROZEN8_AT` and published before the run was started. The result will be added whatever it is.

    sha256sum -c FROZEN8.sha256
    python3 compare8.py ../out8      # about 5 processor hours; no openevolve needed
    python3 analyse8.py ../out8

`check8.py` expects the published runs in a folder named `pub` beside this one. In this repository, create it first, in the top folder: `ln -s . pub`. The file is frozen, so we left it as it is.
