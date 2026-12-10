"""Choosing the human-review threshold.

Images whose top probability is below the threshold go to a person. The
brief requires the error rate among auto-accepted images to stay under 3%.
Choose the threshold on the validation split, then report it on the test
split once.
"""

from __future__ import annotations

import numpy as np  # noqa: F401


def review_stats(confidences, correct, threshold: float) -> dict:
    """For a threshold, return {"threshold", "coverage", "review_rate", "accepted_error", "accepted"}.

    coverage: share of images auto-accepted (confidence >= threshold).
    accepted_error: share of auto-accepted images that are wrong (0.0 if none accepted).
    """
    raise NotImplementedError("TODO: review_stats")


def choose_threshold(confidences, correct, max_error: float = 0.03) -> float:
    """Return the lowest threshold whose auto-accepted error rate is strictly below max_error.

    The lowest such threshold auto-accepts the most images. Images with
    equal confidence are accepted or rejected together. If no threshold
    meets the target, return 1.0 so that every image goes to review.
    """
    raise NotImplementedError("TODO: choose_threshold")
