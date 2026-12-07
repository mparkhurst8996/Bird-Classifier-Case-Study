# Case study data

## Summary

This teaching subset contains 119 test photographs from 12 selected bird species, fixed predictions from ResNet-18 and a training-majority baseline, and the class mapping. It derives from Group SM's DS 4002 Southwest Virginia bird project. The original reviewed sample had 467 photographs, split by observer into 265 training, 83 validation, and 119 test. Only test photographs are included here; partition metadata for all 467 photographs support an observer-overlap check.

Students evaluate already fixed predictions. They do not train a model, improve test accuracy, or remove difficult photographs. One row in each predictions file corresponds to one photograph. Always join by photo_id, not row position. IDs should be read as strings. All core fields are complete. The two models cover the same 119 photo IDs.

## Provenance and access

All case inputs are included locally. Original photographs and metadata came from the public iNaturalist API. Original collection used an operational Southwest Virginia bounding region within Virginia and a November 5, 2026 observation cutoff. Eligibility screening retained recognizable bird photographs but did not independently re-identify species. The fixed model and baseline predictions come from the final Project_3(2).zip snapshot supplied November 29, 2026. See provenance.json for source-file checksums and transformations.

The case copies source image bytes without resizing or editing them. Paths are simplified and observer IDs become group codes. Predicted species and reference labels are preserved through the original class mapping. Confidence scores are not included because the final model output does not supply them. Precomputed correctness and aggregate results are omitted from student inputs so students calculate them. For all source labels, interpret 'reference' as a supplied community label rather than a proven species identity.

## Files

| File | Purpose |
|---|---|
| image_manifest.csv | Reference labels, image paths, dimensions, credits, and permissions for 119 photographs. |
| model_predictions.csv | Fixed final ResNet-18 predictions. |
| baseline_predictions.csv | Fixed majority-class predictions, selected using the original training labels. |
| classes.csv | All 12 output classes in numeric index order. |
| partition_membership.csv | Original split membership and observer groups for all 467 reviewed images; no training/validation photographs are included. |
| image_credits.csv | Convenient photo-level attribution and source links. |
| provenance.json | Source snapshot identifiers and documented transformations. |
| images/ | All 119 original test JPEGs, named by photo ID. |

## Data dictionary

### image_manifest.csv

| Field | Meaning |
|---|---|
| photo_id | Unique public photograph identifier; string join key. |
| observation_id | Public source observation identifier; string. |
| reference_class | Supplied species label, numeric index 0-11. |
| taxon_id | Source species identifier; categorical, not a numerical predictor. |
| scientific_name | Scientific species name from the source. |
| common_name | Readable species name from the source. |
| observer_group | Case-specific contributor code. It identifies grouping, not an individual name. |
| image_path | Image path relative to the repository root. |
| width; height | Original decoded dimensions, in pixels. |
| sha256 | SHA-256 checksum of unchanged photograph bytes. |
| photo_license | Recorded cc0, cc-by, or cc-by-sa permission code. |
| license_url | Link to the corresponding permission terms. |
| attribution | Original photographer credit. |
| observation_url; photo_url | Original public source pages. |

### Prediction files

| Field | Meaning |
|---|---|
| photo_id | Joins one-to-one with image_manifest.csv. |
| predicted_class | Model-selected numeric class index, 0-11. |

classes.csv contains class_index, taxon_id, scientific_name, and common_name. partition_membership.csv contains photo_id, reference_class, observer_group, and split (train, validation, or test). image_credits.csv repeats photo_id, attribution, photo_license, license_url, photo_url, observation_url, and image_path for convenient crediting. provenance.json contains explanatory metadata and source checksums; it is not a predictor table.

## Permissions and ethics

Photo-specific CC0, CC BY, or CC BY-SA terms remain attached to every image. MIT licensing of the teaching code does not replace those terms. Credit photographers and link the source and license when sharing examples. Follow share-alike requirements where applicable, and record changes if modifying an image. Prefer unchanged images in the case report.

No coordinate or locality fields are supplied in the case CSVs. Original JPEG bytes and public source links remain; the case does not claim to have stripped every possible embedded metadata field. Do not infer or disclose sensitive locations. The source is a convenience sample, not a survey of bird abundance. Observer-separated splits do not establish complete independence by site, bird, or photographic conditions. AI-assisted eligibility screening is not expert species verification.

## Recreating the case inputs

The student workflow needs no original project download. An optional maintainer script, Scripts/build_case_data.py, can recreate these case tables and photograph copies from a local copy of the original Group SM project. It never recollects live data or retrains the model. See its header and Scripts/README.md.

## References

See ../REFERENCES.md. Photograph-specific citations are retained in image_credits.csv and image_manifest.csv.
