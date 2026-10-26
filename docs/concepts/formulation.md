# Problem formulation

## Discretization: voxels, beamlets and the dose-influence matrix

The decision variables of treatment planning are beam parameters, but plan quality is measured by
dose. The two are connected through a linear model.

<figure markdown>
![Discretizing the beam into beamlets and the body into voxels](../images/101.png){ width="85%" }
<figcaption>Each beam is divided into 2D beamlets and the patient into 3D voxels. A dose engine computes how much dose each unit-intensity beamlet deposits in each voxel.</figcaption>
</figure>

- The patient volume is divided into small cubes, the **voxels** \(j = 1,\dots,J\) (3 mm in the
  PortPy dataset).
- Each candidate beam is divided into a grid of small rectangles, the **beamlets**
  \(i = 1,\dots,I\) (2.5 mm in the PortPy dataset). Only beamlets that project onto the target plus
  a small margin are kept.
- A physics-based dose engine computes \(a_{ji}\), the dose deposited in voxel \(j\) by beamlet \(i\)
  at unit intensity. Collecting all \(a_{ji}\) gives the **dose-influence matrix**
  \(A \in \mathbb{R}^{J \times I}\), also called the dose-deposition or \(d_{ij}\) matrix.

Because dose is additive, the dose vector for beamlet intensities \(x \ge 0\) is simply

\[
d = A x .
\]

Rows of \(A\) are grouped by structure: \(A_s\) contains the rows of the voxels that belong to
structure \(s\), so \(d_s = A_s x\) is the dose to that structure. Typical sizes are
\(10^4\)–\(10^5\) beamlets and \(10^5\)–\(10^6\) voxels; \(A\) is large but sparse (PortPy loads a
sparse version by default and can also load the full matrix).

In PortPy, `InfluenceMatrix` holds \(A\) together with the voxel and beamlet geometry, and
`Structures` holds the voxel-to-structure assignment; see [Influence matrix](../user-guide/influence-matrix.md).

## The planning problem

A generic statement of the problem is

\[
\begin{aligned}
\min_{x}\quad & f(Ax, x) \\
\text{s.t.}\quad & g(Ax, x) \le 0, \qquad x \ge 0,
\end{aligned}
\]

where \(f\) and \(g\) score the dose (coverage of the target, sparing of organs) and the beamlet
intensities themselves (smoothness, deliverability). The clinically relevant form, which is also the
one `Optimization.create_cvxpy_problem` builds, is

\[
\begin{aligned}
\min_{x \ge 0}\quad & \sum_{s} w_s \,\|A_s x - p_s\|_2^2 \;+\; \text{(smoothness)} \\
\text{s.t.}\quad & \operatorname{mean}(A_s x) \le \bar d_s^{\,\mathrm{mean}} && \text{(mean-dose limits)}\\
& \max(A_s x) \le \bar d_s^{\,\max} && \text{(max-dose limits)}\\
& x \in \mathcal{X} && \text{(deliverability)}.
\end{aligned}
\]

- \(p_s\) is the prescribed dose for target structures and \(0\) for healthy structures.
- \(w_s\) are importance weights. In practice they are tuned per patient, which is slow and
  planner-dependent; reducing or removing that tuning is one motivation for AI dose prediction
  (see [Benchmark tasks](../benchmark/tasks.md)).
- Mean- and max-dose *limits* from the clinical criteria enter as hard constraints; the softer
  *goals* are pursued through the objective.
- \(\mathcal{X}\) encodes what the MLC can deliver. For fluence-map optimization it is simply
  \(x \ge 0\) and the problem is a convex quadratic program; with real apertures it becomes
  combinatorial ([IMRT, VMAT and deliverability](imrt-vmat.md)).

## What PortPy's `Optimization` class supports

Objective terms, selected per structure in the optimization-parameters JSON
([Configuration files](../user-guide/configuration.md)):

| `type` | Term | Typical use |
|---|---|---|
| `quadratic-overdose` | \(w\,\|(A_s x - d)_+\|^2 / |s|\) | Penalise dose above \(d\) in the target |
| `quadratic-underdose` | \(w\,\|(d - A_s x)_+\|^2 / |s|\) | Penalise dose below \(d\) in the target |
| `quadratic` | \(w\,\|A_s x\|^2 / |s|\) | Penalise any dose in an organ at risk or ring |
| `smoothness-quadratic` | \(w\,(\|Q_x x\|^2 + \|Q_y x\|^2)\) | Smooth fluence maps so they are deliverable with fewer monitor units |

Constraints:

| Source | Term |
|---|---|
| `max_dose` criterion | \(A_s x \le \bar d^{\max}\) voxel-wise (vectorised across structures; skipped for GTV/CTV) |
| `mean_dose` criterion | volume-weighted mean of \(A_s x \le \bar d^{\mathrm{mean}}\) |
| `dose_volume_V` / `dose_volume_D` criterion | evaluated after optimization; can be enforced through a CVaR approximation (`get_dvh_table` with `dvh_method='cvar'`) or exactly with binary variables (`add_dvh`, MIP) |
| `add_boo(num_beams)` | binary beam selection for beam-orientation optimization (MIP) |

The VMAT and IMRT aperture optimizers add aperture-regularity, aperture-similarity and
monitor-unit terms on top of the same dose objectives.

Dose values inside the optimizer are **per fraction**; PortPy divides the protocol's total doses by
the number of fractions when it builds the problem and multiplies back when it reports.

## Prioritized (hierarchical) optimization

Instead of one weighted sum, the clinical system behind PortPy (ECHO) solves a *sequence* of
problems: first satisfy the hard clinical constraints and tumor coverage, then minimise OAR dose
subject to not losing what the first stage achieved, and so on down the clinical priority list. This
removes most manual weight tuning. The reference plans in the PortPy dataset were generated this
way, and the method is available as the [ECHO-VMAT](../ecosystem/index.md) extension.

## Why this is hard

- **Scale.** Hundreds of thousands of voxels times thousands of beamlets, solved per patient within
  minutes to hours.
- **Multiple criteria.** Tumor coverage and organ sparing conflict; there is no single correct
  trade-off.
- **Non-convexity.** Deliverability constraints make the problem combinatorial; dose-volume
  constraints are non-convex too.
- **Computing \(A\).** The physics calculation for thousands of beamlets takes hours to days per
  patient on a commercial engine, which motivates learned beamlet-dose models
  ([Task 1](../benchmark/tasks.md)).

Next: [IMRT, VMAT and deliverability](imrt-vmat.md).
