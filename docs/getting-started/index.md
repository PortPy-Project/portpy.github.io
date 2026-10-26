# Getting started

PortPy is a regular Python package. Getting a first treatment plan on screen takes three steps:

<div class="pp-cards" markdown>
<div class="pp-card" markdown>
### 1. Install
`pip install "portpy[data]"` on Python 3.11 or newer. Optional extras add MOSEK, DICOM export and
the deep-learning module.
[Installation →](installation.md)
</div>
<div class="pp-card" markdown>
### 2. Get a patient
Download one patient from the Hugging Face dataset with the command-line tool, from Python, or let
`DataExplorer` fetch it on demand.
[Download data →](download-data.md)
</div>
<div class="pp-card" markdown>
### 3. Make a plan
Load the patient, pick a clinical protocol, solve an IMRT plan with a free solver and look at the DVH
and clinical scorecard.
[Your first plan →](first-plan.md)
</div>
</div>

Then:

- [Solvers](solvers.md) explains which solver to use and what to expect from the free ones.
- [FAQ](faq.md) answers the questions we get most often.
- [Tutorials](../tutorials/index.md) are the example notebooks, grouped by what you want to do.
- [Concepts](../concepts/index.md) is a short primer for readers new to radiotherapy planning.

!!! tip "Which audience are you?"
    **Medical physicist** — start with [Your first plan](first-plan.md), then
    [Export to a TPS](../user-guide/export.md) and [Bring your own patients](../data/bring-your-own.md).
    **Optimization researcher** — read [Problem formulation](../concepts/formulation.md), then the
    [Optimization](../user-guide/optimization.md) guide and the global-optimality notebooks.
    **AI/ML researcher** — go to the [Benchmark](../benchmark/index.md) and the
    [AI module](../user-guide/ai-module.md) guide.
