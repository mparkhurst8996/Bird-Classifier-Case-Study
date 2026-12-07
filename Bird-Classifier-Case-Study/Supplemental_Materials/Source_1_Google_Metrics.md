# Accuracy and Recall

Google - Machine Learning Crash Course

Original: Classification: Accuracy, recall, precision, and related metrics

https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall

Retrieved December 5, 2026. Published-source excerpt: opening, Accuracy, and Recall sections. Navigation, other metrics, illustrations, and exercises omitted. Equations rendered as equivalent linear expressions; whitespace normalized.

Text adapted from Google for Developers, licensed under Creative Commons Attribution 4.0: https://creativecommons.org/licenses/by/4.0/. Site terms: https://developers.google.com/terms/site-policies. No Google endorsement is implied.

True and false positives and negatives are used to calculate several useful metrics for evaluating models. Which evaluation metrics are most meaningful depends on the specific model and the specific task, the cost of different misclassifications, and whether the dataset is balanced or imbalanced.

All of the metrics in this section are calculated at a single fixed threshold, and change when the threshold changes. Very often, the user tunes the threshold to optimize one of these metrics.

## Accuracy

Accuracy is the proportion of all classifications that were correct, whether positive or negative. It is mathematically defined as:

Accuracy = correct classifications / total classifications = (TP + TN) / (TP + TN + FP + FN)

In the spam classification example, accuracy measures the fraction of all emails correctly classified.

A perfect model would have zero false positives and zero false negatives, and therefore an accuracy of 1.0, or 100%.

Because it incorporates all four outcomes from the confusion matrix (TP, FP, TN, FN), given a balanced dataset, with similar numbers of examples in both classes, accuracy can serve as a coarse-grained measure of model quality. For this reason, it is often the default evaluation metric used for generic or unspecified models carrying out generic or unspecified tasks.

However, when the dataset is imbalanced, or where one kind of mistake (FN or FP) is more costly than the other, which is the case in most real-world applications, it's better to optimize for one of the other metrics instead.

For heavily imbalanced datasets, where one class appears very rarely, say 1% of the time, a model that predicts negative 100% of the time would score 99% on accuracy, despite being useless.

Note: In machine learning (ML), words like recall , precision , and accuracy have mathematical definitions that may differ from, or be more specific than, more commonly used meanings of the word.

## Recall, or true positive rate

The true positive rate (TPR) , or the proportion of all actual positives that were classified correctly as positives, is also known as recall .

Recall is mathematically defined as:

Recall = correctly classified actual positives / all actual positives = TP / (TP + FN)

False negatives are actual positives that were misclassified as negatives, which is why they appear in the denominator. In the spam classification example, recall measures the fraction of spam emails that were correctly classified as spam. This is why another name for recall is probability of detection : it answers the question "What fraction of spam emails are detected by this model?"

A hypothetical perfect model would have zero false negatives and therefore a recall (TPR) of 1.0, which is to say, a 100% detection rate.

In an imbalanced dataset where the number of actual positives is very low, recall is a more meaningful metric than accuracy because it measures the ability of the model to correctly identify all positive instances. For applications like disease prediction, correctly identifying the positive cases is crucial. A false negative typically has more serious consequences than a false positive. For a concrete example comparing recall and accuracy metrics, see the notes in the definition of recall .

## Case connection

Case connection (Maggie Parkhurst): The source uses binary examples. For this twelve-species case, calculate overall top-1 accuracy and then recall separately for each reference species. The labels are supplied community identifications. Evaluate the fixed predictions; do not tune thresholds or discard difficult photographs.
