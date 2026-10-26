# Influence matrix

`InfluenceMatrix` assembles the dose-influence matrix \(A\) for the chosen beams and keeps the
voxel and beamlet bookkeeping that everything else needs. Notebooks:
[down-sampling](../tutorials/notebooks/inf_matrix_down_sampling.ipynb),
[sparsification](../tutorials/notebooks/inf_matrix_sparsification.ipynb).

## Choosing beams

```python
beams = pp.Beams(data)                          # expert-selected beams (PlannerBeams.json)
beams = pp.Beams(data, beam_ids=[0, 10, 20, 30, 40])
beams = pp.Beams(data, beam_ids=list(range(0, 72, 3)))   # every third candidate beam
beams.get_all_beam_ids(); beams.get_gantry_angle(beam_id=0); beams.get_jaw_positions(beam_id=0)
```

Candidate beam ids run from 0 to 71 at 5° gantry spacing. You need to have downloaded the beams you
ask for.

## Building the matrix

```python
inf_matrix = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams)
A = inf_matrix.A                 # scipy sparse (or dense) matrix: optimization voxels × beamlets
```

Important constructor options:

| Argument | Default | Meaning |
|---|---|---|
| `is_full` | `False` | use the dense per-beam matrices instead of the sparse (thresholded) ones; requires `pp.Beams(..., load_inf_matrix_full=True)` |
| `target_structure`, `opt_beamlets_PTV_margin_mm` | `'PTV'`, 3 | which beamlets are kept: those projecting onto the target plus this margin |
| `beamlet_width_mm`, `beamlet_height_mm`, `opt_vox_xyz_res_mm` | dataset native | build directly at a coarser resolution |
| `is_bev` | `False` | beamlet layout in beam's-eye-view coordinates (Eclipse-exported patients) |

The constructor is the step that takes a few seconds and the memory; build it once per beam set and
resolution.

## Down-sampling

For algorithm development, mixed-integer references or quick experiments, shrink the problem:

```python
# coarser beamlets (e.g. 2.5 mm -> 10 mm) and/or coarser voxels (e.g. 3 mm -> 15 mm in-plane)
inf_matrix_ds = inf_matrix.create_down_sample(beamlet_width_mm=10, beamlet_height_mm=10,
                                              opt_vox_xyz_res_mm=[15, 15, 3])
opt = pp.Optimization(plan, opt_params=opt_params, inf_matrix=inf_matrix_ds)
```

`create_down_sample` returns a new `InfluenceMatrix` (or modifies in place with `overwrite=True`);
`remove_corner_beamlets=True` drops partially covered corner beamlets. A solution obtained on a
down-sampled matrix can be mapped back to the original with `inf_matrix.sol_change_inf_matrix(sol, inf_matrix_ds)`
and evaluated at full resolution. The down-sampling notebook quantifies the loss in plan quality.

## Sparse versus full

Each beam file stores the dense matrix and a sparse version in which entries below a threshold
(`influenceMatrixSparse_tol` in the beam metadata; stored on the object as `inf_matrix.sparse_tol`)
have been dropped. The sparse matrix has roughly 1 % of the entries and is what PortPy optimizes
with by default. The dropped low-dose tail adds up over thousands of beamlets, so the **final dose
should be computed with the full matrix**:

```python
beams_full = pp.Beams(data, load_inf_matrix_full=True)
inf_matrix_full = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams_full, is_full=True)
dose_full_1d = inf_matrix_full.A @ (sol["optimal_intensity"] * plan.get_num_of_fractions())
```

The TPS-import notebooks go one step further and run a **dose-correction** re-optimization
(`Optimization.create_cvxpy_problem_correction`) so that the plan is optimal with respect to the
full-matrix dose. For custom sparsification (threshold or randomized minor rectification, RMR) see
`portpy.photon.utils.get_sparse_only` and the [CompressRTP](../ecosystem/index.md) extension.

## Doses, fluences and shapes

```python
dose_3d = inf_matrix.dose_1d_to_3d(sol=sol)                 # on the CT grid for plotting/export
dose_1d = inf_matrix.dose_3d_to_1d(dose_3d)
fluence_2d = inf_matrix.fluence_1d_to_2d(sol=sol)           # per-beam fluence maps
inf_matrix.get_opt_voxels_idx("PTV")                        # row indices of a structure
inf_matrix.get_opt_voxels_volume_cc("PTV")
inf_matrix.get_voxel_coordinates(); inf_matrix.get_beamlet_info(); inf_matrix.get_voxel_info()
```

## Saving

An assembled matrix can be pickled with `pp.save_inf_matrix` / `pp.load_inf_matrix`, and a whole
`Plan` (which contains it) with `pp.save_plan` / `pp.load_plan`.
