# portpy.ai

Deep-learning baselines for the PortPy.AI benchmark. Guide: [AI module](../user-guide/ai-module.md).

## Training and testing

::: portpy.ai.train

::: portpy.ai.test

## Preprocessing

The preprocessing scripts live in `portpy/ai/preprocess/` (a plain script folder, so they are
documented here by reference rather than rendered from docstrings):

| Function | Module | Purpose |
|---|---|---|
| `data_preprocess(in_dir, out_dir, site='lung', protocol_name=None, beam_ids=None, technique_name='imrt', patient_ids=None)` | [`data_preprocess.py`](https://github.com/PortPy-Project/PortPy/blob/master/portpy/ai/preprocess/data_preprocess.py) | Task 2: PortPy patients → npz volumes (CT, masks, beam encoding, reference dose) |
| `beamletdose_preprocess(patient_ids, ..., grid='patient'|'bev')` | [`beamletdose_preprocess.py`](https://github.com/PortPy-Project/PortPy/blob/master/portpy/ai/preprocess/beamletdose_preprocess.py) | Task 1: per-beamlet samples with geometric encodings |
| `predict_using_model(...)` | [`predict_using_model.py`](https://github.com/PortPy-Project/PortPy/blob/master/portpy/ai/preprocess/predict_using_model.py) | Run a trained Task 2 model and return the dose on the PortPy grid |
| `build_predicted_influence_matrix_for_patient(...)` | [`build_apred_batch.py`](https://github.com/PortPy-Project/PortPy/blob/master/portpy/ai/preprocess/build_apred_batch.py) | Task 1: assemble a predicted `InfluenceMatrix` |
| `pred_dose_to_original_portpy(...)` | [`pred_dose_to_original_portpy.py`](https://github.com/PortPy-Project/PortPy/blob/master/portpy/ai/preprocess/pred_dose_to_original_portpy.py) | Map a predicted volume back to the original resolution |

## Inference

::: portpy.ai.inference.inf_matrix_predictor

## Networks

::: portpy.ai.models.networks3d.define_G

## Losses

::: portpy.ai.models.losses3d
