# IMRT, VMAT and deliverability

The [fluence-map problem](formulation.md) treats every beamlet intensity \(x_i\) as a free
variable. A real multi-leaf collimator cannot deliver an arbitrary intensity pattern: at any instant
the open beamlets in each leaf row must form one contiguous segment between the left and right
leaf, and all open beamlets receive the same intensity. This page explains how PortPy goes from a
fluence map to something a machine can deliver, and which algorithms it ships.

<figure markdown>
![Discretization and MLC apertures](../images/discretization_latest.png){ width="70%" }
<figcaption>An aperture is a set of contiguous openings between leaf pairs. Beamlets behind a leaf receive nothing.</figcaption>
</figure>

## Route 1: fluence-map optimization + leaf sequencing (IMRT)

1. Solve the convex fluence-map problem for the chosen beam angles (`Optimization`).
2. Decompose each beam's optimal fluence map into a stack of apertures with monitor units
   (**leaf sequencing**). PortPy implements the Siochi algorithm (`leaf_sequencing_siochi`).
3. Optionally re-optimise the monitor units of the resulting apertures.
4. Write a DICOM RT-Plan (`write_rt_plan_imrt`) and import it into a TPS.

This is fast and standard, but the sequenced plan is only an approximation of the fluence map, and
the number of apertures can be large. The smoothness term in the objective exists to keep that
approximation good.

## Route 2: direct aperture optimization

Optimise the apertures themselves, so the plan is deliverable by construction. PortPy ships one
pipeline used for both VMAT (one aperture per control point) and step-and-shoot IMRT (several
apertures per fixed beam), consisting of a greedy phase and a refinement phase.

### Column generation (greedy phase)

Apertures are added one at a time. With the current apertures \(C\) and intensities \(v\) the dose
is \(d = Cv\). After solving the restricted problem, the gradient of the Lagrangian with respect to
beamlet intensities, \(A^\top \partial L/\partial d\), scores every beamlet; for each beam the most
promising deliverable aperture (contiguous openings per row) is found by a per-row search and added
as a new column. Repeat until no aperture improves the objective. This is
`VmatOptimizationColGen.run_col_gen_algo`, and it is a good warm start for what follows.

### Sequential convex programming (refinement phase)

Starting from the current leaf positions, restrict each leaf to move by at most a few beamlets.
Inside that trust region the deliverability constraint becomes convex: interior beamlets are fully
open at the aperture's intensity, boundary beamlets may take any value between zero and that
intensity, and everything else is closed. Solve this convex surrogate, reconstruct the leaf positions
from the boundary intensities, and iterate. This is `VmatScpOptimization.run_sequential_cvx_algo`.

The combination (column generation + SCP) is the algorithm used clinically at MSK for VMAT
(Dursun et al., PMB 2021 and 2023). In PortPy it is also applied to step-and-shoot IMRT by giving
each beam several apertures (`portpy.photon.imrt_scp`).

## Route 3: mixed-integer programming (reference solutions)

Deliverability can be modelled exactly with a binary variable \(z_i\) per beamlet (open/closed)
and integer left/right leaf positions per row; the constraints force contiguity and tie the beamlet
intensity to the aperture intensity. Solving the resulting mixed-integer program with Gurobi or
MOSEK gives a **globally optimal** (or provably near-optimal) plan for down-sampled problems. It is
far too slow for the clinic, days per patient, but it tells you how far a fast method is from the
optimum. PortPy provides MIP notebooks for VMAT, IMRT, beam-orientation selection and
dose-volume constraints.

## How the routes compare

On one lung patient in the NeurIPS 2026 paper, all four IMRT approaches minimised the same
objective under the same clinical constraints:

| Method | Objective | Gap to MIP | Plan score | Runtime |
|---|---|---|---|---|
| Fluence map + leaf sequencing | 1415.58 | +3.25 % | 73.11 | 1.6 s |
| Column generation only | 1698.64 | +23.90 % | 72.94 | 75 s |
| Column generation + SCP | 1379.44 | +0.62 % | 73.27 | 177 s |
| Deliverability-constrained MIP | 1370.96 | — | 73.23 | ~90 h |

Two lessons: the SCP refinement is what closes the gap, and the objective and the clinical score do
not move one-for-one, which is why PortPy reports both ([Evaluating a plan](evaluation.md)).

For VMAT on one patient the MIP and the column-generation + SCP plans scored 71.52 versus 71.48
with runtimes of 10,080 versus 1.45 minutes.

## Machine model

The PortPy dataset was generated for a Varian TrueBeam with 6 MV photons and the Millennium MLC
(lung and prostate). Aperture rules, minimum leaf gap, leaf-speed and monitor-unit limits used by the
optimizers are set in the VMAT optimization-parameter files
([Configuration files](../user-guide/configuration.md#vmat-and-aperture-parameters)). Plans are
exported as DICOM RT-Plan files that a TPS can import and recalculate
([Export to a TPS](../user-guide/export.md)).

Next: [Evaluating a plan](evaluation.md).
