# Data

PortPy's data model is deliberately simple: **one folder per patient**, small JSON files for
metadata and HDF5 files for the large arrays. The same format is used for the benchmark dataset on
Hugging Face and for patients you extract from your own Eclipse system.

<div class="pp-cards" markdown>
<div class="pp-card" markdown>
### Patient folder format
Every file in a patient folder, what it contains, and how the pieces reference each other.
[Read →](format.md)
</div>
<div class="pp-card" markdown>
### DataExplorer
Browse the dataset, inspect a patient's beams and structures, filter and download from Hugging
Face, load configuration files.
[Read →](data-explorer.md)
</div>
<div class="pp-card" markdown>
### Bring your own patients
Extract beamlets, voxels and the dose-influence matrix from Eclipse with Varian's MAAS tool and
plan them in PortPy.
[Read →](bring-your-own.md)
</div>
<div class="pp-card" markdown>
### Licenses and attribution
What you may do with the data and whom to cite.
[Read →](licenses.md)
</div>
</div>

Downloading is covered in [Getting started → Download data](../getting-started/download-data.md);
the cohort, curation and splits in [Benchmark → Dataset](../benchmark/dataset.md).

## The objects you work with

| Class | Built from | Holds |
|---|---|---|
| `DataExplorer` | a data directory or a Hugging Face repo id | patient list, metadata, config loaders, downloader |
| `CT` | `DataExplorer` | the Hounsfield-unit volume and its geometry |
| `Structures` | `DataExplorer` | 3D masks of every structure, boolean and margin operations |
| `Beams` | `DataExplorer`, optional `beam_ids` | per-beam geometry, beamlets, jaw positions, MLC name, and the dose-influence columns |
| `InfluenceMatrix` | `CT`, `Structures`, `Beams` | the assembled matrix \(A\) and the voxel/beamlet bookkeeping for the chosen resolution |
| `ClinicalCriteria` | `DataExplorer`, protocol name | criteria of a protocol |
| `Plan` | all of the above | the container passed to optimizers, evaluators and exporters |

```python
data = pp.DataExplorer(data_dir="./portpy_data/data")
data.patient_id = "Lung_Patient_3"
ct, structs, beams = pp.CT(data), pp.Structures(data), pp.Beams(data)
```
