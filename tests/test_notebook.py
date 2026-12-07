"""Structural tests for the self-contained notebook and its validator."""

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "src" / "KneE_PAD_Overlap_Error1_Final_SelfContained.ipynb"
VALIDATOR = ROOT / "src" / "validate_overlap_notebook.py"


def test_notebook_is_valid_json_with_code_cells():
    data = json.loads(NOTEBOOK.read_text())
    cells = data.get("cells") or []
    assert len(cells) > 5
    assert any(cell.get("cell_type") == "code" for cell in cells)
    assert data.get("nbformat") in (4,)


def test_notebook_reads_the_dataset_path_from_a_variable():
    text = NOTEBOOK.read_text()
    assert "DATASET_PATH" in text, "the README tells the reader to set DATASET_PATH"


def test_validator_parses():
    ast.parse(VALIDATOR.read_text(), filename=str(VALIDATOR))


def test_no_hardcoded_home_directory():
    needle = "/" + "home/"
    for path in list(ROOT.rglob("*.py")) + [NOTEBOOK]:
        assert needle not in path.read_text(), f"{path.name} hardcodes a home path"


def test_readme_documents_the_protocol_and_outputs():
    text = (ROOT / "README.md").read_text()
    for section in ("## What it does", "## Outputs", "## Run"):
        assert section in text
    assert "DATASET_PATH" in text
