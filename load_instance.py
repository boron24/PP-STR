from __future__ import annotations

import argparse
import numpy as np

from pathlib import Path


REQUIRED_FIELDS = {
    "K",
    "M",
    "T",
    "S",
    "C_start",
    "C_switch",
    "D",
    "P",
    "gamma",
}


def load_instance(path: str | Path) -> dict[str, int | np.ndarray]:
    path = Path(path)
    with np.load(path, allow_pickle=False) as archive:
        missing = REQUIRED_FIELDS.difference(archive.files)
        if missing:
            raise ValueError(f"Missing fields in {path}: {sorted(missing)}")

        K = int(archive["K"].item())
        M = int(archive["M"].item())
        T = int(archive["T"].item())
        S = int(archive["S"].item())
        C_switch = int(archive["C_switch"].item())
        C_start = np.array(archive["C_start"], dtype=np.int64, copy=True)
        D = np.array(archive["D"], dtype=np.float64, copy=True)
        P = np.array(archive["P"], dtype=np.float64, copy=True)
        gamma = np.array(archive["gamma"], dtype=np.float64, copy=True)

    return {
        "K": K,
        "M": M,
        "T": T,
        "S": S,
        "C_start": C_start,
        "C_switch": C_switch,
        "D": D,
        "P": P,
        "gamma": gamma,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", type=Path)
    args = parser.parse_args()

    instance = load_instance(args.instance)
    for name, value in instance.items():
        if isinstance(value, np.ndarray):
            print(f"{name}: shape={value.shape}, dtype={value.dtype}")
        else:
            print(f"{name}: {value}")


if __name__ == "__main__":
    main()
