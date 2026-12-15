# Day 3 timing

Mean of 3 runs, milliseconds. Columns for n = 50, 100, 200 are Python `matmul` on lists, the same `matmul` on NumPy arrays, then `np.matmul`. n = 400, 800, 1600 time only `np.matmul`.

| n | lists | arrays via `matmul` | `np.matmul` |
|---:|---:|---:|---:|
| 50 | 5.90 | 27.9 | 0.0131 |
| 100 | 47.2 | 219 | 0.0181 |
| 200 | 378 | 1754 | 0.0804 |
| 400 | | | 0.411 |
| 800 | | | 3.74 |
| 1600 | | | 29.4 |

Doubling n multiplies `np.matmul` work by about 8 once the arithmetic dominates. 800/400 = 9.1 and 1600/800 = 7.9, both closer to 8 than to 4.
