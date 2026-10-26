# Evaluating a plan

There is no single number that captures plan quality, so PortPy offers several views that are
meant to be read together.

## Dose-volume histogram

<figure markdown>
![DVH](../images/dvh-example.png){ width="65%" }
</figure>

For every structure the **DVH** plots, against dose on the x-axis, the fraction of the structure's
volume that receives *at least* that dose. Two notations summarise points on the curve:

- \(V_{20\,\mathrm{Gy}} = 10\%\): 10 % of the structure receives 20 Gy or more.
- \(D_{95\%} = 57\,\mathrm{Gy}\): the hottest 95 % of the structure receives at least 57 Gy, i.e.
  95 % coverage at 57 Gy.

Targets should hold near 100 % up to the prescription and drop steeply; OAR curves should sit low.
`Visualization.plot_dvh` draws them; `Evaluation.get_dvh`, `get_dose` and `get_volume` return the
numbers.

## Clinical criteria and the scorecard

A **protocol** lists criteria such as

| Type | Example | Limit | Goal |
|---|---|---|---|
| `max_dose` | spinal cord | 50 Gy | 48 Gy |
| `mean_dose` | esophagus | 34 Gy | 21 Gy |
| `dose_volume_V` | lungs minus GTV, \(V_{20\,\mathrm{Gy}}\) | 37 % | — |
| `dose_volume_D` | PTV, \(D_{95\%}\) | ≥ prescription | — |

The **limit** is a hard requirement; the **goal** is the preferred value. `Evaluation.display_clinical_criteria`
evaluates every criterion of the protocol for one or several solutions and colours the result:
green when limit and goal are met, yellow when only the limit is met, red when the limit is violated.

<figure markdown>
![Clinical criteria table](../images/Visualization.png){ width="100%" }
<figcaption>Panel (d): the colour-coded criteria table. Panels (a)–(c): dose map, fluence map and DVH.</figcaption>
</figure>

PortPy also computes the conformity index, homogeneity index and biologically effective dose
(`get_conformity_index`, `get_homogeneity_index`, `get_BED`).

## Overall plan score

To compare methods across many patients a scalar is needed. PortPy implements the **overall plan
score** used in the NeurIPS 2026 benchmark, adapted from the scoring used in radiotherapy planning
competitions: a **scorecard** lists criteria, each worth a few points, and a plan's score is the sum
of the points earned.

Each criterion comes with a small table that turns the achieved value into points by piecewise-linear
interpolation. For the PTV coverage criterion of the lung scorecard:

| Fraction of PTV receiving ≥ 57 Gy | ≤ 94.5 % | 95 % | 98 % | 100 % |
|---|---|---|---|---|
| Points | 0 | 5 | 9 | 10 |

A plan covering 96.5 % earns 7 points. Criteria for structures a patient does not have are skipped,
so the maximum attainable score is patient-specific (97.0 for a typical lung patient with 13 of the
20 criteria applicable). Scores are therefore only comparable **for the same patient and the same
scorecard**.

```python
score, table = pp.Evaluation.get_plan_score(plan, dose_1d=sol["dose_1d"],
                                            scorecard_json=scorecard, return_score_df=True)
```

Two scorecards ship with PortPy (Lung 60 Gy and Prostate SBRT); see
[Configuration files](../user-guide/configuration.md#scorecards).

!!! warning "Read the score with the scorecard"
    The score aggregates; the per-criterion table explains. A method can lead on the total while
    failing one criterion badly. PortPy returns both for that reason.

## Why "deliverable plan" is the unit of evaluation

In the PortPy.AI benchmark every method, including dose-prediction models, is evaluated on the
**deliverable plan it leads to**, not on its intermediate output. The reason is empirical: in the
NeurIPS 2026 paper three total-dose models with prediction errors within 4 % of each other produced
plans whose scores differed by 15–17 %, and the ranking by error did not match the ranking by plan
quality. See [Evaluation protocol](../benchmark/protocol.md).

## Agreement with a clinical dose engine

Because PortPy's beamlet doses come from a commissioned beam model in Eclipse, plans exported from
PortPy and recalculated in the TPS agree closely with PortPy's own dose. The dose-mimicking and
TPS-import notebooks include a correction step that removes the remaining difference.

<figure markdown>
![Dose comparison between benchmark and PortPy plan in Eclipse](../images/dose_comp.JPG){ width="90%" }
<figcaption>Isodose wash in Eclipse for a clinical benchmark plan (left) and a PortPy plan after import and recalculation (right).</figcaption>
</figure>
