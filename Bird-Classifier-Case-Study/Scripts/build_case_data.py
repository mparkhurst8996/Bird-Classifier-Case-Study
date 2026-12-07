"""Recreate the case inputs from the final frozen Group SM project.
Maintainer-only: python Scripts/build_case_data.py --source-project /path/to/Project_3
Requires original Data/, Output/ResNet/, and Output/Baseline/ files.
Overwrites case Data tables and image copies. Does not retrain or recollect.
Students do not need this script because all case inputs are included.
"""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    """Hash source files in chunks, including the larger model checkpoint."""
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def build(source):
    data = ROOT / 'Data'
    (data / 'images').mkdir(parents=True, exist_ok=True)
    manifest_path = source / 'Data/bird_images_analysis.csv'
    model_path = source / 'Output/ResNet/test_predictions.csv'
    baseline_path = source / 'Output/Baseline/baseline_test_predictions.csv'
    manifest = pd.read_csv(manifest_path, dtype=str).fillna('')
    classes = json.loads((source / 'Data/class_mapping.json').read_text())['classes']
    mapping = {str(c['taxon_id']): int(c['class_index']) for c in classes}
    model = pd.read_csv(model_path, dtype=str)
    baseline = pd.read_csv(baseline_path, dtype=str)
    test = manifest.loc[manifest.split == 'test'].copy()
    test = test.sort_values('photo_id', key=lambda s: s.astype('int64'))

    # Validate joins before copying files or omitting source-only columns.
    assert len(manifest) == 467 and manifest.photo_id.is_unique
    assert len(test) == 119 and len(classes) == 12
    for frame in (model, baseline):
        assert frame.photo_id.is_unique and len(frame) == len(test)
        assert set(frame.photo_id) == set(test.photo_id)
    assert manifest.groupby('observer_id').split.nunique().max() == 1
    assert sorted(mapping.values()) == list(range(12))
    observers = sorted(manifest.observer_id.unique(), key=int)
    codes = {v: f'Observer_{i+1:03d}' for i, v in enumerate(observers)}
    records = []
    for row in test.to_dict('records'):
        image = source / row['image_path']
        assert sha256(image) == row['sha256']
        shutil.copyfile(image, data / 'images' / f"{row['photo_id']}.jpg")
        record = {key: row[key] for key in (
            'photo_id', 'observation_id', 'taxon_id', 'scientific_name', 'common_name',
            'width', 'height', 'sha256', 'photo_license', 'license_url', 'attribution',
            'observation_url', 'photo_url')}
        record.update(reference_class=mapping[row['taxon_id']],
                      observer_group=codes[row['observer_id']],
                      image_path=f"Data/images/{row['photo_id']}.jpg")
        records.append(record)
    columns = ['photo_id', 'observation_id', 'reference_class', 'taxon_id',
               'scientific_name', 'common_name', 'observer_group', 'image_path',
               'width', 'height', 'sha256', 'photo_license', 'license_url',
               'attribution', 'observation_url', 'photo_url']
    images = pd.DataFrame(records)[columns]
    images.to_csv(data / 'image_manifest.csv', index=False)
    images[['photo_id', 'attribution', 'photo_license', 'license_url', 'photo_url',
            'observation_url', 'image_path']].to_csv(data / 'image_credits.csv', index=False)

    # Map final predicted taxon IDs with the original class mapping. The final
    # project output has no confidence scores, so none are invented for the case.
    for frame, name in ((model, 'model_predictions.csv'),
                        (baseline, 'baseline_predictions.csv')):
        predicted = frame.predicted_taxon_id.map(mapping)
        assert predicted.notna().all()
        pd.DataFrame({'photo_id': frame.photo_id,
                      'predicted_class': predicted.astype(int)}).to_csv(data / name, index=False)
    pd.DataFrame(classes)[['class_index', 'taxon_id', 'scientific_name', 'common_name']].to_csv(
        data / 'classes.csv', index=False)
    partitions = manifest[['photo_id', 'split']].copy()
    partitions['reference_class'] = manifest.taxon_id.map(mapping)
    partitions['observer_group'] = manifest.observer_id.map(codes)
    partitions[['photo_id', 'reference_class', 'observer_group', 'split']].to_csv(
        data / 'partition_membership.csv', index=False)

    provenance = {
        'origin': 'DS 4002 Group SM bird project, Maggie Parkhurst and Shriya Ramaka',
        'source_repository': 'https://github.com/shriyaramaka/DS4002-SLMB/tree/main/Project_3',
        'source_snapshot': 'Project_3(2).zip supplied November 29, 2026',
        'case_prepared_on': '2026-12-05',
        'source_analysis_manifest_sha256': sha256(manifest_path),
        'source_model_predictions_sha256': sha256(model_path),
        'source_baseline_predictions_sha256': sha256(baseline_path),
        'source_model_config_sha256': sha256(source / 'Output/ResNet/model_config.json'),
        'source_checkpoint_sha256': sha256(source / 'Output/ResNet/resnet18_selected.pt'),
        'images': 119, 'species': 12, 'source_analysis_images': 467,
        'training': 'Frozen backbone. Validation accuracy selects settings; ties favor earlier epoch then lower learning rate. No test-set tuning.',
        'changes': [
            'Only original test photographs are packaged; image bytes remain unchanged.',
            'Reference and predicted taxon IDs are preserved through the supplied class mapping.',
            'Paths are flattened to Data/images/<photo_id>.jpg.',
            'Observer IDs become stable case-specific grouping codes.',
            'Correctness columns, aggregate answers, dates, and locality text are omitted.',
            'No confidence column is supplied because the final model output contains no confidence scores.'
        ],
        'label_caveat': 'Community reference labels, not independently expert-confirmed truth.'
    }
    (data / 'provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')
    print('Built case inputs: 119 photographs and two aligned prediction sets.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-project', type=Path, required=True)
    build(parser.parse_args().source_project.resolve())
