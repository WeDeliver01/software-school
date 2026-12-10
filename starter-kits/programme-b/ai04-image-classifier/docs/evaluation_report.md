# Evaluation report

## 1. Data
Counts per category and split. Anything unusual you found while looking at the images.

## 2. Experiments
Table of at least six runs from models/runs.csv (or MLflow / TensorBoard): what changed, validation
accuracy, training time. What each comparison taught you, and why you chose the final model.

## 3. Test set results (run once, at the end)
- Accuracy:
- Per-class precision and recall (table):
- Confusion matrix (image from classifier.evaluate):
- Which categories are confused, and a likely reason.

## 4. Error analysis
Twenty misclassified test images (from predictions_test.csv): for each, true and predicted category,
confidence, and a short note. Group them into patterns.

## 5. Review threshold
How you chose it (on validation), the value, and on the test set: coverage, review rate and the error
rate among auto-accepted images. The trade-off curve if you plotted it.

## 6. Export and performance
ONNX parity result (images compared, maximum difference). Quantisation, if tried, with its accuracy
cost. Latency benchmark: p50 and p95 over 200 requests, the machine, and threads used.
