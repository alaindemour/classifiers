"""Helpers for measuring calibration."""

import numpy as np
import pandas as pd


def logit(p: np.ndarray) -> np.ndarray:
    """Log-odds of a probability."""
    return np.log(p / (1 - p))


def reliability_table(scores: np.ndarray, y: np.ndarray, bins: int = 10) -> pd.DataFrame:
    """Compare predicted and observed rates in equal-sized score bands.

    Episodes are sorted by score and cut into `bins` groups of equal size. For
    each group the table gives the mean score, the observed rate of positives
    and the number of episodes.
    """
    frame = pd.DataFrame({"score": scores, "y": y})
    band = pd.qcut(frame["score"], bins, labels=False, duplicates="drop")
    return (
        frame.groupby(band)
        .agg(mean_score=("score", "mean"), observed_rate=("y", "mean"), n=("y", "size"))
        .reset_index(drop=True)
    )
