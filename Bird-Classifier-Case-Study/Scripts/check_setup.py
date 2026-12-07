"""Verify supplied case inputs without solving the student analysis.
Run from any directory: python Scripts/check_setup.py
Inputs: Data/*.csv and the 119 photographs. Output: terminal checks only.
No model training, accuracy calculation, or answer figures are produced.
"""
from pathlib import Path
import hashlib
import pandas as pd
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
manifest = pd.read_csv(ROOT / "Data/image_manifest.csv", dtype={"photo_id": str})
assert len(manifest) == 119 and manifest.photo_id.is_unique
classes = pd.read_csv(ROOT / "Data/classes.csv")
assert sorted(classes.class_index) == list(range(12))
for filename in ["model_predictions.csv", "baseline_predictions.csv"]:
    frame = pd.read_csv(ROOT / "Data" / filename, dtype={"photo_id": str})
    assert frame.photo_id.is_unique and set(frame.photo_id) == set(manifest.photo_id)
    assert frame.predicted_class.isin(classes.class_index).all()
for row in manifest.to_dict("records"):
    path = (ROOT / row["image_path"]).resolve()
    assert path.is_relative_to((ROOT / "Data/images").resolve())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"]
    with Image.open(path) as image:
        image.load()
        assert image.size == (int(row["width"]), int(row["height"]))
parts = pd.read_csv(ROOT / "Data/partition_membership.csv", dtype={"photo_id": str})
assert len(parts) == 467 and parts.photo_id.is_unique
assert parts.groupby("observer_group")["split"].nunique().max() == 1
assert set(parts.loc[parts.split == "test", "photo_id"]) == set(manifest.photo_id)
assert set(parts.split) == {"train", "validation", "test"}
for _, partition in parts.groupby("split"):
    assert set(partition.reference_class) == set(classes.class_index)
print("PASS: 119 photographs, 12 classes, matching prediction IDs, valid image bytes, and separated observer groups.")
