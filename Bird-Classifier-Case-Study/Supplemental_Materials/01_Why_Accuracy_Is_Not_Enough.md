# Why Accuracy Is Not Enough

Original companion reading for this case.

## A headline can hide the mistakes

Imagine a classifier evaluated on ten photographs: nine sparrows and one heron. Predicting sparrow every time gets nine answers right, but never identifies the heron. This is a synthetic illustration, not a result from the bird case. A high overall score can coexist with a complete failure for one species.

## Two questions to keep separate

Accuracy asks how many of all the photographs match the supplied reference label. Recall for a particular species asks how many photographs of that reference species the classifier identifies correctly. Report each species' sample size beside recall: a result based on two photographs carries much less information than one based on many photographs [1].

## Why the baseline matters

A classifier needs a comparison. Here the baseline always predicts the species most frequent in the original training data. It is deliberately simple. Beating it shows value beyond that rule, but does not automatically make a system suitable for every educational setting.

## Your decision has a context

For an educational worksheet, occasional mistakes might be acceptable if a knowledgeable person checks labels. A stand-alone guide makes a different promise. Your recommendation should connect the observed errors to the proposed use, rather than treating a target percentage as the entire decision.

## What the photographs cannot prove

A dark or distant image may help explain why a task is difficult, but looking at it does not prove which feature drove the model. Reference labels can also be wrong. In this case, treat the labels as community identifications and keep observations separate from causal explanations.

## Read next

Use the technical guide to construct the matrix and calculate species-level recall. Then consult the published Google explainer [1] for more examples of choosing evaluation metrics. The case asks you to evaluate fixed predictions, not to train until you obtain a preferred number.

[1] Google ML Crash Course: https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall
