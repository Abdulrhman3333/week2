import pandas as pd
import numpy as np

# Resample each group with replacement
# Compute difference in means for each resample
# Return observed difference and 95% confidence interval


def bootstrap_diff_means(a, b, n_boot=2000, seed=0):
    
    a_edited = pd.to_numeric(a, errors="coerce").dropna().to_numpy()
    b_edited = pd.to_numeric(b, errors="coerce").dropna().to_numpy()
    
    difference_mean = a_edited.mean() - b_edited.mean()

    rng = np.random.default_rng(seed)
    
    difference = []

    assert len(a_edited) > 0 and len(b_edited) > 0, "Empty group after cleaning"

    for i in range(n_boot):
        a_choices = rng.choice(a_edited, size=len(a_edited), replace=True)
        b_choices = rng.choice(b_edited, size=len(b_edited), replace=True)
        difference.append(a_choices.mean() - b_choices.mean())
    
    difference = np.array(difference)
    return {
        "difference_mean": difference_mean,
        "lo": np.quantile(difference, 2.5 / 100),
        "hi": np.quantile(difference, 97.5 / 100),
    }