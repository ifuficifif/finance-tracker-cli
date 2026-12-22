import json

import pytest

import main
from financecli import Pipeline
from financecli.factories import create_amount_filter


def test_pipeline(data):
    pipeline = Pipeline([create_amount_filter(200)])
    assert len(pipeline) == 1 and len(list(pipeline)) == 1
    assert len(pipeline.line(data)) == 2


def test_call_count(data):
    before = Pipeline.line.call_count
    Pipeline([]).line(data)
    assert Pipeline.line.call_count == before + 1


@pytest.mark.parametrize("mode", ["process", "analyze", "stats"])
def test_cli_modes(tmp_path, data, mode):
    src, out = tmp_path / "in.json", tmp_path / "out.json"
    src.write_text(json.dumps(data), encoding="utf-8")
    argv = ["-i", str(src), "-o", str(out), "-m", mode,
            "--category", "транспорт", "--start", "2026-11-01"]
    assert main.main(argv) == 0
    assert "100.0" in out.read_text(encoding="utf-8")


@pytest.mark.parametrize("text, code", [(None, 1), ("{bad", 3), ("", 0)])
def test_cli_exit_codes(tmp_path, text, code):
    src = tmp_path / "in.json"
    if text is not None:
        src.write_text(text, encoding="utf-8")
    argv = ["-i", str(src), "-o", str(tmp_path / "out.json")]
    assert main.main(argv) == code
