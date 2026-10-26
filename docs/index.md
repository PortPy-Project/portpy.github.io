---
title: PortPy
hide:
  - navigation
  - toc
---

<div class="pp-hero" markdown>
<div markdown>

# Planning and Optimization for Radiation Therapy in Python

<p class="pp-tagline">
An open-source platform, benchmark dataset and baseline algorithms for cancer radiotherapy
treatment-planning research — built for medical physicists, optimization researchers and the
AI/ML community.
</p>

<div class="pp-badges" markdown>
[![PyPI](https://img.shields.io/pypi/v/portpy?color=darkgreen&label=PyPI)](https://pypi.org/project/portpy/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](getting-started/installation.md)
[![License](https://img.shields.io/badge/license-Apache%202.0%20%2B%20Commons%20Clause-lightgrey)](https://github.com/PortPy-Project/PortPy/blob/master/LICENSE.txt)
[![CI](https://github.com/PortPy-Project/PortPy/actions/workflows/ci.yml/badge.svg)](https://github.com/PortPy-Project/PortPy/actions/workflows/ci.yml)
[![Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Dataset-PortPy__Dataset-yellow)](https://huggingface.co/datasets/PortPy-Project/PortPy_Dataset)
[![NeurIPS 2026](https://img.shields.io/badge/paper-NeurIPS%202026-b31b1b)](publications.md)
[![Downloads](https://static.pepy.tech/badge/portpy)](https://pepy.tech/project/portpy)
</div>

[Get started](getting-started/index.md){ .md-button .md-button--primary }
[Benchmark](benchmark/index.md){ .md-button }
[Tutorials](tutorials/index.md){ .md-button }
[GitHub](https://github.com/PortPy-Project/PortPy){ .md-button }

</div>
<div class="pp-hero-media" markdown>
![A linear accelerator rotates around a patient while the multi-leaf collimator shapes each beam to the tumor](images/PortPy_Linac_intro.gif)
</div>
</div>

Radiotherapy treats roughly half of all cancer patients by aiming high-energy beams at a tumor from
many directions. Deciding the angle, shape and intensity of those beams for each patient is a
large-scale, multi-criteria, often non-convex optimization problem that has to be solved under
clinical time pressure. **PortPy** gives researchers a common, clinically grounded environment to
study that problem: real patient data with everything an optimizer needs, algorithms that are used
in the clinic, deep-learning baselines, and evaluation tools that judge a plan the way a clinic would.

<div class="pp-cards" markdown>
<div class="pp-card" markdown>
### :material-database: Clinically realistic data
200 lung and 129 prostate patients with beamlet-to-voxel dose matrices, beams, voxels, expert beam
selections, reference plans and clinical criteria, all extracted from the FDA-approved Eclipse
treatment planning system.
[Dataset →](benchmark/dataset.md)
</div>
<div class="pp-card" markdown>
### :material-chart-bell-curve-cumulative: Clinically deployed algorithms
IMRT fluence-map optimization, VMAT and step-and-shoot IMRT via column generation and sequential
convex programming — the engine of MSK's automated planning system ECHO, used on more than 10,000
patients.
[Concepts →](concepts/imrt-vmat.md)
</div>
<div class="pp-card" markdown>
### :material-target: Global-optimality references
Mixed-integer formulations for VMAT, IMRT, beam orientation and DVH constraints give slow but exact
answers against which fast heuristics and learned methods can be measured.
[Tutorials →](tutorials/index.md#how-far-from-the-global-optimum-mixed-integer-references)
</div>
<div class="pp-card" markdown>
### :material-brain: An end-to-end AI benchmark
PortPy.AI (NeurIPS 2026) defines three tasks with frozen splits, baselines and a two-level evaluation
that scores the deliverable plan, not just the prediction.
[Benchmark →](benchmark/index.md)
</div>
<div class="pp-card" markdown>
### :material-hospital-building: Deliverable, TPS-ready plans
Real multi-leaf-collimator modelling; plans export as DICOM-RT and import into a clinical TPS for
recalculation. Eclipse users can bring their own patients.
[Export →](user-guide/export.md)
</div>
<div class="pp-card" markdown>
### :material-puzzle: Open and interoperable
Problems are built in CVXPY (swap solvers in one line), data lives on Hugging Face, plans visualize
in 3D Slicer, and the whole stack is plain Python.
[Ecosystem →](ecosystem/index.md)
</div>
</div>

## A plan in a dozen lines

```python
import portpy.photon as pp

data = pp.DataExplorer(hf_repo_id="PortPy-Project/PortPy_Dataset", local_download_dir="./portpy_data")
data.patient_id = "Lung_Patient_3"
data.filter_and_download_hf_dataset()                      # ~2 GB with the expert-selected beams
ct, structs, beams = pp.CT(data), pp.Structures(data), pp.Beams(data)

protocol = "Lung_2Gy_30Fx"
criteria = pp.ClinicalCriteria(data, protocol_name=protocol)
opt_params = data.load_config_opt_params(protocol_name=protocol)
structs.create_opt_structures(opt_params=opt_params, clinical_criteria=criteria)
inf_matrix = pp.InfluenceMatrix(ct=ct, structs=structs, beams=beams)
plan = pp.Plan(ct=ct, structs=structs, beams=beams, inf_matrix=inf_matrix, clinical_criteria=criteria)

opt = pp.Optimization(plan, opt_params=opt_params, clinical_criteria=criteria)
opt.create_cvxpy_problem()
sol = opt.solve(solver="SCS", verbose=False)               # free; MOSEK/Gurobi are much faster

pp.Visualization.plot_dvh(plan, sol=sol, struct_names=["PTV", "CORD", "ESOPHAGUS", "LUNGS_NOT_GTV"])
pp.Evaluation.display_clinical_criteria(plan, sol=sol, clinical_criteria=criteria)
```

<figure markdown>
![Dose color map, beamlet intensity map, DVH and plan-quality table produced by PortPy](images/Visualization.png){ width="100%" }
<figcaption>What you get back: (a) dose overlaid on the CT, (b) a beam's fluence map, (c) dose-volume histograms, (d) a colour-coded clinical scorecard.</figcaption>
</figure>

[Walk through it step by step →](getting-started/first-plan.md)

## How PortPy fits together

<figure markdown>
![PortPy architecture: data management, plan generation and plan evaluation modules with their external packages](images/PortPy_Workflow_rev1.png){ width="100%" }
</figure>

| Module | What it does | Where to read more |
|---|---|---|
| **Data management** | Browse, filter and download the benchmark dataset; load CT, structures, beams; build, down-sample or sparsify the dose-influence matrix | [Data](data/index.md) |
| **Plan generation** | Formulate and solve planning problems with CVXPY; VMAT and step-and-shoot IMRT with deliverability constraints; MIP references; deep-learning dose prediction | [User guide](user-guide/index.md) |
| **Plan evaluation** | DVHs, dose maps, fluence maps, clinical scorecards, overall plan score; 3D Slicer; DICOM-RT export to a TPS | [Evaluating a plan](concepts/evaluation.md) |

## News

- **October 2026 — PortPy 1.2.1.** Step-and-shoot IMRT with several apertures per beam
  (`portpy.photon.imrt_scp`), transformer baselines for beamlet-dose prediction, overall plan score,
  and the frozen benchmark splits shipped with the package. [Changelog →](community/changelog.md)
- **2026 — PortPy.AI accepted at NeurIPS 2026** (Evaluations and Datasets Track). [Benchmark →](benchmark/index.md)
- **August 2026 — PortPy 1.2.0.** Beamlet dose-prediction pipeline, `portpy.ai.inference`, plan-quality scorecards.
- **September 2025 — 129 prostate patients** added to the Hugging Face dataset.

## Citing PortPy

If PortPy or the PortPy.AI benchmark is useful in your research, please cite the NeurIPS 2026 paper.
The BibTeX entry and the full list of PortPy publications are on the [Publications](publications.md) page.

!!! warning "Research use only"
    PortPy is a research platform. It is not a medical device and must not be used for clinical
    decision-making or patient treatment.
