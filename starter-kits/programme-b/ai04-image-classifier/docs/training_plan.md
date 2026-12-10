# Training plan

Submit this after running the baseline (lesson 20 exercise).

## Baseline result
- Config file:
- Validation accuracy:
- Training time per epoch, and hardware:

## Architecture
Which pretrained backbone, why, and its expected CPU latency at your image size.

## Augmentation
List each augmentation and why it suits product photos. Say which ones you rejected and why
(for example, vertical flips: sellers do not photograph chairs upside down).

## Training strategy
Head only first, then which layers you will unfreeze, learning rates, early stopping patience.

## Target metrics
- Validation accuracy target:
- Auto-accepted error target on validation (keep a margin below 3%):
- Coverage you hope to reach at that error:
- p95 latency target:

## Planned experiments
At least six runs, one change each. For each: the question it answers.
