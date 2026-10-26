# PortPy.AI benchmark

**PortPy.AI** is the benchmark component of PortPy, described in

> G. Jhanwar, M. Tefagh, Q. Huang, A. Golkarieh, L. Hong, H. Pham, V. T. Taasti, S. Tuomaala,
> A. Magliari, M. Folkerts, Y. Zhou, J. Yang, S. Nadeem, M. Zarepisheh.
> **PortPy.AI: A Benchmark for AI and Optimization in Cancer Radiotherapy Planning.**
> *Advances in Neural Information Processing Systems (NeurIPS) 2026, Evaluations and Datasets Track.*
> To appear. [Cite →](../publications.md)

It provides, on top of the PortPy toolkit:

- an **AI- and optimization-ready dataset** of 200 lung and 129 prostate patients
  ([Dataset](dataset.md)),
- **three benchmark tasks** that follow the planning pipeline ([Tasks](tasks.md)),
- **frozen patient-level splits**, standard metrics and a two-level **evaluation protocol**
  ([Evaluation protocol](protocol.md)),
- **baseline methods**, several of them clinically deployed, with their results
  ([Baseline results](baselines.md)).

<figure markdown>
![Benchmark tasks and their interconnections](../images/dose_prediction_pipeline.png){ width="95%" }
<figcaption>Task 1 predicts beamlet dose and assembles the dose-influence matrix; Task 2 predicts the patient's total dose as a planning target; Task 3 turns these into a deliverable plan, which is scored clinically.</figcaption>
</figure>

## Why a benchmark

Most AI work in radiotherapy planning has relied on institution-specific data, proprietary planning
systems and varying evaluation criteria, which makes results hard to reproduce or compare. Earlier
public resources cover part of the pipeline: dose-prediction datasets lack beamlet dose and
deliverable beam shapes; optimization datasets are small and use research dose engines whose plans
cannot be imported into a clinical system.

| | Clinical criteria | Beamlet dose | Beam shapes | Task 1 | Task 2 | Task 3 |
|---|---|---|---|---|---|---|
| OpenKBP | ✗ | limited | ✗ | ✗ | ✓ | ✗ |
| GDP-HMM | ✗ | ✗ | ✓ | ✗ | ✓ | ✗ |
| **PortPy.AI** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

PortPy.AI is, to our knowledge, the first open benchmark for radiotherapy planning that is
grounded in routine clinical practice: real machine model, FDA-approved dose engine, clinically
deployed baselines, and evaluation on the deliverable plan.

## The three tasks in one sentence each

1. **Beamlet-dose prediction** — from CT and beamlet geometry, predict the 3D dose of one
   unit-intensity beamlet; applied to all beamlets this replaces the expensive physics computation of
   the dose-influence matrix.
2. **Total-dose prediction** — from CT, structure masks and a beam encoding, predict the
   patient-specific 3D dose a good plan would deliver; it serves as a tuning-free target for the
   optimizer.
3. **Plan optimization** — from the dose-influence matrix, a reference dose and the clinical
   criteria, produce deliverable beam shapes and intensities.

## The one idea to take away

Every task is evaluated at two levels: its own accuracy **and** the clinical quality of the
deliverable plan obtained downstream. The two do not always agree. In the paper, three total-dose
architectures with practically identical prediction error produced plans whose scores spanned
15–17 % and ranked differently. A model selected on prediction error alone would have been the wrong
choice on both disease sites. Report plan quality.

## Getting started with the benchmark

1. Install PortPy and download patients ([Getting started](../getting-started/index.md)).
2. Load the frozen splits: `pp.DataExplorer.load_config_data_splits(task=..., site=...)`.
3. Run the task's baseline notebook ([Tutorials → AI dose prediction](../tutorials/index.md#ai-dose-prediction-portpyai)).
4. Evaluate with the clinical scorecard and the overall plan score
   ([Evaluation protocol](protocol.md)).

!!! note "What exists today"
    The benchmark currently covers lung and prostate, IMRT and VMAT, and the three tasks above.
    Baseline training and inference code is in `portpy.ai`; the splits and scorecards ship with
    the package. Pretrained weights are not distributed with the package at the moment.
