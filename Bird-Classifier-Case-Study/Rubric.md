# Bird Classifier Evaluation Rubric

## Why am I doing this?

Use supplied model predictions to make an evidence-based recommendation. Learn how an overall accuracy score can conceal species-level differences, and communicate what this small evaluation sample can and cannot establish.

## Preparation

Read Hook.pdf and the two published-source readings identified in Supplemental_Materials/README.md. The two case companion guides are optional support. You should be comfortable loading a CSV and making a basic Python plot. The starter notebook supplies loading, alignment, and plotting scaffolding. No model training is required.

## What am I going to do?

1. Check the supplied files and retain all 119 evaluation photographs. Join by photo_id and confirm that both prediction sets cover the same images. Use the provided class mapping.
2. Calculate each model's correct count and overall accuracy. Compare with the fixed baseline and the original 80% project target. Express the improvement in percentage points, not as an ambiguous percent increase.
3. Calculate support and recall for all 12 reference species. Create a confusion matrix with clearly identified reference and prediction axes. Explain one strong result, one weak result, and one recurring misclassification.
4. Inspect two correct and two incorrect predictions. Discuss visible image challenges as possibilities, not proven causes. Retain photographer credit, source, and license information.
5. Write a recommendation for the fictional organization. Explain at least two limitations, including uncertainty in reference labels or sample coverage. Explain observer separation and propose one specific next evaluation.

## What will I submit?

Submit a two-page PDF recommendation brief containing the accuracy-comparison figure and confusion matrix, plus an executed notebook and the generated tables/figures. Keep prose concise (roughly 350-500 words, excluding captions and references). The brief should stand on its own for a nontechnical reader. Include the four reviewed photographs in the notebook; they need not all fit in the brief.

## Criteria

| Category | Meets expectations |
|---|---|
| Input integrity | Uses all 119 photographs; aligns both models by unique photo_id; retains the supplied labels and prediction rules. |
| Model comparison | Reports correct counts and accuracy for both models; compares with the baseline and 80% target; states the difference in percentage points. |
| Species-level evaluation | Reports support and recall for all 12 species. Discusses at least one strong and one weak result with their sample sizes. |
| Figures | Includes a labeled accuracy comparison and a 12-class confusion matrix. Defines matrix orientation and interprets one error pattern using counts. |
| Image inspection | Reviews two correct and two incorrect predictions. Gives source credits and licenses; distinguishes observations from claims about model reasoning. |
| Recommendation | Makes a clear recommendation for educational use, supported by numerical and visual evidence. Addresses at least two limitations and a specific next evaluation. |
| Reproducibility | Completed notebook runs from top to bottom with relative paths. Figures and tables are in Output/ and agree with the brief. |
| Communication and sources | Brief is two pages, readable, and written for a nontechnical audience. Defines key terms and cites readings and image sources. |

Use REFERENCES.md and photographer credits. Acknowledge assistance. Different recommendations can meet expectations if supported by evidence.
