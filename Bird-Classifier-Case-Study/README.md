# Can You Trust This Bird Classifier?

A teaching case prepared by Maggie Parkhurst for second-year UVA students, based on Group SM's DS 4002 bird-identification project.

Repository: https://github.com/mparkhurst8996/Bird-Classifier-Case-Study

## The student's role

You are the analyst for a fictional local nature organization considering a bird classifier for educational materials. Evaluate fixed model predictions against supplied community reference labels and a simple baseline, then recommend whether and how to use the classifier. This is an evaluation case, not a model-training assignment.

## Start here

1. Read [Hook.pdf](Hook.pdf) for the scenario and mission.
2. Read [Rubric.pdf](Rubric.pdf) for the tasks and assessment criteria.
3. Read the two published-source excerpts identified in [Supplemental_Materials](Supplemental_Materials/README.md). The case-specific companion guides provide additional help.
4. Install Python 3.10+ and the packages in Scripts/requirements.txt. Open a terminal in the extracted repository folder and run `python -m pip install -r Scripts/requirements.txt`. A virtual environment is recommended. The notebook uses pandas, NumPy, matplotlib, Pillow, and IPython; scikit-learn provides optional metric helpers. JupyterLab runs the notebook and ReportLab rebuilds handouts. The supplied setup and scaffold were checked on Linux/CPU; relative paths support macOS and Windows as well.
5. Run `python Scripts/check_setup.py`. It should report matching input IDs, 119 valid photographs, 12 classes, and separated observer groups.
6. Open `jupyter lab Scripts/01_evaluate_birds_STARTER.ipynb`. Run the setup cells and complete Tasks A-D. The starter runs without completing the unanswered calculations; messages identify unfinished tasks.
7. Save your figures and tables in Output/, write the two-page recommendation brief, then restart and run your completed notebook from top to bottom.

A GPU, PyTorch, source API access, and the original large model checkpoint are unnecessary. Suggested effort is 2-4 hours, depending on Python experience. Numerical evaluation must retain all 119 photographs. Success is a justified and reproducible recommendation, not an accuracy improvement or a particular yes/no decision.

## Repository map

- **Hook.pdf / Hook.md**: one-page scenario and mission.
- **Rubric.pdf / Rubric.md**: two-page student assignment and criteria.
- **README.md**: orientation and run instructions.
- **REFERENCES.md**: IEEE-style sources and original project attribution.
- **LICENSE.md**: original-code/material terms; source photo permissions remain separate.
- **case_config.json**: author, date, and actual repository URL used by handout generation.
- **Data/**: README, 119 test photographs, image_manifest.csv, image_credits.csv, model_predictions.csv, baseline_predictions.csv, classes.csv, partition_membership.csv, provenance.json.
- **Scripts/**: README, requirements.txt, 01_evaluate_birds_STARTER.ipynb, check_setup.py, build_case_data.py, build_handouts.py, build_source_readings.py.
- **Supplemental_Materials/**: README, two print-ready published-source excerpts with Markdown copies and license notices, two optional case-specific companion guides, and cached source excerpts for offline rebuilding.
- **Output/**: README explaining the student's expected outputs. No completed answer key is supplied.

## Data and scope

The course project retained 467 photographs of 12 bird species. This case contains all 119 original test photographs and two fixed sets of predictions from the final uploaded project snapshot (Project_3(2).zip). Source labels are community identifications, not independently expert-confirmed truth. Contributor group codes replace original observer IDs. Confidence scores are absent because the final project prediction file does not supply them. Original image bytes and photographer/source/license information remain. Date and locality fields are omitted from case CSVs. See Data/README.md for the complete dictionary and limitations.

This package deliberately omits model-training code, completed aggregate metrics, and solution figures. The published source project may reveal its overall result; the task is to verify predictions, interpret species-level differences, and defend a use recommendation, not to guess a hidden number.

## Recreating materials

All inputs needed by the student are included. To rebuild the teaching subset from a local original project, see Scripts/build_case_data.py. To rebuild PDFs after a wording or URL change, run `python Scripts/build_handouts.py --repo-url https://github.com/mparkhurst8996/Bird-Classifier-Case-Study`. Run `python Scripts/build_source_readings.py` to recreate the published-source PDFs offline from their cached excerpts. Keep editable Markdown, source excerpts, and generated PDFs consistent when revising.


## Acknowledgements and permissions

Case-study author: Maggie Parkhurst. Original project: Maggie Parkhurst and Shriya Ramaka, DS 4002 Group SM, University of Virginia. The organization and advisory scenario are fictional. Do not imply endorsement by UVA, iNaturalist, or any real nature organization. Source photographs retain their own recorded licenses and credits.

## References

See [REFERENCES.md](REFERENCES.md). Photo-level sources are in [Data/image_credits.csv](Data/image_credits.csv).
