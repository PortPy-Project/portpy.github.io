# AI module (`portpy.ai`)

`portpy.ai` contains the deep-learning baselines of the [PortPy.AI benchmark](../benchmark/index.md):
data preprocessing, PyTorch models, training and testing scripts, and inference utilities that turn
predictions back into PortPy objects. Install with `pip install "portpy[ai]"` (and a CUDA build of
PyTorch for GPU training).

The module follows the structure of the pix2pix/CycleGAN code base: options are parsed into an
`opt` object, `models/` wrap networks, losses and optimizers, `data/` provides datasets.

## Two tasks, two pipelines

| | Task 1: beamlet-dose prediction | Task 2: total-dose prediction |
|---|---|---|
| Preprocess | `portpy.ai.preprocess.beamletdose_preprocess.beamletdose_preprocess(patient_ids, ..., grid="patient" \| "bev")` | `portpy.ai.preprocess.data_preprocess.data_preprocess(in_dir, out_dir, site="lung", technique_name="imrt", patient_ids=...)` |
| Dataset (`--dataset_mode`) | `beamletdose3d` (per-patient CT + per-beamlet samples) | `dosepred3d` (one npz per patient: CT, masks, beam encoding, dose) |
| Model (`--model`) | `beamletdose3d` | `doseprediction3d` |
| Networks (`--netG`) | `beamlet_unet3d`, `beamlet_vit3d`, `beamlet_swin_unetr3d`, `beamlet_ray_unet3d`, `beamlet_ray_attention_resunet3d` | `unet_128`, `unet_256`, `mednext`, `mednext_attn`, `mednext_duo` |
| Train / test | `portpy.ai.train.train(args)`, `portpy.ai.test.test(args)` | same |
| Back to PortPy | `build_predicted_influence_matrix_for_patient(...)` → predicted `InfluenceMatrix` | `predict_using_model(...)` → predicted 3D dose → dose mimicking |
| Notebook | [Beamlet-dose prediction](../tutorials/notebooks/beamlet_dose_prediction.ipynb) | [IMRT](../tutorials/notebooks/imrt_dose_prediction.ipynb), [VMAT](../tutorials/notebooks/vmat_scp_dose_prediction.ipynb) |

The MedNeXt networks require the external [`nnunet_mednext`](https://github.com/MIC-DKFZ/MedNeXt)
package; `train_upkern.py` implements MedNeXt's kernel up-sampling (3 → 5).

## Typical Task 2 run

```python
from portpy.ai.preprocess.data_preprocess import data_preprocess
from portpy.ai.train import train
from portpy.ai.test import test
from portpy.ai.preprocess.predict_using_model import predict_using_model

# 1. preprocess the PortPy patients of the training split into npz volumes
splits = pp.DataExplorer.load_config_data_splits(task="total_dose_prediction", site="lung")
data_preprocess(in_dir="./portpy_data/data", out_dir="./ai_data/lung", site="lung",
                technique_name="imrt", patient_ids=splits["train"] + splits["val"])

# 2. train
args = ["--dataroot", "./ai_data/lung", "--name", "lung_mednext", "--model", "doseprediction3d",
        "--netG", "mednext", "--dataset_mode", "dosepred3d", "--input_nc", "3", "--output_nc", "1",
        "--dose_loss", "mednext_hybrid", "--batch_size", "1", "--n_epochs", "150", "--gpu_ids", "0"]
train(args)

# 3. predict for a test patient and bring the dose back onto the PortPy grid
test(args + ["--phase", "test"])
pred_dose_1d = predict_using_model(...)          # see the notebook for the arguments
```

Then optimise a deliverable plan against `pred_dose_1d` with the fluence-map optimizer (dose
mimicking) or with `VmatScpOptimization.run_sequential_cvx_algo_prediction(pred_dose_1d)`.

Useful options: `--augment` (online augmentation), `--lambda_moment`, `--lambda_wL1`,
`--continue_train`, `--checkpoints_dir`, `--gpu_ids -1` for CPU. Run `train(["--help"])` for the full
list.

## Typical Task 1 run

```python
from portpy.ai.preprocess.beamletdose_preprocess import beamletdose_preprocess
from portpy.ai.preprocess.build_apred_batch import build_predicted_influence_matrix_for_patient

beamletdose_preprocess(patient_ids=splits["train"], local_data_dir="./portpy_data/data",
                       out_root="./ai_beamlet_data", grid="patient")
train(["--dataroot", "./ai_beamlet_data", "--name", "beamlet_unet3d", "--model", "beamletdose3d",
       "--netG", "beamlet_unet3d", "--dataset_mode", "beamletdose3d", "--gpu_ids", "0"])

A_pred = build_predicted_influence_matrix_for_patient(...)    # predicted InfluenceMatrix for a test patient
plan_pred = pp.Plan(ct=ct, structs=structs, beams=beams, inf_matrix=A_pred, clinical_criteria=criteria)
```

The `portpy.ai.inference` subpackage (`RayUNetPredictor`, `PatientGridPredictor`,
`build_ray_unet_predictor`, `build_patient_grid_predictor`) performs the per-beamlet inference with
beam-frame geometry and GPU resampling; importing it does not import torch until a predictor is built.

## Losses

`portpy/ai/models/losses3d.py` provides the radiotherapy-specific terms used by the baselines:
DVH loss, Bhattacharyya loss, weighted and masked L1, moment loss, dual-gradient L2 and BerHu.
`--dose_loss` selects `mae`, `mae_moment` or `mednext_hybrid`.

## Weights and reproducibility

Training configurations are in the notebooks; the hardware used in the paper is listed under
[Baseline results](../benchmark/baselines.md#hardware-used-in-the-paper). Trained checkpoints are not
distributed with the package at the moment; the notebooks expect them under `../checkpoints/<name>/`.

!!! tip "Respect the splits"
    Use `load_config_data_splits` for train/val/test and never evaluate on training patients. Some
    demonstration notebooks pick convenient patients for illustration; for benchmark numbers use the
    test split.
