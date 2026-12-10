# Model card: product image classifier

## Model details
Version (model_version from model.json), architecture, training date, owner.

## Intended use
Suggests one of six categories for seller-uploaded product photos. The seller can change it.
Low-confidence images go to human review. Not intended for: (fill in).

## Data
Source and licence of the images, counts per category, splits, known gaps.

## Performance
Test accuracy and per-category results. Review threshold, coverage and auto-accepted error.
Latency p95 on the reference machine.

## Limitations
For example: product types outside the six categories, poor light, several products in one photo,
packaging photos, screenshots. Which categories are most often confused.

## Review process
What happens to a flagged image, who reviews it, and how corrections could feed the next training run.

## Monitoring
What you would watch in production: share of images sent to review, confidence distribution,
seller overrides per category.
