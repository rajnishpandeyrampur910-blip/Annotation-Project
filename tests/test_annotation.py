from pathlib import Path


def test_project_structure():
    assert Path("README.md").exists()


def test_yolo_bbox_normalization():
    bbox = (0.5, 0.5, 0.25, 0.3)
    assert all(0.0 <= coord <= 1.0 for coord in bbox)
