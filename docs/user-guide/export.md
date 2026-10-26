# Export to a TPS

PortPy plans leave the research environment in two ways: as **DICOM RT-Plan** files that any
treatment planning system can import, and, for Eclipse, as **optimal-fluence files**. Both need
`pip install "portpy[pydicom]"`. Notebooks: [IMRT plan into a TPS](../tutorials/notebooks/imrt_tps_import.ipynb),
[VMAT plan into a TPS](../tutorials/notebooks/vmat_tps_import.ipynb).

## IMRT: leaf sequencing → DICOM RT-Plan

A fluence map is not deliverable until it is decomposed into MLC apertures.

```python
leaf_sequencing = pp.leaf_sequencing_siochi(plan, sol, num_of_levels=40)   # apertures + MU per beam
in_rt_plan_file = os.path.join(patient_dir, "DicomFiles", "rt_plan_echo_imrt.dcm")   # template from the dataset
pp.write_rt_plan_imrt(plan, leaf_sequencing, out_rt_plan_file="rt_plan_portpy_imrt.dcm",
                      in_rt_plan_file=in_rt_plan_file)
```

- `num_of_levels` controls the discretisation of the fluence map; more levels mean closer
  agreement and more segments.
- The template RT-Plan supplies the machine, patient and beam identifiers; PortPy replaces the
  control points with its own leaf positions and monitor units. The dataset's `DicomFiles/` folder
  contains an ECHO plan per patient for this purpose. For your own patients use a plan exported from
  your TPS for the same beams.
- `leaf_sequencing['optimal_intensity']` is the sequenced fluence; compare it with the optimizer's
  fluence to see the sequencing loss.

## VMAT: DICOM RT-Plan

The VMAT optimizer works with apertures directly, so no sequencing is needed:

```python
pp.write_rt_plan_vmat(my_plan=plan, in_rt_plan_file=in_rt_plan_file, out_rt_plan_file="rt_plan_portpy_vmat.dcm")
```

The template must be an RT-Plan with arcs for the same patient geometry (the dataset ships one).

## Eclipse: optimal fluence

Eclipse can import an optimal-fluence file per field and run its own leaf-motion calculator:

```python
pp.get_eclipse_fluence(my_plan=plan, sol=sol, path=out_dir, normalize_fluence=True)
```

This writes one `.optimal_fluence` file per beam. In Eclipse: create a plan with the same fields,
*Import Optimal Fluence*, then calculate leaf motion and dose.

## Reading the TPS dose back

After import and dose calculation, export the RT-Dose from the TPS and compare:

```python
ecl_dose_3d = pp.convert_dose_rt_dicom_to_portpy(my_plan=plan, dose_file_name="rt_dose_portpy_imrt.dcm")
ecl_dose_1d = plan.inf_matrix.dose_3d_to_1d(ecl_dose_3d)
ax = pp.Visualization.plot_dvh(plan, sol=sol, struct_names=names, style="solid")
ax = pp.Visualization.plot_dvh(plan, dose_1d=ecl_dose_1d, struct_names=names, style="dotted", ax=ax)
```

The agreement is close because the beamlet doses come from the same commissioned beam model.
Remaining differences come from the sparse matrix and from sequencing; the notebooks show a
**dose-correction** loop (`create_cvxpy_problem_correction`) that re-optimises with the measured
difference as an offset, after which the recalculated DVHs overlap the optimizer's.

## Checklist

- [ ] Final dose computed with the full matrix (`is_full=True`), not the sparse one.
- [ ] Template RT-Plan matches the patient and beam arrangement.
- [ ] Structure names and prescription consistent with the protocol used.
- [ ] Plan imported, recalculated and reviewed in the TPS before any further use. PortPy is a
      research tool; nothing it produces is approved for treatment.
