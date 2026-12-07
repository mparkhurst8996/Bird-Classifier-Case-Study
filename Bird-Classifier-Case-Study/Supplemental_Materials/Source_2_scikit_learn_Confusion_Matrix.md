# Confusion Matrix Documentation

scikit-learn developers

Original: sklearn.metrics.confusion_matrix

https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html

Retrieved December 5, 2026. Published technical-documentation excerpt: signature, definition, selected parameters, and first example. Other sections and illustrations omitted. Mathematical subscripts use bracket notation; whitespace normalized.

```python
confusion_matrix(y_true, y_pred, *, labels=None,
                 sample_weight=None, normalize=None)
```

Compute confusion matrix to evaluate the accuracy of a classification.

By definition a confusion matrix C is such that C[i, j] is equal to the number of observations known to be in group i and predicted to be in group j .

Thus in binary classification, the count of true negatives is C[0, 0] , false negatives is C[1, 0] , true positives is C[1, 1] and false positives is C[0, 1] .

## Selected parameters

y_true array-like of shape (n_samples,): Ground truth (correct) target values.

y_pred array-like of shape (n_samples,): Estimated targets as returned by a classifier.

labels array-like of shape (n_classes,), default=None: List of labels to index the matrix. This may be used to reorder or select a subset of labels. If None is given, those that appear at least once in y_true or y_pred are used in sorted order.

normalize {‘true', ‘pred', ‘all'}, default=None: Normalizes confusion matrix over the true (rows), predicted (columns) conditions or all the population. If None, confusion matrix will not be normalized.

## Example from the documentation

```python
>>> from sklearn.metrics import confusion_matrix
>>> y_true = [2, 0, 2, 2, 0, 1]
>>> y_pred = [0, 0, 2, 2, 0, 2]
>>> confusion_matrix(y_true, y_pred)
array([[2, 0, 0],
       [0, 0, 1],
       [1, 0, 2]])
```

## Case connection

Case connection (Maggie Parkhurst): Use class indices from classes.csv as the labels argument so both axes retain all twelve species. Rows represent supplied reference species and columns represent predicted species. The example above is from the documentation and is unrelated to the bird-case answers.

## Source license

https://github.com/scikit-learn/scikit-learn/blob/main/COPYING

BSD 3-Clause License

Copyright (c) 2007-2026 The scikit-learn developers.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
