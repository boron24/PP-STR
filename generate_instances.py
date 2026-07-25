from __future__ import annotations

import argparse
import numpy as np

from pathlib import Path


GAMMA = np.array([0.5, 0.7, 0.8, 0.9, 1.0], dtype=np.float64)


def generate_instance(K: int, M: int, T: int, rng: np.random.Generator) -> dict[str, int | np.ndarray]:
    """Generate one instance and return the public data fields."""

    # Draw total demand and split it randomly among products.
    total_demand = rng.uniform(100.0 * M * T, 2000.0 * M * T)
    demand_shares = rng.dirichlet(np.ones(K, dtype=np.float64))
    D = np.asarray(total_demand * demand_shares, dtype=np.float64)

    # Draw the compatible machines for every product.
    compatible = np.zeros((K, M), dtype=bool)
    for k in range(K):
        machine_count = int(rng.integers(1, M + 1))
        machines = rng.choice(M, size=machine_count, replace=False)
        compatible[k, machines] = True

    # Ensure that every machine can produce at least one product.
    for m in np.flatnonzero(~compatible.any(axis=0)):
        compatible[int(rng.integers(0, K)), m] = True

    # Draw the maximum quantity for each product and then for every compatible product-machine pair.
    product_maximum = rng.uniform(1000.0, 5000.0, size=K)
    quantity_by_machine = np.zeros((K, M), dtype=np.float64)
    for k in range(K):
        machines = np.flatnonzero(compatible[k])
        quantity_by_machine[k, machines] = rng.uniform(
            0.6 * product_maximum[k],
            1.4 * product_maximum[k],
            size=machines.size,
        )
    P = np.repeat(quantity_by_machine[:, :, None], T, axis=2)

    return {
        "K": K,
        "M": M,
        "T": T,
        "S": int(GAMMA.size),
        "C_start": np.ones((K, M, T), dtype=np.int64),
        "C_switch": 1,
        "D": D,
        "P": np.asarray(P, dtype=np.float64),
        "gamma": GAMMA.copy(),
    }


def save_instance(instance: dict[str, int | np.ndarray], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        path,
        K=np.int64(instance["K"]),
        M=np.int64(instance["M"]),
        T=np.int64(instance["T"]),
        S=np.int64(instance["S"]),
        C_start=np.asarray(instance["C_start"], dtype=np.int64),
        C_switch=np.int64(instance["C_switch"]),
        D=np.asarray(instance["D"], dtype=np.float64),
        P=np.asarray(instance["P"], dtype=np.float64),
        gamma=np.asarray(instance["gamma"], dtype=np.float64),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--K", type=int, required=True, help="Number of products")
    parser.add_argument("--M", type=int, required=True, help="Number of machines")
    parser.add_argument("--T", type=int, required=True, help="Number of periods")
    parser.add_argument("--count", type=int, default=1, help="Number of instances")
    parser.add_argument("--seed", type=int, required=True, help="Master random seed")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("Generated_Instances"),
        help="Directory for generated NPZ files",
    )
    args = parser.parse_args()

    if args.count <= 0:
        parser.error("--count must be positive")

    child_seeds = np.random.SeedSequence(args.seed).spawn(args.count)
    for index, child_seed in enumerate(child_seeds, start=1):
        instance = generate_instance(args.K, args.M, args.T, np.random.default_rng(child_seed))
        path = args.output_dir / f"instance_K{args.K}_M{args.M}_T{args.T}_{index}.npz"
        save_instance(instance, path)


if __name__ == "__main__":
    main()
