"""The prose in the paper and card must agree with results/."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ["paper/main.tex", "README.md", "src/harmony_dataset/export.py"]
HIDDEN = ("notes_to_rn", "pcset_to_rn")


def _range(models):
    reasoning = json.loads((ROOT / "results/reasoning/scores.json").read_text())
    values = [
        cell["on"]["chord_acc"]
        for name, configs in reasoning.items()
        if name.split()[0] in models
        for config, cell in configs.items()
        if config in HIDDEN
    ]
    return f"{min(values):.2f}", f"{max(values):.2f}"


@pytest.mark.parametrize("doc", DOCS)
def test_per_chord_ranges_match_the_reasoning_runs(doc):
    text = " ".join((ROOT / doc).read_text().replace("--", " to ").split())
    for models in (("Kimi-K2.5", "DeepSeek-V3.2", "Claude"), ("gpt-oss-120b",)):
        low, high = _range(models)
        assert f"{low} to {high}" in text


@pytest.mark.parametrize("doc", DOCS)
def test_sonnet_is_not_described_as_reasoning(doc):
    # Its zero-shot run had reasoning disabled (results/README.md).
    assert "the two that do" not in (ROOT / doc).read_text()
