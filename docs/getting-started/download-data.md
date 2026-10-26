# Download data

The PortPy benchmark dataset lives on Hugging Face at
[**PortPy-Project/PortPy_Dataset**](https://huggingface.co/datasets/PortPy-Project/PortPy_Dataset).
It is **not bundled** with the Python package. Each patient is one folder; what it contains is
described in [Patient folder format](../data/format.md).

!!! info "How much to expect"
    A patient is about **2 GB** with the expert-selected beams (the default) and about **20 GB**
    with all 72 candidate beams. The whole dataset is roughly 8 TB. Download only what you need.

## Option 1 — command line

```bash
pip install "portpy[data]"
download_portpy_data --patients Lung_Patient_3 Lung_Patient_4 --beam-mode planner --out ./portpy_data
```

| Flag | Meaning |
|---|---|
| `--patients` | One or more patient ids, e.g. `Lung_Patient_3`, `Prostate_Patient_12`, `Lung_Phantom_Patient_1` |
| `--beam-mode planner` | Expert-selected beams only (default) |
| `--beam-mode all` | All 72 candidate beams |
| `--beam-mode ids --beam-ids 0,10,20` | Only the listed beam ids |
| `--beam-mode none` | CT, structures, voxels and DICOM reference files, no beams |
| `--out` | Output directory. Patients are written to `<out>/data/<patient_id>` |
| `--max-workers` | Parallel downloads (default 8) |

The download is resumable; rerunning the command only fetches missing files.

## Option 2 — from Python

```python
import portpy.photon as pp

pp.download_portpy_data(["Lung_Patient_3", "Lung_Patient_4"], out="./portpy_data", beam_mode="planner")
data = pp.DataExplorer(data_dir="./portpy_data/data")
```

`beam_mode` takes the same values as the command-line flag; for specific beams pass
`beam_mode="ids", beam_ids=[0, 10, 20]`.

## Option 3 — on demand through `DataExplorer`

Create the explorer with the Hugging Face repository id and let it fetch patients when you ask for
them. This is what the [first-plan walkthrough](first-plan.md) and the test-suite do.

```python
data = pp.DataExplorer(hf_repo_id="PortPy-Project/PortPy_Dataset", local_download_dir="./portpy_data")
data.display_list_of_patients()            # table of every patient in the dataset
data.patient_id = "Lung_Patient_3"
data.filter_and_download_hf_dataset()      # downloads this patient (expert beams) if not present
```

`filter_and_download_hf_dataset` can also select patients by disease site, minimum PTV volume,
gantry/collimator/couch angles or beam energy, and cap the number downloaded; see
[DataExplorer](../data/data-explorer.md).

## Option 4 — browse first

The [Hugging Face Space](https://huggingface.co/spaces/PortPy-Project/portpy_dataset_visualization)
lets you browse patient metadata in a web dashboard and download selected patients. It is slower than
the options above and sleeps when idle, so use it to explore rather than to bulk-download.

## Where to point PortPy afterwards

`DataExplorer(data_dir=...)` expects a folder that contains one sub-folder per patient. With the
command-line and Python downloaders that folder is `<out>/data`. With on-demand download through
`DataExplorer`, the explorer repoints itself automatically after the first download.

## Picking a patient

- `Lung_Phantom_Patient_1` is the smallest (a phantom; used by the test-suite).
- The notebooks mostly use `Lung_Patient_2`, `Lung_Patient_3` and `Lung_Patient_6`.
- For benchmark work, respect the frozen splits: see [Evaluation protocol](../benchmark/protocol.md).

## Source data and attribution

CT images and contours come from two public TCIA collections,
[NSCLC-Radiomics](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) (lung) and
[Prostate-Anatomical-Edge-Cases](https://doi.org/10.7937/QSTF-ST65) (prostate). Please cite them
alongside PortPy; see [Licenses and attribution](../data/licenses.md).
