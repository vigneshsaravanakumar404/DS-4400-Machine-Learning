"""DS 4400 Puzzle 2: Pitch Budget, draft finite-population simulator.

Public interface: PitchLab.sample, PitchLab.evaluate, smoothed_histogram,
summarize. The source population is the supplied 100,000-row data set.
Only use public methods. Do not inspect the private data or pool indices.
"""

from pathlib import Path
import numbers
import numpy as np

# Fixed categories include tails, so every finite angle belongs to a bin.
BIN_EDGES = np.r_[-np.inf, np.arange(0., 81., 10.), np.inf]
KL_TOLERANCE = 0.02  # Natural logarithms: nats.
RMSE_RATIO_TOLERANCE = 1.10


def smoothed_histogram(angles, bin_edges=BIN_EDGES, alpha=1.0):
    """q_j=(count_j+alpha)/(n+alpha*K); alpha>0 prevents zero estimated mass."""
    x = np.asarray(angles, dtype=float).ravel()
    edges = np.asarray(bin_edges, dtype=float)
    if len(x) == 0 or not np.isfinite(x).all():
        raise ValueError('Angles must be a nonempty finite array.')
    if not np.isfinite(alpha) or alpha <= 0:
        raise ValueError('alpha must be finite and positive.')
    if edges.ndim != 1 or len(edges) < 2 or not np.all(np.diff(edges) > 0):
        raise ValueError('Bin edges must be strictly increasing.')
    counts, _ = np.histogram(x, bins=edges)
    if counts.sum() != len(x):
        raise ValueError('Bin edges must include every observation.')
    return (counts + alpha) / (len(x) + alpha * len(counts))


def _kl(p, q):
    q = np.asarray(q, dtype=float)
    if q.shape != p.shape or not np.isfinite(q).all() or np.any(q < 0):
        raise ValueError(f'q must have shape {p.shape}, with finite nonnegative entries.')
    if not np.isclose(q.sum(), 1., atol=1e-8):
        raise ValueError('q must sum to 1.')
    positive = p > 0
    if np.any(q[positive] == 0):
        return float('inf')
    return max(0., float(np.sum(p[positive] * np.log(p[positive] / q[positive]))))


def summarize(records):
    """Summarize all trials, including failures; variability is over training samples."""
    if not records:
        raise ValueError('Provide at least one trial.')
    kl = np.array([r['kl_nats'] for r in records])
    rmse = np.array([r['rmse'] for r in records])
    ratio = np.array([r['rmse_ratio'] for r in records])
    return dict(trials=len(records), failed_trials=sum(r['error'] is not None for r in records),
                mean_kl=float(kl.mean()), median_kl=float(np.median(kl)),
                p90_kl=float(np.quantile(kl, .90, method='nearest')),
                mean_rmse=float(rmse.mean()), median_rmse=float(np.median(rmse)),
                p90_rmse=float(np.quantile(rmse, .90, method='nearest')),
                mean_rmse_ratio=float(ratio.mean()),
                kl_success_rate=float(np.mean([r['kl_success'] for r in records])),
                joint_success_rate=float(np.mean([r['joint_success'] for r in records])))


class PitchLab:
    """Repeated samples from a fixed pool; disjoint development/final scoring rows.

    The learner gets paired training angles/spin rates and unlabeled evaluation
    angles. Its estimate function must fit using only that call's training data.
    The 100,000-row population and 70k/15k/15k split are fixed across all calls.
    """

    def __init__(self, data_dir=None):
        root = Path(__file__).resolve().parent if data_dir is None else Path(data_dir)
        with np.load(root / '_pitch_population.npz', allow_pickle=False) as data:
            self._data = {key: data[key] for key in data.files}
        self.bin_edges = BIN_EDGES.copy()
        self.n_population = 100_000
        self.max_training_samples = len(self._data['train_x'])

    def sample(self, n, seed=0):
        """Public development draw: X=(n,1), y=(n,); pairs stay together.

        Same seed with increasing n gives nested samples; this is useful for
        paired comparisons. Different draws can overlap in the fixed pool.
        """
        return self._draw(n, seed, namespace=0)

    def _draw(self, n, seed, namespace):
        if isinstance(n, bool) or not isinstance(n, numbers.Integral) or not 1 <= n <= self.max_training_samples:
            raise ValueError(f'n must be an integer from 1 to {self.max_training_samples}.')
        if isinstance(seed, bool) or not isinstance(seed, numbers.Integral) or seed < 0:
            raise ValueError('seed must be a nonnegative integer.')
        rng = np.random.default_rng(np.random.SeedSequence([int(seed), namespace, 44002]))
        idx = rng.permutation(self.max_training_samples)[:n]
        return self._data['train_x'][idx, None].copy(), self._data['train_y'][idx].copy()

    def evaluate(self, estimate, n=200, seeds=range(5), split='development'):
        """Call estimate(X_train, y_train, X_query, bin_edges) for each seed. 
        Your estimate function returns ten probabilities and one predicted spin 
        rate per query angle. evaluate returns one score dictionary per seed.

        Return {'probabilities': q, 'predictions': y_hat}; shapes are (10,) and
        (n_query,). q estimates angle-bin masses, not continuous densities.
        Prediction error is scored against hidden spin-rate observations.
        RMSE ratio compares with one linear model fitted to all 70,000 training
        rows and scored on the same evaluation rows. Targets are draft goals.
        """
        if split not in ('development', 'final'):
            raise ValueError("split must be 'development' or 'final'.")
        seeds = list(seeds)
        if len(seeds) == 0 or len(set(seeds)) != len(seeds):
            raise ValueError('Provide a nonempty list of distinct seeds.')
        namespace = 0 if split == 'development' else 1
        x_query = self._data[f'{split}_x'][:, None]
        truth = self._data[f'{split}_y']
        reference = self._data[f'{split}_reference_prediction']
        reference_rmse = float(np.sqrt(np.mean((truth - reference) ** 2)))
        records = []
        for seed in seeds:
            x, y = self._draw(n, seed, namespace)
            row = dict(seed=int(seed), n=int(n), split=split,
                       reference_rmse=reference_rmse, error=None)
            try:
                result = estimate(x, y, x_query.copy(), self.bin_edges.copy())
                divergence = _kl(self._data['population_probabilities'], result['probabilities'])
                pred = np.asarray(result['predictions'], dtype=float)
                if pred.shape != truth.shape or not np.isfinite(pred).all():
                    raise ValueError(f'predictions must be finite and shape {truth.shape}.')
                rmse = float(np.sqrt(np.mean((truth - pred) ** 2)))
                r2 = float(1 - np.sum((truth - pred) ** 2) / np.sum((truth - truth.mean()) ** 2))
            except Exception as exc:
                divergence, rmse, r2 = float('inf'), float('inf'), float('-inf')
                row['error'] = f'{type(exc).__name__}: {exc}'
            ratio = rmse / reference_rmse
            row.update(kl_nats=divergence, rmse=rmse, rmse_ratio=ratio, r2=r2,
                       kl_success=divergence <= KL_TOLERANCE,
                       joint_success=divergence <= KL_TOLERANCE and ratio <= RMSE_RATIO_TOLERANCE)
            records.append(row)
        return records
