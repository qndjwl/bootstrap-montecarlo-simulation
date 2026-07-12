
import numpy as np
import pandas as pd

def bootstrap_diff_means_ci(df, group, value, g1, g2, n_boot=1000, ci=0.95, random_state=545):

    rng = np.random.default_rng(random_state)

    x = df.loc[df[group] == g1, value].to_numpy()
    y = df.loc[df[group] == g2, value].to_numpy()

    obs_diff = y.mean() - x.mean()
    boot_diffs = np.empty(n_boot)

    for i in range(n_boot):
        x_boot = rng.choice(x, size=len(x), replace=True)
        y_boot = rng.choice(y, size=len(y), replace=True)
        boot_diffs[i] = y_boot.mean() - x_boot.mean()

    alpha = 1 - ci
    lower = np.percentile(boot_diffs, 100 * alpha / 2)
    upper = np.percentile(boot_diffs, 100 * (1 - alpha / 2))

    return obs_diff, (lower, upper), boot_diffs
