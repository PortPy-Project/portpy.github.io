# Your first plan

This page builds an IMRT plan for one lung patient and evaluates it. It is the condensed version
of the [basic tutorial notebook](../tutorials/notebooks/1_basic_tutorial.ipynb). Everything runs on a
laptop with free software; the only wait is the ~2 GB download the first time.

## 1. Load a patient

```python
import portpy.photon as pp

data = pp.DataExplorer(hf_repo_id="PortPy-Project/PortPy_Dataset", local_download_dir="./portpy_data")
data.patient_id = "Lung_Patient_3"
data.filter_and_download_hf_dataset()          # no-op if already downloaded

ct = pp.CT(data)
structs = pp.Structures(data)
beams = pp.Beams(data)                         # expert-selected beams by default
```

`data.display_patient_metadata()` prints two tables: the beams available for the patient (gantry,
collimator and couch angles, energy, whether the planner chose them) and the structures with their
volumes. To use a different set of beams pass their ids, e.g. `pp.Beams(data, beam_ids=[0, 10, 20, 30, 40])`.

## 2. Choose a clinical protocol

A **protocol** is a pair of JSON files shipped with PortPy: the *clinical criteria* (what makes a
plan acceptable) and the *optimization parameters* (objective weights and helper structures). For
this patient we use the conventional lung protocol, 2 Gy × 30 fractions.

```python
protocol = "Lung_2Gy_30Fx"
criteria = pp.ClinicalCriteria(data, protocol_name=protocol)
opt_params = data.load_config_opt_params(protocol_name=protocol)
```

The optimization parameters define extra structures such as rings around the target
(`RIND_0 … RIND_4`) and `LUNGS_NOT_GTV`. Create them before building the influence matrix:

```python
structs.create_opt_structures(opt_params=opt_params, clinical_criteria=criteria)
```

See [Configuration files](../user-guide/configuration.md) for what these files contain and how to
edit them.

## 3. Build the dose-influence matrix and the plan

```python
inf_matrix = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams)
plan = pp.Plan(ct=ct, structs=structs, beams=beams, inf_matrix=inf_matrix, clinical_criteria=criteria)
```

`InfluenceMatrix` assembles the sparse matrix \(A\) (rows = optimization voxels, columns = beamlets)
from the per-beam HDF5 files. For `Lung_Patient_3` with the seven expert beams it has about 430,000
rows and 2,500 columns.

## 4. Optimize

```python
opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=criteria)
opt.create_cvxpy_problem()
sol = opt.solve(solver="SCS", verbose=False)
```

`create_cvxpy_problem` turns the protocol into a convex program: quadratic over- and under-dose
penalties on the target, quadratic penalties on organs at risk and rings, a fluence-smoothness term,
and the max- and mean-dose limits of the clinical criteria as hard constraints
([details](../concepts/formulation.md)). `solve` hands the problem to CVXPY.

!!! note "Solver choice and runtime"
    `SCS` is free and installed with PortPy; on this problem it takes a few minutes. MOSEK and
    Gurobi (free academic licenses) solve it far faster and are what the notebooks use by default.
    See [Solvers](solvers.md).

`sol` is a dictionary with the optimal beamlet intensities (`sol['optimal_intensity']`), the
objective value and the dose vector.

## 5. Look at the result

```python
# Dose-volume histograms
pp.Visualization.plot_dvh(plan, sol=sol, struct_names=["PTV", "CORD", "ESOPHAGUS", "HEART", "LUNGS_NOT_GTV"])

# Dose overlaid on an axial CT slice with structure contours
pp.Visualization.plot_2d_slice(my_plan=plan, sol=sol, slice_num=60, struct_names=["PTV", "CORD", "ESOPHAGUS"])

# Fluence map of the first beam
pp.Visualization.plot_fluence_3d(sol=sol, beam_id=plan.beams.get_all_beam_ids()[0])

# Clinical scorecard: green = limit and goal met, yellow = limit met, red = violated
pp.Evaluation.display_clinical_criteria(plan, sol=sol, clinical_criteria=criteria)
```

<figure markdown>
![DVH example](../images/dvh-example.png){ width="70%" }
<figcaption>A DVH plotted by PortPy. Each curve shows, for every dose on the x-axis, the fraction of the structure receiving at least that dose.</figcaption>
</figure>

Individual metrics are available too, for example `pp.Evaluation.get_dose(sol, struct="PTV", volume_per=95)`
or `pp.Evaluation.get_volume(sol, struct="LUNGS_NOT_GTV", dose_value_gy=20)`. See
[Evaluation and visualization](../user-guide/evaluation.md).

## 6. Save, reload, export

```python
pp.save_plan(plan, plan_name="my_plan.pkl", path="./results/Lung_Patient_3")
pp.save_optimal_sol(sol, sol_name="sol.pkl", path="./results/Lung_Patient_3")
# later
plan = pp.load_plan(plan_name="my_plan.pkl", path="./results/Lung_Patient_3")
sol = pp.load_optimal_sol(sol_name="sol.pkl", path="./results/Lung_Patient_3")
```

From here you can turn the fluence map into a deliverable plan and write a DICOM-RT file
([Export to a TPS](../user-guide/export.md)), view the plan in 3D Slicer
([3D Slicer](../user-guide/slicer.md)), or try VMAT ([VMAT and IMRT with apertures](../user-guide/vmat-imrt-scp.md)).

## The whole script

```python
import portpy.photon as pp

data = pp.DataExplorer(hf_repo_id="PortPy-Project/PortPy_Dataset", local_download_dir="./portpy_data")
data.patient_id = "Lung_Patient_3"
data.filter_and_download_hf_dataset()
ct, structs, beams = pp.CT(data), pp.Structures(data), pp.Beams(data)

protocol = "Lung_2Gy_30Fx"
criteria = pp.ClinicalCriteria(data, protocol_name=protocol)
opt_params = data.load_config_opt_params(protocol_name=protocol)
structs.create_opt_structures(opt_params=opt_params, clinical_criteria=criteria)
inf_matrix = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams)
plan = pp.Plan(ct=ct, structs=structs, beams=beams, inf_matrix=inf_matrix, clinical_criteria=criteria)

opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=criteria)
opt.create_cvxpy_problem()
sol = opt.solve(solver="SCS", verbose=False)

pp.Visualization.plot_dvh(plan, sol=sol, struct_names=["PTV", "CORD", "ESOPHAGUS", "LUNGS_NOT_GTV"])
pp.Visualization.plot_2d_slice(my_plan=plan, sol=sol, slice_num=60, struct_names=["PTV", "CORD"])
pp.Evaluation.display_clinical_criteria(plan, sol=sol, clinical_criteria=criteria)
```
