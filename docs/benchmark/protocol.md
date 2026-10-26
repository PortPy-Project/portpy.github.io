# Evaluation protocol

## Principles

1. **Same patients, same criteria, same dose model.** Every method is evaluated on the frozen test
   split of each task with the clinical criteria shipped in PortPy and the dose-influence matrices
   of the dataset.
2. **Two levels.** Report the task's own metric *and* the quality of the deliverable plan it leads
   to. The downstream comparison is the primary one; the upstream metric is a fast signal for model
   selection that does not by itself establish clinical value.
3. **Paired comparisons.** Because the maximum attainable plan score depends on the patient, a
   method's score is always reported next to its reference on the same patients: the physics-based
   plan (Task 1), the expert plan (Task 2), the MIP solution (Task 3).
4. **Score plus scorecard.** No scalar captures all clinical criteria. Always show the
   per-criterion comparison alongside the overall score.

## Splits

Use `data_splits_default.json` as shipped. Train on `train`, select models on `val`, report on
`test`. Do not mix the Task 1 and Task 2 lung splits: their validation and test sets are swapped.

```python
import portpy.photon as pp
t1 = pp.DataExplorer.load_config_data_splits(task="beamlet_dose_prediction")           # both sites
t2_lung = pp.DataExplorer.load_config_data_splits(task="total_dose_prediction", site="lung")
```

## Metrics

| Level | Task 1 | Task 2 | Task 3 |
|---|---|---|---|
| Upstream | MAE of predicted vs. physics beamlet dose; visual dose maps | MAE of predicted vs. reference total dose (Gy); visual dose maps | — |
| Downstream | overall plan score and scorecard of plans optimized with predicted \(A\) vs. physics \(A\) | overall plan score and scorecard of the dose-mimicked deliverable plan vs. the reference plan | overall plan score, scorecard, runtime |

### Overall plan score

Defined by a scorecard: each criterion maps the achieved dose-volume value to points by
piecewise-linear interpolation between tolerance levels; the plan score is the sum over the criteria
whose structures the patient has ([details](../concepts/evaluation.md#overall-plan-score)).
Implemented as `Evaluation.get_plan_score`, which returns the total and the per-criterion breakdown.

```python
scorecard = pp.load_scorecard_json(...)        # one of the shipped scorecards or your own
score, df = pp.Evaluation.get_plan_score(plan, dose_1d=sol["dose_1d"], scorecard_json=scorecard,
                                         alias_map={"SPINAL_CORD": "CORD", "TOTAL LUNG - GTV": "LUNGS_NOT_GTV"},
                                         return_score_df=True)
```

`alias_map` maps the structure names used in a scorecard onto the names in the plan. If a scorecard
was written for a different prescription, rescale it with `adapt_scorecard_prescription`.

### Clinical scorecard

`Evaluation.display_clinical_criteria(plan, sol=[sol_a, sol_b], sol_names=["Method", "Reference"], clinical_criteria=criteria)`
tabulates every criterion for several solutions side by side; `return_df=True` gives a DataFrame
for aggregation across a cohort.

## Reporting a new method

A report that others can compare against should state:

- the task, disease site(s), and that the default splits were used;
- upstream metric on the test split (mean ± SD);
- plan score of the method **and** of its reference on the same patients (mean ± SD), with the
  scorecard used;
- the per-criterion comparison (at least for the criteria that changed most);
- for Task 3: runtime, hardware and solver;
- how the deliverable plan was obtained (fluence map + leaf sequencing, column generation + SCP, …)
  and that it was checked for deliverability (exported as DICOM-RT).

For Task 3, comparing against the MIP baseline is feasible only on a few representative patients
because of its runtime; for cohort-scale comparisons use the column-generation + SCP and
column-generation-only baselines and report summary statistics together with scorecard comparisons.

## Reproducing the paper's numbers

The baseline notebooks under [Tutorials → AI dose prediction](../tutorials/index.md#ai-dose-prediction-portpyai)
contain the preprocessing, training and inference configurations. Training the Task 1 U-Net took up
to 72 hours on a node with four H100 GPUs; the Task 2 MedNeXt models trained in a few hours on a
single RTX A6000. Trained weights are not currently distributed with the package.

## Safety and scope

All data are retrospective and de-identified; the lung and prostate images do not include the head.
PortPy and its baselines are for research only and must not be used for clinical decision-making.
