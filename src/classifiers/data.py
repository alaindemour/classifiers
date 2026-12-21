"""Synthetic datasets used across notebooks."""

import numpy as np
import pandas as pd


def two_gaussians(
    n: int = 200,
    separation: float = 2.0,
    seed: int = 0,
) -> pd.DataFrame:
    """Two 2-D Gaussian blobs, one per class, `separation` apart along x1.

    Returns a frame with columns x1, x2 and y (0 or 1), n rows per class.
    """
    rng = np.random.default_rng(seed)
    neg = rng.normal(loc=(-separation / 2, 0.0), size=(n, 2))
    pos = rng.normal(loc=(separation / 2, 0.0), size=(n, 2))
    frame = pd.DataFrame(np.vstack([neg, pos]), columns=["x1", "x2"])
    frame["y"] = np.repeat([0, 1], n)
    return frame
