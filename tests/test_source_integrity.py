from pathlib import Path
import ast


def test_app_is_valid_python():
    source = Path(__file__).parents[1] / "app.py"
    ast.parse(source.read_text(encoding="utf-8"))


def test_prototype_discloses_synthetic_and_heuristic_limits():
    source = (Path(__file__).parents[1] / "app.py").read_text(encoding="utf-8")
    assert "Synthetic data" in source
    assert "not proof of a voice call" in source
    assert "not proof that two people occupied the same physical location" in source
