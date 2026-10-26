# Evaluation and visualization

Background on the metrics is in [Evaluating a plan](../concepts/evaluation.md). This page is
about the calls.

## Dose-volume histograms

```python
ax = pp.Visualization.plot_dvh(plan, sol=sol, struct_names=["PTV", "CORD", "ESOPHAGUS", "HEART", "LUNGS_NOT_GTV"],
                               title=data.patient_id)
```

Options: `dose_1d=` instead of `sol=` to plot any dose vector; `dose_scale="Relative(%)"` and
`volume_scale="Absolute(cc)"`; `style="dotted"` and `ax=ax` to overlay several plans; `norm_flag=True`
to normalise to the prescription at a given coverage; `show_rx=True` to mark the prescription.
`plot_robust_dvh` draws a DVH band from several dose vectors (e.g. perturbed scenarios).

## Dose on the CT

```python
pp.Visualization.plot_2d_slice(my_plan=plan, sol=sol, slice_num=60, struct_names=["PTV", "CORD"],
                               show_dose=True, show_isodose=False)
```

Pass `ct=` and `structs=` instead of `my_plan=` to show anatomy only. `dose_1d=` works as above.

## Fluence maps

```python
pp.Visualization.plot_fluence_2d(sol=sol, beam_id=plan.beams.get_all_beam_ids()[0])
pp.Visualization.plot_fluence_3d(sol=sol, beam_id=plan.beams.get_all_beam_ids()[0])
```

## Clinical criteria table

```python
pp.Evaluation.display_clinical_criteria(plan, sol=sol, clinical_criteria=clinical_criteria)

# several plans side by side, as a DataFrame
df = pp.Evaluation.display_clinical_criteria(plan, sol=[sol_a, sol_b], sol_names=["SCP", "MIP"],
                                             clinical_criteria=clinical_criteria, return_df=True)
```

Green: limit and goal met; yellow: limit met, goal missed; red: limit violated.
`in_browser=True` renders an HTML page; `dose_1d=` accepts raw dose vectors.

## Individual metrics

```python
pp.Evaluation.get_dose(sol, struct="PTV", volume_per=95)            # D95 in Gy
pp.Evaluation.get_volume(sol, struct="LUNGS_NOT_GTV", dose_value_gy=20)   # V20 in %
pp.Evaluation.get_max_dose(sol, struct="CORD")
pp.Evaluation.get_mean_dose(sol, struct="ESOPHAGUS")
pp.Evaluation.get_dvh(sol, struct="PTV")                              # (dose, volume) arrays
pp.Evaluation.get_conformity_index(plan, sol=sol)
pp.Evaluation.get_homogeneity_index(plan, sol=sol)
pp.Evaluation.get_BED(plan, sol=sol, alpha=0.3, beta=0.03)          # biologically effective dose per voxel
```

All accept `dose_1d=` as an alternative to `sol=`.

## Overall plan score

```python
scorecard = pp.load_scorecard_json("SC_Lung(60Gy)_2022MAAS_ExampleV2.json")
score, table = pp.Evaluation.get_plan_score(plan, dose_1d=sol["dose_1d"], scorecard_json=scorecard,
                                            alias_map={"SPINAL_CORD": "CORD", "TOTAL LUNG - GTV": "LUNGS_NOT_GTV"},
                                            return_score_df=True)
```

`table` lists every criterion with its achieved value and points; criteria for structures the
patient lacks are skipped. Scores are comparable only for the same patient and scorecard.

## Saving results

```python
pp.save_plan(plan, plan_name="plan.pkl", path=out_dir)
pp.save_optimal_sol(sol, sol_name="sol.pkl", path=out_dir)
pp.save_nrrd(plan, sol=sol, data_dir=out_dir)        # CT, dose and structures as NRRD (for 3D Slicer and other tools)
```
