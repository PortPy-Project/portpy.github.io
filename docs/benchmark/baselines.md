# Baseline results

All numbers are from the NeurIPS 2026 paper, evaluated on the frozen test splits
(mean ± SD over test patients unless stated). Higher plan score is better; lower MAE is better.
Plan scores are comparable only within a row pair (same patients, same scorecard).

## Summary

| Task | Baseline | Upstream metric | Plan score (reference) | Plan score (method) |
|---|---|---|---|---|
| 1 | 3D U-Net | MAE 1.4 × 10⁻⁴ ± 0.3 × 10⁻⁴ | 53.95 ± 14.64 (physics-based \(A\)) | 52.30 ± 15.51 (predicted \(A\)) |
| 2 | MedNeXt, lung | MAE 1.105 ± 0.394 Gy | 50.29 ± 9.74 (expert plan) | 45.69 ± 11.79 |
| 2 | MedNeXt, prostate | MAE 0.442 ± 0.135 Gy | 52.35 ± 12.17 (expert plan) | 48.11 ± 16.19 |
| 3 | MIP (global reference), VMAT | runtime 10,080 min | — | 71.52 |
| 3 | Column generation + SCP, VMAT | runtime 1.45 min | — | 71.48 |
| 3 | Column generation only, VMAT | runtime 0.14 min | — | 65.27 |

Task 3 results are for one representative patient.

## Task 1 — architecture comparison

Lung and prostate pooled. All three models share inputs, split, loss and decoder; only the encoder
differs. The physics-based plan score is identical across rows by construction.

| Architecture | MAE | Plan score (physics-based) | Plan score (AI-based) |
|---|---|---|---|
| U-Net 3D (baseline) | 0.000140 ± 0.000028 | 53.95 ± 14.64 | **52.30 ± 15.51** |
| ViT 3D | 0.000336 ± 0.000178 | 53.95 ± 14.64 | 51.89 ± 16.51 |
| Swin UNETR 3D | 0.000351 ± 0.000079 | 53.95 ± 14.64 | 50.31 ± 20.85 |

The transformers' MAE is 2.4–2.5× the U-Net's, yet their plan scores are only 0.4–2.0 points lower:
much of the per-beamlet error averages out when thousands of beamlets are combined into a plan.
The Swin variant is the least consistent across patients (largest plan-score variance).

## Task 2 — comparison of GDP-HMM challenge architectures

| Site | Architecture | MAE (Gy) | Plan score (reference) | Plan score (optimized) |
|---|---|---|---|---|
| Lung | MedNeXt (baseline) | 1.105 ± 0.394 | 50.29 ± 9.74 | 45.69 ± 11.79 |
| Lung | MedNeXt-Attention | 1.155 ± 0.356 | 50.29 ± 9.74 | 49.37 ± 13.54 |
| Lung | MedNeXt-DualDecoder | 1.154 ± 0.369 | 50.29 ± 9.74 | **53.38 ± 14.98** |
| Prostate | MedNeXt (baseline) | 0.442 ± 0.135 | 52.35 ± 12.17 | 48.11 ± 16.19 |
| Prostate | MedNeXt-Attention | 0.444 ± 0.133 | 52.35 ± 12.17 | **49.09 ± 15.23** |
| Prostate | MedNeXt-DualDecoder | **0.429 ± 0.131** | 52.35 ± 12.17 | 42.65 ± 16.30 |

Upstream the three models are practically indistinguishable (MAE within 4 % on lung, 3 % on
prostate). Downstream they span 7.7 points on lung and 6.4 on prostate, and the ordering is not
preserved: the dual-decoder model has the best prostate MAE and the worst prostate plan score, and
on lung it is the only model whose optimized plan exceeds the expert reference. This is the clearest
evidence for evaluating the downstream plan explicitly.

## Task 3 — IMRT on one lung patient

All methods minimise the same objective under the same clinical constraints. The scorecard maximum
for this patient is 97.0.

| Method | Objective | Gap to MIP | Plan score | Runtime |
|---|---|---|---|---|
| Fluence map + leaf sequencing | 1415.58 | +3.25 % | 73.11 | 1.6 s |
| Column generation only | 1698.64 | +23.90 % | 72.94 | 75 s |
| Column generation + SCP | 1379.44 | +0.62 % | 73.27 | 177 s |
| Deliverability-constrained MIP | 1370.96 | — | 73.23 | ~90 h |

The objective and the plan score do not move together one-for-one: the objective sums penalties over
every voxel, the scorecard reads a small set of clinical criteria.

## Hardware used in the paper

| Experiment | Hardware |
|---|---|
| Task 1 U-Net training | one node, 4 × NVIDIA H100, 480 GB RAM, up to 72 h per run |
| Task 2 MedNeXt training | NVIDIA RTX A6000 (48 GB), 3–4 h per run |
| Task 3 MIP | 2 × Intel Xeon Silver 4110, 128 GB RAM, Gurobi via CVXPY |
| Task 3 column generation + SCP | same machine, MOSEK via CVXPY |
