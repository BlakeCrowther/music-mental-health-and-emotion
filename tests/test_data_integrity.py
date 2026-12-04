"""The CSVs under data/ are gitignored; each one a notebook reads must be committed
as data/<name>.zip holding <name> (unzipped by `make bootstrap`)."""

import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# A literal '../data/<name>' string; a read of the zip itself maps to its CSV name.
DATA_READ = re.compile(r"""['"]\.\./data/([^'"]+?)(?:\.zip)?['"]""")


def datasets_read_by_notebooks() -> set[str]:
    names: set[str] = set()
    for notebook in ROOT.glob("notebooks/*.ipynb"):
        for cell in json.loads(notebook.read_text(encoding="utf-8"))["cells"]:
            if cell["cell_type"] == "code":
                names.update(DATA_READ.findall("".join(cell["source"])))
    return names


def test_every_dataset_a_notebook_reads_is_committed_zipped() -> None:
    names = datasets_read_by_notebooks()
    assert names, (
        "no ../data/ reads found in notebooks; did the path convention change?"
    )
    for name in sorted(names):
        archive = ROOT / "data" / f"{name}.zip"
        assert archive.is_file(), (
            f"a notebook reads ../data/{name}; commit it as data/{name}.zip"
        )
        with zipfile.ZipFile(archive) as zipped:
            assert name in zipped.namelist(), f"data/{name}.zip does not contain {name}"
            with zipped.open(name) as csv:
                assert csv.readline().strip(), (
                    f"{name} in data/{name}.zip has no header row"
                )
