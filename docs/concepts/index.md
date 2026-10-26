# Concepts

A short, self-contained primer on radiotherapy treatment planning for readers who come from
optimization, machine learning or software rather than medical physics, and a precise statement of
the problem PortPy solves for readers who come from the clinic.

<div class="pp-cards" markdown>
<div class="pp-card" markdown>
### Radiotherapy planning 101
What a linear accelerator does, what the multi-leaf collimator is, why every patient needs a
custom plan, and what "good" means.
[Read →](radiotherapy-101.md)
</div>
<div class="pp-card" markdown>
### Problem formulation
Voxels, beamlets and the dose-influence matrix; the optimization problem PortPy builds and the
objective and constraint types it supports.
[Read →](formulation.md)
</div>
<div class="pp-card" markdown>
### IMRT, VMAT and deliverability
Fluence maps versus apertures, why machine constraints make the problem combinatorial, and the
algorithms PortPy ships: leaf sequencing, column generation, sequential convex programming, MIP.
[Read →](imrt-vmat.md)
</div>
<div class="pp-card" markdown>
### Evaluating a plan
DVHs, max/mean/dose-volume criteria, the clinical scorecard, the overall plan score, and why PortPy
always reports the deliverable plan's quality.
[Read →](evaluation.md)
</div>
</div>

!!! tip "Further reading"
    Review articles: [Zarepisheh et al. 2022](https://pubsonline.informs.org/doi/abs/10.1287/inte.2021.1095)
    (INFORMS Journal on Applied Analytics), [Breedveld et al. 2019](https://www.sciencedirect.com/science/article/abs/pii/S0377221718307148)
    (European Journal of Operational Research), [Ehrgott et al. 2010](https://link.springer.com/article/10.1007/s10479-009-0659-4)
    (Annals of Operations Research). Videos: [ECHO at the INFORMS Edelman competition](https://www.youtube.com/watch?v=895M6j5KjPs&t=1025s),
    [Varian IMRT](https://www.youtube.com/watch?v=eZS6DVGBx0k), [Elekta VMAT](https://www.youtube.com/watch?v=AE1SxvnFT3s).
