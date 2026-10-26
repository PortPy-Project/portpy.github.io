# Benchmark dataset

The PortPy.AI dataset is hosted on Hugging Face at
[**PortPy-Project/PortPy_Dataset**](https://huggingface.co/datasets/PortPy-Project/PortPy_Dataset)
under the CC BY-NC 4.0 license. How to download it is described in
[Download data](../getting-started/download-data.md); the file layout in
[Patient folder format](../data/format.md).

## Cohort

| | Lung | Prostate |
|---|---|---|
| Patients | 200 (plus one phantom) | 129 |
| Source images and contours | TCIA [NSCLC-Radiomics](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) | TCIA [Prostate-Anatomical-Edge-Cases](https://doi.org/10.7937/QSTF-ST65) |
| Protocols with criteria | 2 Gy × 30 | 2.7 Gy × 26; 5 Gy × 5 |
| Machine | Varian TrueBeam, 6 MV, Millennium MLC | same |

The patient ids are `Lung_Patient_2 … Lung_Patient_200`, `Lung_Phantom_Patient_1` and
`Prostate_Patient_1 … Prostate_Patient_129`.

## How the data were generated

<figure markdown>
![Data curation pipeline](../images/PortPy_Data_Curation.png){ width="100%" }
<figcaption>Public CT and contours are the starting point; beam selection, planning-data extraction, reference planning and clinical criteria were produced in PortPy's clinical environment.</figcaption>
</figure>

The public images and contours alone are not enough for planning research. For every patient the
PortPy team, in collaboration with clinicians and the vendor:

1. **Harmonised structure names** so that a criterion such as "mean esophagus dose" can be applied
   across patients (`LUNG_L`, `LUNG_R`, `CORD`, `ESOPHAGUS`, `HEART`, `PTV`, `GTV`, …).
2. **Discretised** a full 360° arc into **72 candidate beams** at 5° spacing, the anatomy into
   **3 mm voxels**, and each beam into **2.5 mm beamlets**, keeping beamlets that intersect the
   projected target plus a 5 mm margin (roughly 10,000–100,000 beamlets per patient).
3. **Computed beamlet-to-voxel dose** for every beamlet with the Anisotropic Analytical Algorithm
   (AAA) of the Eclipse treatment planning system through its scripting API, days of computation per
   patient, and stored it as the dose-influence matrix in HDF5.
4. Had an expert **select the clinical beam arrangement** per patient (`PlannerBeams.json`).
5. Generated an **expert reference plan** with MSK's automated planning system ECHO under a fixed
   protocol per site, reviewed by a board-certified medical physicist, and stored it as DICOM RT-Dose
   and RT-Plan.
6. Curated **clinical criteria** per protocol as editable JSON.

The derivation grew the data from about 6 GB of imaging to about 8 TB of planning data.

## What each patient provides

| Component | Content | Used by |
|---|---|---|
| CT | image volume and geometry | all tasks |
| Structures | masks and metadata for targets and OARs | all tasks |
| Optimization voxels | voxel geometry, structure assignment, CT-to-dose-voxel map | optimization, evaluation |
| 72 beams | per beam: beamlet geometry (BEV), gantry/collimator/couch angles, jaw positions, sparse and full dose-influence columns | Task 1 (ground truth), Task 3 |
| Planner beams | ids of the expert-selected beams | default beam set |
| DICOM reference files | ECHO RT-Dose and RT-Plan (`rt_dose_echo_imrt.dcm`, `rt_plan_echo_imrt.dcm`, …) | Task 2 ground truth, TPS templates |
| TCIA ids | collection and subject id (via `DataExplorer.get_tcia_metadata`) | linking back to the original images |

## Frozen splits

Patient-level train/validation/test splits (≈ 80/10/10) ship with PortPy in
`portpy/config_files/data_splits/data_splits_default.json`:

| Task | Lung train / val / test | Prostate train / val / test |
|---|---|---|
| Task 1, beamlet-dose prediction (sites pooled) | 159 / 20 / 20 | 103 / 13 / 13 |
| Task 2, total-dose prediction (site-specific) | 159 / 20 / 20 | 103 / 13 / 13 |

The lung validation and test sets are **swapped** between Task 1 and Task 2 (Task 1 tests on
patients 91–100 and 191–200; Task 2 on 81–90 and 181–190), so the two prediction tasks are not
interchangeable. Load them with

```python
splits = pp.DataExplorer.load_config_data_splits(task="total_dose_prediction", site="lung")
splits["train"], splits["val"], splits["test"]
```

## Growing the dataset

Institutions with Eclipse can create PortPy-format data for their own patients and protocols with
Varian's open [MAAS-DoseInfluenceMatrix](https://github.com/Varian-MedicalAffairsAppliedSolutions/MAAS-DoseInfluenceMatrix)
tool; see [Bring your own patients](../data/bring-your-own.md). Clinical criteria are plain JSON and
can be adapted to other protocols.
