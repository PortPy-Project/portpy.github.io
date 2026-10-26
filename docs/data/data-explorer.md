# DataExplorer

`DataExplorer` is the entry point to patient data and to the configuration files that ship with
PortPy.

## Creating one

```python
import portpy.photon as pp

# Local data: a folder with one sub-folder per patient
data = pp.DataExplorer(data_dir="./portpy_data/data")

# Hugging Face: browse the whole dataset, download patients on demand
data = pp.DataExplorer(hf_repo_id="PortPy-Project/PortPy_Dataset", local_download_dir="./portpy_data")
```

| Argument | Meaning |
|---|---|
| `data_dir` | local folder containing patient folders (default `../data`) |
| `patient_id` | set now or later with `data.patient_id = ...` |
| `hf_repo_id` | Hugging Face dataset id; enables browsing and downloading |
| `hf_token` | only needed for private repositories |
| `local_download_dir` | where Hugging Face downloads go (default `../hugging_face_data`) |

## Browsing patients

```python
df = data.display_list_of_patients(return_df=True)   # or in_browser=True for an HTML table
```

Lists local patients, or, with `hf_repo_id`, every patient in the dataset with disease site,
number of beams, structures and PTV volume read from the dataset's `data_info.jsonl`.

```python
data.patient_id = "Lung_Patient_3"
beams_df, structs_df = data.display_patient_metadata(return_beams_df=True, return_structs_df=True)
```

The beams table lists each available beam's id, gantry/collimator/couch angle, energy and whether
the expert planner selected it; the structures table lists names and volumes.

## Downloading from Hugging Face

```python
# the current patient, expert-selected beams only
data.filter_and_download_hf_dataset()

# all 72 beams of the current patient
data.filter_and_download_hf_dataset(use_planner_beams_only=False)

# specific beams
data.filter_and_download_hf_dataset(beam_ids_to_download=[0, 10, 20, 30])

# a cohort: up to 10 lung patients with a PTV of at least 100 cc
data.filter_and_download_hf_dataset(disease_site_filter="Lung", min_ptv_volume_cc=100,
                                    max_patients_to_download=10)
```

Other filters: `patient_ids`, `gantry_angles_filter`, `collimator_angles_filter`,
`couch_angles_filter`, `energies_filter`. After a download the explorer points `data_dir` at the
downloaded folder, so `pp.CT(data)` and friends work immediately. For scripted bulk downloads prefer
`pp.download_portpy_data` or the command-line tool ([Download data](../getting-started/download-data.md)).

## Loading configuration files

PortPy ships protocols, optimization parameters, scorecards, data splits and TCIA metadata inside
the package (`portpy/config_files/`). `DataExplorer` loads them:

```python
criteria_dict = data.load_config_clinical_criteria(protocol_name="Lung_2Gy_30Fx")   # or pp.ClinicalCriteria(data, protocol_name=...)
opt_params = data.load_config_opt_params(protocol_name="Lung_2Gy_30Fx")              # add "_vmat" protocols for VMAT
splits = pp.DataExplorer.load_config_data_splits(task="total_dose_prediction", site="lung")
tcia = data.get_tcia_metadata()                                                        # TCIA collection and subject id
```

Both loaders accept a `file_name`/path for your own JSON files. What the files contain is
described in [Configuration files](../user-guide/configuration.md).

## Low-level access

`data.load_metadata()` returns the merged JSON metadata of the current patient, and
`data.load_data(meta_data=..., ...)` / `data.load_file(...)` read the HDF5 datasets referenced by it.
The `CT`, `Structures` and `Beams` classes use these internally; you rarely need them directly.
