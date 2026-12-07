# Scripts

1. Install requirements.txt from the repository root with python -m pip install -r Scripts/requirements.txt.
2. Run python Scripts/check_setup.py to verify all supplied tables and photographs. This checks integrity, not your analytical answers.
3. Open jupyter lab Scripts/01_evaluate_birds_STARTER.ipynb. Run the setup cells and complete the labeled tasks. Outputs belong in Output/. No model training or GPU is needed.

build_case_data.py is an optional maintainer tool. Run python Scripts/build_case_data.py --source-project /path/to/Project_3 to recreate the teaching subset from the original Group SM project. The original source data, saved model predictions, and baseline predictions must be present. It is unnecessary for students because all case inputs are included.

build_handouts.py regenerates Hook.pdf, Rubric.pdf, and the two printable companion readings. The editable text lives in the script and in the accompanying Markdown documents. If you revise source wording, keep the PDF and Markdown versions synchronized. Run python Scripts/build_handouts.py --repo-url https://github.com/mparkhurst8996/Bird-Classifier-Case-Study after any repository URL change. This also updates case_config.json.

Every script has header comments describing its purpose and inputs. The starter notebook has no completed accuracy or recall calculations. Optional scikit-learn metrics are documented in Supplemental_Materials/02_Technical_Guide.pdf.


build_source_readings.py regenerates the two published-source reading PDFs and Markdown copies from Supplemental_Materials/source_excerpts.json without internet. Source licenses and attribution are preserved. Print Source_1_Google_Metrics.pdf and Source_2_scikit_learn_Confusion_Matrix.pdf for the hard-copy packet.
