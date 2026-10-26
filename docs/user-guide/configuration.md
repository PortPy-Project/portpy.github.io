# Configuration files

PortPy keeps everything clinical and tunable in plain JSON under
[`portpy/config_files/`](https://github.com/PortPy-Project/PortPy/tree/master/portpy/config_files):

```
config_files/
├── clinical_criteria/Default/    Lung_2Gy_30Fx.json, Prostate_26Fx.json, Prostate_5Gy_5Fx.json, Paraspinal_1Fx.json
├── optimization_params/          optimization_params_<protocol>.json and ..._vmat.json
├── scorecard/                    SC_Lung(60Gy)_2022MAAS_ExampleV2.json, SC_ProstateSBRT-ARTIA-V1.2(KBPModel).json
├── data_splits/                  data_splits_default.json
└── tcia_patients/                tcia_patients_metadata.json
```

A **protocol name** such as `Lung_2Gy_30Fx` selects a clinical-criteria file and an
optimization-parameters file. Copy a file, edit it, and pass its path to the loaders to use your own.

## Clinical criteria

`ClinicalCriteria(data, protocol_name=...)` loads a file like this (abridged from
`Lung_2Gy_30Fx.json`):

```json
{
  "disease_site": "Lung",
  "protocol_name": "Lung_Default_2Gy_30Fr",
  "pres_per_fraction_gy": 2,
  "num_of_fractions": 30,
  "criteria": [
    {"type": "max_dose",
     "parameters": {"structure_name": "PTV", "weight": 50},
     "constraints": {"limit_dose_gy": 69, "goal_dose_gy": 66}},
    {"type": "mean_dose",
     "parameters": {"structure_name": "ESOPHAGUS", "weight": 50},
     "constraints": {"limit_dose_gy": 34, "goal_dose_gy": 21}},
    {"type": "dose_volume_V",
     "parameters": {"structure_name": "ESOPHAGUS", "dose_gy": 60},
     "constraints": {"limit_volume_perc": 17}},
    {"type": "dose_volume_D",
     "parameters": {"structure_name": "PTV", "volume_perc": 95},
     "constraints": {"limit_dose_gy": 60}}
  ]
}
```

| `type` | `parameters` | `constraints` | Meaning |
|---|---|---|---|
| `max_dose` | `structure_name` | `limit_dose_gy`, `goal_dose_gy` | maximum voxel dose |
| `mean_dose` | `structure_name` | `limit_dose_gy`, `goal_dose_gy` | volume-weighted mean dose |
| `dose_volume_V` | `structure_name`, `dose_gy` | `limit_volume_perc` or `limit_volume_cc`, `goal_*` | volume receiving ≥ `dose_gy` |
| `dose_volume_D` | `structure_name`, `volume_perc` or `volume_cc` | `limit_dose_gy`, `goal_dose_gy` | dose to the hottest `volume_perc` of the structure |

*Limits* are hard requirements; *goals* are preferred values. In the optimizer, `max_dose` and
`mean_dose` limits become hard constraints (max-dose limits are skipped for `GTV`/`CTV`), while
dose-volume criteria are evaluated afterwards unless you enforce them explicitly
([Optimization](optimization.md)). All criteria are used by `Evaluation.display_clinical_criteria`.

Shipped protocols:

| Protocol name | Site | Prescription | Criteria |
|---|---|---|---|
| `Lung_2Gy_30Fx` | Lung | 2 Gy × 30 | 16 |
| `Prostate_26Fx` | Prostate | 2.7 Gy × 26 | 22 |
| `Prostate_5Gy_5Fx` | Prostate | 5 Gy × 5 | 20 |
| `Paraspinal_1Fx` | Paraspinal | 24 Gy × 1 | 79 (no public patients yet) |

Edit criteria in Python with `add_criterion`, `modify_criterion`, `check_criterion_exists` and
`get_criteria` on the `ClinicalCriteria` object.

## Optimization parameters

`data.load_config_opt_params(protocol_name=...)` loads `optimization_params_<protocol>.json`.
It has three parts: the prescription, the objective terms and extra constraints.

```json
{
  "prescription_gy": 60,
  "objective_functions": [
    {"type": "quadratic-overdose",  "structure_name": "PTV", "weight": 10000,  "dose_gy": "prescription_gy"},
    {"type": "quadratic-underdose", "structure_name": "PTV", "weight": 100000, "dose_gy": "prescription_gy"},
    {"type": "quadratic", "structure_name": "CORD",      "weight": 10},
    {"type": "quadratic", "structure_name": "ESOPHAGUS", "weight": 20},
    {"type": "quadratic", "structure_name": "LUNGS_NOT_GTV", "structure_def": "(LUNG_L | LUNG_R) - GTV", "weight": 10},
    {"type": "quadratic", "structure_name": "RIND_0", "structure_def": "(PTV+5) - PTV",         "weight": 5},
    {"type": "quadratic", "structure_name": "RIND_1", "structure_def": "(PTV+10) - (PTV + 5)",  "weight": 5},
    {"type": "quadratic", "structure_name": "RIND_4", "structure_def": "(PTV + inf) - (PTV + 50)", "weight": 3},
    {"type": "smoothness-quadratic", "weight": 100}
  ],
  "constraints": [
    {"type": "max_dose",
     "parameters": {"structure_name": "RIND_0", "structure_def": "(PTV+5) - PTV"},
     "constraints": {"limit_dose_gy": "1.1*prescription_gy"}}
  ]
}
```

- **Objective types:** `quadratic-overdose`, `quadratic-underdose`, `quadratic`,
  `smoothness-quadratic` (fluence-map optimizer); the aperture optimizers additionally understand
  `aperture_regularity_quadratic`, `aperture_similarity_quadratic`, linear variants and
  monitor-unit terms.
- **`dose_gy`** may be a number, `"prescription_gy"`, or an expression such as `"1.1*prescription_gy"`.
- **`structure_def`** creates a helper structure on the fly from an expression over existing
  structures: `+ n` expands by *n* mm, `- n` shrinks, `|` union, `&` intersection, `-` subtraction,
  `inf` means "the whole body". Call `structs.create_opt_structures(opt_params, clinical_criteria)`
  to materialise them before building the influence matrix.
- **Weights** are normalised by the number of voxels of the structure, so they are comparable
  across structures of different sizes.
- **`constraints`** here are merged with the protocol's criteria; an entry with the same type and
  structure replaces the protocol's.

Changing a weight in code is a one-liner:

```python
for obj in opt_params["objective_functions"]:
    if obj["type"] == "quadratic" and obj["structure_name"] == "CORD":
        obj["weight"] = 50
```

### VMAT and aperture parameters

The `_vmat` files add an `opt_parameters` block that drives the column-generation and SCP
optimizers (`optimization_params_Lung_2Gy_30Fx_vmat.json`, abridged):

```json
"opt_parameters": {
  "initial_leaf_pos": "CG",               "CG" = warm start from column generation
  "minimum_dynamic_leaf_gap_mm": 0.5,
  "min_dynamic_leaf_gap_beamlet": 1.01,
  "initial_step_size": 0, "step_size_increment": 1,   trust region for leaf motion per SCP iteration
  "termination_gap": 2, "max_iteration": 100, "min_iteration_threshold": 10,
  "mu_max": 55, "mu_min": 0.5,               monitor-unit bounds per control point
  "smooth_delta": 0.008,
  "inf_matrix_scale_factor": 0.6,
  "flag_full_matrix": 1, "sparsification": "rmr"
}
```

The same files are used by the step-and-shoot IMRT optimizer. See
[VMAT and IMRT with apertures](vmat-imrt-scp.md).

## Scorecards

Scorecards define the overall plan score ([Evaluating a plan](../concepts/evaluation.md#overall-plan-score)).
They follow the template format exported by Eclipse's scorecard tool: a header with the
prescription and a list of `ScoreTemplates`, each naming a structure, a metric
(`VolumeAtDose`, `DoseAtVolume`, `MeanDose`, `DoseAtSubVolume`, `ConformationNumber`), an input value
and unit, and `ScorePoints` (pairs of metric value and points) that are interpolated linearly.

```python
scorecard = pp.load_scorecard_json("SC_Lung(60Gy)_2022MAAS_ExampleV2.json")        # shipped file by name, or a path
scorecard = pp.adapt_scorecard_prescription(scorecard, old_pres_gy=60, new_pres_gy=66)   # rescale dose levels if needed
score, df = pp.Evaluation.get_plan_score(plan, dose_1d=sol["dose_1d"], scorecard_json=scorecard,
                                         alias_map={"SPINAL_CORD": "CORD", "TOTAL LUNG - GTV": "LUNGS_NOT_GTV"},
                                         return_score_df=True)
```

Use `alias_map` to connect the structure names in a scorecard to those in the plan.

## Data splits

`data_splits_default.json` holds the frozen benchmark splits; load them with
`pp.DataExplorer.load_config_data_splits(task=..., site=...)`. See
[Benchmark → Evaluation protocol](../benchmark/protocol.md).
