# VMAT and IMRT with apertures

`portpy.photon.vmat_scp` optimises MLC apertures directly, so the result is deliverable by
construction. The same machinery serves VMAT (one aperture per control point) and, through
`portpy.photon.imrt_scp`, step-and-shoot IMRT (several apertures per fixed beam). Background:
[IMRT, VMAT and deliverability](../concepts/imrt-vmat.md). Notebooks:
[VMAT with SCP](../tutorials/notebooks/vmat_scp_tutorial.ipynb),
[Step-and-shoot IMRT with SCP](../tutorials/notebooks/imrt_scp_tutorial.ipynb).

## VMAT

### 1. Beams, arcs and parameters

```python
import numpy as np, portpy.photon as pp

data = pp.DataExplorer(data_dir="./portpy_data/data"); data.patient_id = "Lung_Patient_3"
ct, structs = pp.CT(data), pp.Structures(data)

beam_ids = np.arange(0, 37)                           # control points every 5°, here a 180° arc split in two
beams = pp.Beams(data, beam_ids=beam_ids)             # all 72 beams must be downloaded for a full arc

clinical_criteria = pp.ClinicalCriteria(data, protocol_name="Lung_2Gy_30Fx")
vmat_opt_params = data.load_config_opt_params(protocol_name="Lung_2Gy_30Fx_vmat")
structs.create_opt_structures(opt_params=vmat_opt_params, clinical_criteria=clinical_criteria)

inf_matrix = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams)
scale = vmat_opt_params["opt_parameters"].get("inf_matrix_scale_factor", 1)
inf_matrix.A = inf_matrix.A * np.float32(scale)       # MU-per-degree scaling so the plan imports correctly

arcs_dict = {"arcs": [{"arc_id": "01", "beam_ids": beam_ids[:len(beam_ids)//2]},
                      {"arc_id": "02", "beam_ids": beam_ids[len(beam_ids)//2:]}]}
arcs = pp.Arcs(arcs_dict=arcs_dict, inf_matrix=inf_matrix)
plan = pp.Plan(ct=ct, structs=structs, beams=beams, inf_matrix=inf_matrix,
               clinical_criteria=clinical_criteria, arcs=arcs)
```

The `_vmat` parameter file contains the aperture objectives (`aperture_regularity_quadratic`,
`aperture_similarity_quadratic`) and the `opt_parameters` block with leaf-gap, step-size,
monitor-unit and termination settings ([Configuration files](configuration.md#vmat-and-aperture-parameters)).

### 2. Column generation (warm start)

```python
if vmat_opt_params["opt_parameters"]["initial_leaf_pos"].lower() == "cg":
    col_gen = pp.VmatOptimizationColGen(my_plan=plan, opt_params=vmat_opt_params)
    sol_cg = col_gen.run_col_gen_algo(solver="MOSEK", verbose=True, accept_unknown=True)
```

Column generation adds one deliverable aperture per control point greedily and stores the resulting
leaf positions in `plan.arcs` as the starting point for SCP. Set `initial_leaf_pos` to something
other than `"CG"` to start from open or random apertures instead.

### 3. Sequential convex programming

```python
vmat_opt = pp.VmatScpOptimization(my_plan=plan, opt_params=vmat_opt_params)
convergence = vmat_opt.run_sequential_cvx_algo(solver="MOSEK", verbose=False)
sol = convergence[vmat_opt.best_iteration]           # best iterate
sol["inf_matrix"] = inf_matrix
```

`convergence` is the list of per-iteration solutions (objective, dose, leaf positions, MU), useful
for plotting progress. Then evaluate and export as usual:

```python
pp.Visualization.plot_dvh(plan, sol=sol, struct_names=["PTV", "CORD", "ESOPHAGUS", "LUNGS_NOT_GTV"])
pp.Evaluation.display_clinical_criteria(plan, sol=sol, clinical_criteria=clinical_criteria)
pp.write_rt_plan_vmat(my_plan=plan, in_rt_plan_file=template_rt_plan, out_rt_plan_file="rt_plan_portpy_vmat.dcm")
```

### Prediction-driven VMAT (dose mimicking)

Given a predicted or reference dose vector on the optimization voxels:

```python
convergence = vmat_opt.run_sequential_cvx_algo_prediction(pred_dose_1d, solver="MOSEK")
```

`run_sequential_cvx_algo_prediction_correction` adds a dose-correction loop. The column-generation
class has matching prediction modes.

## Step-and-shoot IMRT

Build a fluence-map plan as usual, then convert it to a multi-aperture plan:

```python
opt_params = data.load_config_opt_params(protocol_name="Lung_2Gy_30Fx_vmat")   # the aperture parameters are reused
plan = pp.Plan(ct=ct, structs=structs, beams=pp.Beams(data), inf_matrix=inf_matrix, clinical_criteria=clinical_criteria)
imrt_plan = pp.create_imrt_plan(plan, num_apertures=10)       # 10 apertures per beam

col_gen = pp.ImrtOptimizationColGen(my_plan=imrt_plan, opt_params=opt_params)
sol_cg = col_gen.run_col_gen_algo(solver="MOSEK", verbose=False, accept_unknown=True)

imrt_opt = pp.ImrtScpOptimization(my_plan=imrt_plan, opt_params=opt_params)
convergence = imrt_opt.run_sequential_cvx_algo(solver="MOSEK", verbose=False)
sol = convergence[imrt_opt.best_iteration]
```

`create_imrt_plan` replicates each beam's influence-matrix columns once per aperture so that the
VMAT optimizers can treat the apertures of a beam like control points; a beamlet's fluence is the
sum over the apertures that leave it open. The [IMRT global-optimum notebook](../tutorials/notebooks/imrt_global_optimal.ipynb)
compares this pipeline with leaf sequencing and with a MIP.

## Tips

- All beams of an arc must be downloaded (`--beam-mode all`, or `ids` with the arc's ids).
- Use `verbose=True` on the first run to watch the iterations; `max_iteration`, `termination_gap`
  and the step sizes in `opt_parameters` control runtime.
- The clinical VMAT algorithm (column generation + SCP) typically finishes in a few minutes with
  MOSEK at full resolution; MIP references need down-sampling and hours to days.
- `pp.get_apt_reg_metric` style aperture-complexity measures live in `portpy.photon.utils`.
