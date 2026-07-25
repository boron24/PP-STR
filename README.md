# PP-STR

This directory contains the 180 synthetic test instances used in the computational study, a generator for creating additional synthetic instances, and a standalone NPZ loader.

## Contents

- `Instances/`: 180 compressed NPZ test instances. There are 18 `(K, M, T)` configurations and 10 instances per configuration.
- `generate_instances.py`: generates new synthetic instances according to the method described in the paper.
- `load_instance.py`: loads and validates an NPZ instance as a dictionary of Python integers and NumPy ndarrays.

Within each `(K, M, T)` configuration, the instances are numbered from 1 to 10. For example:

```text
instance_K5_M3_T14_1.npz
instance_K5_M3_T14_2.npz
...
instance_K5_M3_T14_10.npz
```

## Data schema

Every NPZ file contains the following fields.

| Field      | Type and shape     | Meaning                                                                            |
|------------|--------------------|------------------------------------------------------------------------------------|
| `K`        | integer scalar     | Number of products.                                                                |
| `M`        | integer scalar     | Number of machines.                                                                |
| `T`        | integer scalar     | Number of periods.                                                                 |
| `S`        | integer scalar     | Number of ramp-up states.                                                          |
| `C_start`  | `int64[K, M, T]`   | Startup cost for product `k` on machine `m` in period `t`.                         |
| `C_switch` | integer scalar     | Switching cost for a machine between two consecutive periods.                      |
| `D`        | `float64[K]`       | Demand of each product.                                                            |
| `P`        | `float64[K, M, T]` | Maximum quantity of product `k` that can be produced by machine `m` in period `t`. |
| `gamma`    | `float64[S]`       | Ramp-up rate of each state.                                                        |

## Loading an instance

`load_instance.py` is provided only as a reference implementation. The instance data are stored in the NPZ format and do not depend on Python. They can be accessed using any programming language or software library that supports NPZ/NPY files.

When the reference loader is used, only NumPy is required. The loader returns a regular Python dictionary: `K`, `M`, `T`, `S`, and `C_switch` are Python integers; the remaining fields are NumPy ndarrays.

The contents and shapes of a file can also be inspected from the command line:

```bash
python load_instance.py Instances/instance_K5_M3_T14_1.npz
```

## Generating new instances

`generate_instances.py` generates synthetic instances according to the instance-generation method described in the paper. Please refer to the paper for methodological details.

A random seed is mandatory so that generated instances can be reproduced. For example, the following command generates 10 instances:

```bash
python generate_instances.py --K 5 --M 3 --T 14 --count 10 --seed 2026 --output-dir Generated_Instances
```

The generated filenames follow the same naming convention as the supplied data and are always numbered from 1 to `count`.

## Requirements

- Python 3.9 or newer (only for running the provided scripts)
- NumPy (only for running the provided scripts)
