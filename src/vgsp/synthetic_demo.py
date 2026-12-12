"""Synthetic end-to-end demonstration of verification-gated spatial planning.

The demo is intentionally artificial. It illustrates the public research
architecture without reproducing the unpublished ranking algorithm, exact
physical matrices, candidate identities, or research solver implementation.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor


@dataclass(frozen=True)
class DemoResult:
    full_objective: float
    reduced_objective: float
    full_sites: tuple[int, ...]
    reduced_sites: tuple[int, ...]
    screened_pool: tuple[int, ...]
    reference_sites_retained: bool


def _robust_objective(
    loss: np.ndarray,
    site_indices,
    weights: np.ndarray,
    threshold: float,
) -> float:
    scenario_scores = []
    for s in range(loss.shape[0]):
        covered = np.any(
            loss[s, list(site_indices), :] <= threshold,
            axis=0,
        )
        scenario_scores.append(float(weights[covered].sum()))
    return min(scenario_scores)


def _solve_small_exact(
    loss: np.ndarray,
    candidates,
    weights: np.ndarray,
    threshold: float,
    budget: int,
):
    best_z = -np.inf
    best_sites = None

    for sites in combinations(candidates, budget):
        z = _robust_objective(loss, sites, weights, threshold)
        if z > best_z + 1e-12:
            best_z = z
            best_sites = tuple(int(i) for i in sites)

    return float(best_z), best_sites


def run_demo(
    *,
    seed: int = 42,
    n_candidates: int = 18,
    n_demands: int = 90,
    scenarios: int = 3,
    budget: int = 3,
    pool_size: int = 8,
    threshold_db: float = 124.0,
    figure_path: str | Path | None = None,
) -> DemoResult:
    rng = np.random.default_rng(seed)

    candidates = rng.uniform(0, 10_000, size=(n_candidates, 2))
    demands = rng.uniform(0, 10_000, size=(n_demands, 2))
    weights = rng.uniform(0.5, 1.5, size=n_demands)
    weights /= weights.sum()

    scenario_centers = np.array(
        [[2500, 2500], [7500, 2500], [5000, 7500]],
        dtype=float,
    )[:scenarios]

    X = []
    y = []
    meta = []

    for s in range(scenarios):
        severity = np.exp(
            -np.sum((demands - scenario_centers[s]) ** 2, axis=1)
            / (2 * 3000.0**2)
        )

        for i in range(n_candidates):
            distance_km = (
                np.linalg.norm(demands - candidates[i], axis=1)
                / 1000.0
            )
            fspl = (
                32.44
                + 20 * np.log10(np.maximum(distance_km, 0.02))
                + 20 * np.log10(3500.0)
            )
            directional = (candidates[i, 0] - 5000.0) / 5000.0
            reference_loss = (
                fspl
                + 12.0 * severity
                + 3.0 * np.sin(distance_km * 1.3 + s)
                + 2.0 * directional * severity
            )

            for j in range(n_demands):
                X.append(
                    [
                        distance_km[j],
                        fspl[j],
                        severity[j],
                        float(s),
                    ]
                )
                y.append(reference_loss[j])
                meta.append((s, i, j))

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)

    train_idx = rng.choice(
        len(y),
        size=int(0.60 * len(y)),
        replace=False,
    )

    model = HistGradientBoostingRegressor(
        max_iter=120,
        learning_rate=0.08,
        max_leaf_nodes=31,
        min_samples_leaf=20,
        l2_regularization=1.0,
        random_state=seed,
    )
    model.fit(X[train_idx], y[train_idx])
    predicted = model.predict(X)

    reference = np.empty((scenarios, n_candidates, n_demands))
    surrogate = np.empty_like(reference)

    for truth, pred, (s, i, j) in zip(y, predicted, meta):
        reference[s, i, j] = truth
        surrogate[s, i, j] = pred

    full_z, full_sites = _solve_small_exact(
        reference,
        range(n_candidates),
        weights,
        threshold_db,
        budget,
    )

    # Generic public screen: worst-scenario single-site predicted coverage.
    # This is deliberately simpler than the unpublished research ranking.
    screen_score = []
    for i in range(n_candidates):
        scenario_scores = []
        for s in range(scenarios):
            covered = surrogate[s, i, :] <= threshold_db
            scenario_scores.append(float(weights[covered].sum()))
        screen_score.append(min(scenario_scores))

    ranked = np.argsort(np.asarray(screen_score))[::-1]
    screened_pool = tuple(int(i) for i in ranked[:pool_size])

    reduced_z, reduced_sites = _solve_small_exact(
        reference,
        screened_pool,
        weights,
        threshold_db,
        budget,
    )

    retained = set(full_sites).issubset(screened_pool)

    if figure_path is not None:
        figure_path = Path(figure_path)
        figure_path.parent.mkdir(parents=True, exist_ok=True)

        fig = plt.figure(figsize=(7.0, 6.0))
        ax = fig.add_subplot(111)
        ax.scatter(
            demands[:, 0] / 1000,
            demands[:, 1] / 1000,
            s=12,
            alpha=0.45,
            label="Synthetic demand",
        )
        ax.scatter(
            candidates[:, 0] / 1000,
            candidates[:, 1] / 1000,
            marker="x",
            s=50,
            label="Full candidate set",
        )
        pool_xy = candidates[list(screened_pool)]
        ax.scatter(
            pool_xy[:, 0] / 1000,
            pool_xy[:, 1] / 1000,
            facecolors="none",
            s=110,
            label="Surrogate-screened pool",
        )
        selected_xy = candidates[list(reduced_sites)]
        ax.scatter(
            selected_xy[:, 0] / 1000,
            selected_xy[:, 1] / 1000,
            marker="*",
            s=180,
            label="Exact-verified selection",
        )
        ax.set_xlabel("Synthetic easting (km)")
        ax.set_ylabel("Synthetic northing (km)")
        ax.set_title("Synthetic demonstration — not research geography")
        ax.legend(loc="best")
        fig.tight_layout()
        fig.savefig(figure_path, dpi=180)
        plt.close(fig)

    return DemoResult(
        full_objective=full_z,
        reduced_objective=reduced_z,
        full_sites=full_sites,
        reduced_sites=reduced_sites,
        screened_pool=screened_pool,
        reference_sites_retained=retained,
    )


def main():
    out = Path("figures/synthetic_demo.png")
    result = run_demo(figure_path=out)

    print("Synthetic verification-gated planning demo")
    print(f"Full-reference robust objective : {result.full_objective:.6f}")
    print(f"Reduced-pool robust objective  : {result.reduced_objective:.6f}")
    print(f"Full-reference sites           : {result.full_sites}")
    print(f"Reduced-pool sites             : {result.reduced_sites}")
    print(f"Reference sites retained       : {result.reference_sites_retained}")
    print(f"Figure                         : {out}")


if __name__ == "__main__":
    main()
