# Radiotherapy planning 101

## The treatment

External-beam radiotherapy is part of the treatment of roughly half of all cancer patients. A
**linear accelerator** (linac) produces a beam of high-energy X-rays and rotates around the patient
on a **gantry**, so the tumor can be irradiated from many directions. Where the beams cross, the dose
adds up; the surrounding healthy tissue, crossed by only one or two beams, receives much less.

<figure markdown>
![Linac, beams converging on the tumor, and discretization into beamlets and voxels](../images/Linac_infMatrix.png){ width="100%" }
<figcaption>(a) A linac delivers a shaped beam to the patient on the couch. (b) Beams from many angles place the tumor in the crossfire; inset: the resulting dose on a CT slice. (c) Each beam is divided into beamlets and the patient into voxels.</figcaption>
</figure>

Treatment is usually split into **fractions** delivered on consecutive days, for example
2 Gy × 30 fractions = 60 Gy for a conventional lung protocol, or 8 Gy × 5 for a stereotactic
prostate protocol. PortPy's clinical criteria are expressed per protocol for this reason.

## Shaping the beam: the multi-leaf collimator

Inside the gantry head sits the **multi-leaf collimator** (MLC): two opposing banks of thin
tungsten leaves, each of which slides in and out independently. The opening between the leaves is
the **aperture**; it shapes the beam to the tumor's outline as seen from that angle. Moving the leaves
while the beam is on, or using several apertures per angle, modulates the intensity across the
beam. This is **intensity-modulated radiotherapy** (IMRT).

<figure markdown>
![MLC leaf positions at successive gantry angles](../images/MLC.png){ width="80%" }
<figcaption>MLC apertures (white) between the left (blue) and right (orange) leaf banks at successive gantry angles of a VMAT arc, as plotted by PortPy.</figcaption>
</figure>

Two delivery techniques dominate clinical practice:

- **IMRT** — a handful of fixed gantry angles (typically 5–9); at each angle the machine delivers
  one or more apertures, each with its own intensity (monitor units).
- **VMAT** (volumetric modulated arc therapy) — the gantry rotates continuously through one or more
  arcs while the leaves move and the dose rate varies; one aperture per control point, typically
  every 2–4°.

## Why every patient needs an optimization

The physician prescribes a dose to the tumor (the **planning target volume**, PTV) and limits for
the **organs at risk** (OARs): spinal cord, esophagus, heart, lungs, rectum, bladder, and so on.
Every patient's anatomy is different, so the beam angles, apertures and intensities that best satisfy
these competing goals are different too. Finding them is the **treatment-planning problem**.

In the clinic a planner today translates the physician's intent into objective weights, runs the
optimizer in a commercial **treatment planning system** (TPS), inspects the result, adjusts and
repeats. The process takes hours and the result depends on who did it. Automating it is a large part
of what PortPy's authors do clinically and what PortPy exists to support in research.

## What "good" looks like

A plan is judged on the **dose distribution** it produces. Three views are standard:

1. **Dose color map** on the CT: is the high dose on the tumor and nowhere else?
2. **Dose-volume histogram (DVH):** for each structure, the fraction of its volume receiving at
   least a given dose. Targets should stay high until the prescription and fall sharply; OAR curves
   should stay low.
3. **Clinical criteria:** a list of numeric checks such as "mean esophagus dose ≤ 34 Gy",
   "no more than 37 % of the lungs receive ≥ 20 Gy", "spinal cord maximum ≤ 50 Gy", each with a
   hard *limit* and often a softer *goal*.

<figure markdown>
![Dose distribution produced by PortPy](../images/dose_distribution.png){ width="60%" }
<figcaption>Dose overlaid on an axial CT slice with structure contours, produced by `Visualization.plot_2d_slice`.</figcaption>
</figure>

Two more things matter that a dose map does not show. The plan must be **deliverable**: the
apertures must be physically realisable by the MLC and the leaf and gantry motions must respect the
machine's speed limits. And the dose the optimizer *thinks* it delivers must match what a
clinically validated dose engine *computes*: PortPy's beamlet doses come from the commissioned
beam model of a real machine in the Eclipse TPS, so plans optimized in PortPy recalculate closely
when imported back into the TPS.

<figure markdown>
![Eclipse recalculation vs PortPy](../images/planner_vs_portpy_dvh.JPG){ width="85%" }
<figcaption>DVHs of a PortPy-optimized plan after import and recalculation in Eclipse (squares) compared with a clinical benchmark plan (triangles) for the same patient.</figcaption>
</figure>

## Where PortPy sits

<figure markdown>
![From research in PortPy to clinical deployment in a TPS](../images/PortPy-full-pipeline.jpg){ width="90%" }
<figcaption>PortPy covers the research half: data, method development and initial validation. Clinical validation and deployment happen in an FDA-approved TPS.</figcaption>
</figure>

Next: [Problem formulation](formulation.md) turns these ideas into the mathematics PortPy implements.
