import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_profile_report() -> None:
    profile_path = ROOT / "reports" / "profile.json"
    grid_path = ROOT / "reports" / "sample_grid.png"

    assert profile_path.is_file(), "reports/profile.json missing"
    assert grid_path.is_file(), "reports/sample_grid.png missing"

    data = json.loads(profile_path.read_text(encoding="utf-8"))
    assert data["num_classes"] == 10
    assert len(data["classes"]) == 10
    assert data["counts"]["train"] == 60000
    assert data["counts"]["test"] == 10000
    assert data["counts"]["total"] == 70000
    assert len(data["class_balance"]) == 10
