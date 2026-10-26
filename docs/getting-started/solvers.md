# Solvers

PortPy formulates every optimization problem with [CVXPY](https://www.cvxpy.org/), so the solver is
a single argument:

```python
sol = opt.solve(solver="MOSEK", verbose=False)     # or "GUROBI", "SCS", "CLARABEL", ...
```

Any [solver supported by CVXPY](https://www.cvxpy.org/tutorial/solvers/index.html) can be used,
provided it handles the problem class (continuous convex for fluence-map and SCP problems;
mixed-integer for the global-optimality notebooks). Extra keyword arguments to `solve` are passed
through to CVXPY and the solver.

## What to use

| Solver | License | Installed with PortPy | Convex problems | Mixed-integer | Notes |
|---|---|---|---|---|---|
| **MOSEK** | Commercial; free academic license | `pip install "portpy[mosek]"` | Fast | Yes | Default in all example notebooks |
| **Gurobi** | Commercial; free academic license | `pip install gurobipy` + license | Fast | Yes, strongest | Used by the IMRT-MIP and DVH-MIP notebooks |
| **SCS** | Open source | Yes | Works; slow on large problems | No | Used by the test-suite |
| **Clarabel** | Open source | Yes | Works; slower than SCS here | No | Interior-point |
| **OSQP** | Open source | Yes (with CVXPY) | Works; slow here | No | QP only |
| **SCIP / HiGHS** | Open source | `pip install pyscipopt` / with CVXPY | Possible | Yes, but slow at this scale | Not used in the notebooks |

### Measured on the first-plan problem

`Lung_Patient_3`, seven expert beams, Lung 2 Gy × 30 protocol: \(A\) has 432,753 rows, 2,558 columns
and 6.3 million non-zeros. Times are from a single laptop run, so treat them as orders of magnitude.

| Solver | Solve time | Objective |
|---|---|---|
| SCS | 3.6 min | 53.22 |
| OSQP | 17 min | 53.22 |
| Clarabel | 20 min | 53.22 |

MOSEK and Gurobi typically solve problems of this size in well under a minute; we recommend them for
anything beyond a first look, and they are required in practice for the mixed-integer notebooks,
which can run for hours to days by design.

## Academic licenses

- **MOSEK:** [academic license](https://www.mosek.com/products/academic-licenses/); place the
  `mosek.lic` file where the MOSEK documentation says (typically `%USERPROFILE%\mosek\` on Windows
  or `~/mosek/` elsewhere).
- **Gurobi:** [academic program](https://www.gurobi.com/academia/academic-program-and-licenses/);
  `pip install gurobipy`, then activate the license with `grbgetkey`.

## Making problems smaller

If you want fast turnaround with free solvers, shrink the problem rather than the tolerance:

- Down-sample voxels and beamlets with `InfluenceMatrix.create_down_sample` (see
  [Influence matrix](../user-guide/influence-matrix.md)); the global-optimality notebooks do this.
- Use fewer beams: `pp.Beams(data, beam_ids=[...])`.
- Use the sparse influence matrix (the default) rather than the full one.

## Changing the solver in the notebooks

Every notebook has a line like `sol = opt.solve(solver='MOSEK', verbose=False)`. Replace `'MOSEK'`
with the solver you have. For the VMAT and IMRT SCP optimizers the solver is passed the same way to
`run_sequential_cvx_algo(solver=...)` and `run_col_gen_algo(solver=...)`.
