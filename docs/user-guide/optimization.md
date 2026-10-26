# Optimization

`Optimization` builds the fluence-map problem described in
[Problem formulation](../concepts/formulation.md) as a CVXPY problem and solves it.

## The default problem

```python
opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=clinical_criteria)
opt.create_cvxpy_problem()
sol = opt.solve(solver="MOSEK", verbose=False)
```

`create_cvxpy_problem` reads the objective terms from `opt_params["objective_functions"]` and the
constraints from the clinical criteria merged with `opt_params["constraints"]`
([Configuration files](configuration.md)). The decision variable is the non-negative beamlet
intensity vector `opt.vars['x']`. Everything inside is per fraction.

`sol` is a dictionary:

| Key | Content |
|---|---|
| `optimal_intensity` | beamlet intensities (per fraction) |
| `dose_1d` | dose per optimization voxel for the full course (intensities × fractions through \(A\)) |
| `inf_matrix` | the matrix the problem was built on |
| `obj_value` | objective value |

`solve` forwards extra keyword arguments to CVXPY (`solver`, `verbose`, solver options such as
`mosek_params`). Any CVXPY solver can be used; see [Solvers](../getting-started/solvers.md).

## Adding your own terms

The problem is an ordinary CVXPY problem. `opt.obj` is the list of objective terms and
`opt.constraints` the list of constraints; append to them before calling `solve`:

```python
import cvxpy as cp
x = opt.vars["x"]
A = plan.inf_matrix.A
heart = plan.inf_matrix.get_opt_voxels_idx("HEART")

opt.create_cvxpy_problem()
opt.obj.append(5 * cp.sum_squares(A[heart, :] @ x) / len(heart))           # an extra quadratic penalty
opt.constraints.append(cp.sum(A[heart, :] @ x) / len(heart) <= 20 / plan.get_num_of_fractions())  # mean ≤ 20 Gy
sol = opt.solve(solver="MOSEK")
```

Or start from scratch with the building blocks:

```python
opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=clinical_criteria)
opt.add_underdose_quad(struct="PTV", dose_gy=60, weight=1e5)
opt.add_overdose_quad(struct="PTV", dose_gy=60, weight=1e4)
opt.add_quad(struct="CORD", weight=10)
opt.add_smoothness_quad(weight=100)
opt.add_max(struct="CORD", dose_gy=45)
opt.add_mean(struct="ESOPHAGUS", dose_gy=30)
sol = opt.solve(solver="MOSEK")
```

`get_smoothness_matrix` returns the finite-difference operators used by the smoothness term, and
`create_cvxpy_problem_correction(delta=...)` builds the same problem with an additive dose-correction
term, used to compensate the difference between sparse/full matrices or between PortPy and a TPS dose.

## Dose-volume constraints

Dose-volume criteria are non-convex. PortPy offers two ways to enforce them:

- **CVaR approximation (convex).** Build the criteria table with
  `clinical_criteria.get_dvh_table(my_plan=plan, opt_params=opt_params)`, set `dvh_method = 'cvar'`
  on the rows you want enforced, and `create_cvxpy_problem` adds conditional-value-at-risk upper or
  lower bounds. Conservative but fast.
- **Exact (mixed-integer).** `opt.add_dvh(dvh_constraint)` introduces a binary variable per voxel
  and enforces the constraint exactly. Solve with Gurobi or MOSEK on a down-sampled problem; see the
  [DVH constraints notebook](../tutorials/notebooks/dvh_constraint_global_optimal.ipynb).

## Beam-orientation optimization

`opt.add_boo(num_beams=k)` adds one binary variable per candidate beam and forces all but *k* of
them off, turning the problem into a mixed-integer QP that selects the beams. Build the plan with
many candidate beams (e.g. every third of the 72) on a down-sampled matrix; see the
[beam-orientation notebook](../tutorials/notebooks/beam_orientation_global_optimal.ipynb).

## Working at reduced resolution

Pass a down-sampled matrix explicitly and map the solution back afterwards:

```python
inf_matrix_ds = plan.inf_matrix.create_down_sample(beamlet_width_mm=10, beamlet_height_mm=10,
                                                   opt_vox_xyz_res_mm=[15, 15, 3])
opt = pp.Optimization(plan, opt_params=opt_params, inf_matrix=inf_matrix_ds)
opt.create_cvxpy_problem()
sol_ds = opt.solve(solver="MOSEK")
sol_full = plan.inf_matrix.sol_change_inf_matrix(sol_ds, inf_matrix=plan.inf_matrix)
```

## Dose mimicking

To reproduce a reference dose \(d_{\text{ref}}\) (for example a Task 2 prediction or a TPS dose),
replace the structure-wise terms by a single quadratic fit, keeping the clinical constraints:

```python
opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=clinical_criteria)
opt.create_cvxpy_problem()
opt.obj = [cp.sum_squares(plan.inf_matrix.A @ opt.vars["x"] - d_ref_per_fraction)]
sol = opt.solve(solver="MOSEK")
```

The [dose-mimicking notebook](../tutorials/notebooks/dose_mimicking.ipynb) shows the complete
workflow including Eclipse export, and the VMAT optimizer has a built-in prediction mode
([VMAT and IMRT with apertures](vmat-imrt-scp.md)).
