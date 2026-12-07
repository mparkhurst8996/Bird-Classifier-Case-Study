# From Predictions to a Confusion Matrix

Original companion technical reading; example numbers are synthetic.

## 1. Match records before scoring

Join predictions and labels by photo_id, with one-to-one validation. Do not assume their row order is identical. A prediction is correct when its predicted class equals the supplied reference class. Accuracy is the number correct divided by the number evaluated.

## 2. Read a confusion matrix

Rows represent reference classes and columns represent predicted classes. The diagonal contains matches; off-diagonal cells contain errors. For example, a cell in the heron row and sparrow column counts reference herons predicted as sparrows. This is the orientation used by scikit-learn [2].

## 3. Compute recall from rows

For species i, divide the diagonal entry C[i,i] by the sum of row i. The row sum is the reference support. Include all 12 classes even if the model never predicts a particular class. A zero-support row has undefined recall; it should not be silently interpreted as zero. All 12 reference species are present in this case.

## 4. Preserve a consistent class order

Use classes.csv, ordered by class_index, for both axes. Otherwise a mislabeled axis can create a convincing but incorrect figure. The minimal synthetic example below illustrates the API; it does not use case data or provide the case answers.

```python
from sklearn.metrics import confusion_matrix
reference = [0, 0, 1, 1]  # Synthetic example only
predicted = [0, 1, 1, 1]
C = confusion_matrix(reference, predicted, labels=[0, 1])
# C is [[1, 1], [0, 2]]; rows are reference classes.
```

## 5. Interpret before recommending

Inspect which reference classes are confused and how much evidence each row contains. Compare both models on the same images. The final prediction files do not contain confidence scores. More data from new observers would strengthen a future evaluation; adjusting a model until this test set looks good would weaken that claim.

[2] scikit-learn: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
