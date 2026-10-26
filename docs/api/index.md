# API reference

Generated from the docstrings of the current PortPy source. Import everything from
`portpy.photon`:

```python
import portpy.photon as pp
```

## Core classes

| Class | Role |
|---|---|
| [`DataExplorer`](data_explorer.md) | browse, download and load patient data and configuration files |
| [`CT`](ct.md) | CT volume |
| [`Structures`](structures.md) | structure masks and operations |
| [`Beams`](beams.md) | beams, beamlets and per-beam influence data |
| [`InfluenceMatrix`](influence_matrix.md) | the dose-influence matrix |
| [`Plan`](plan.md) | container for a planning case |
| [`ClinicalCriteria`](clinical_criteria.md) | protocol criteria |
| [`Optimization`](optimization.md) | CVXPY fluence-map optimization |
| [`Evaluation`](evaluation.md) | metrics, criteria table, plan score |
| [`Visualization`](visualization.md) | plots and 3D Slicer |

## Aperture optimization

| Module | Role |
|---|---|
| [`portpy.photon.vmat_scp`](vmat_scp.md) | `Arcs`, `VmatOptimizationColGen`, `VmatScpOptimization` |
| [`portpy.photon.imrt_scp`](imrt_scp.md) | `create_imrt_plan`, `ImrtOptimizationColGen`, `ImrtScpOptimization` |

## Utilities and AI

| Module | Role |
|---|---|
| [`portpy.photon.utils`](utils.md) | leaf sequencing, DICOM-RT writers, Eclipse fluence, downloader, scorecards, pickling, NRRD |
| [`portpy.ai`](ai.md) | preprocessing, training, testing and inference for dose prediction |

!!! note
    Private members (leading underscore) are omitted. Docstrings are written in reStructuredText
    (`:param name:`) style; if a signature looks incomplete here, the source is one click away on GitHub.
