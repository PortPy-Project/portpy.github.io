# Ecosystem

PortPy-Project is organised as a lightweight **core** (this package: data access, reference
algorithms, evaluation, notebooks) plus **extension repositories** for project-specific research,
and it connects to several external tools.

## Extensions by the PortPy team

<div class="pp-cards" markdown>
<div class="pp-card" markdown>
### ECHO-VMAT
Automated VMAT planning with **hierarchical (prioritized) optimization**: tumor coverage and critical
constraints first, then healthy-tissue sparing without giving back what was achieved. The
clinically deployed approach at MSK (more than 10,000 patients), non-convexity handled by sequential
convex programming.
Papers: Dursun *et al.* PMB 2021, 2023.
[GitHub →](https://github.com/PortPy-Project/ECHO-VMAT)
</div>
<div class="pp-card" markdown>
### CompressRTP
Makes large planning problems fast by **compressing the dose-influence matrix** (randomized
sparsification, sparse-plus-low-rank decomposition) and the fluence (wavelet bases with built-in
smoothness). Drop-in with PortPy's `inf_matrix` and CVXPY problems.
Papers: Adeli *et al.* NeurIPS 2024; Tefagh *et al.* Medical Physics 2025; Tefagh & Zarepisheh PMB 2023.
[GitHub →](https://github.com/PortPy-Project/CompressRTP)
</div>
</div>

## Tools PortPy works with

| Tool | Role | Where |
|---|---|---|
| [CVXPY](https://www.cvxpy.org/) | modelling language for all optimization problems; any supported solver | [Solvers](../getting-started/solvers.md) |
| [MOSEK](https://www.mosek.com/), [Gurobi](https://www.gurobi.com/) | fast commercial solvers (free academic licenses); MIP references | [Solvers](../getting-started/solvers.md) |
| [Hugging Face](https://huggingface.co/datasets/PortPy-Project/PortPy_Dataset) | hosts the benchmark dataset; in-library downloader; browsing [Space](https://huggingface.co/spaces/PortPy-Project/portpy_dataset_visualization) | [Download data](../getting-started/download-data.md) |
| [Varian MAAS-DoseInfluenceMatrix](https://github.com/Varian-MedicalAffairsAppliedSolutions/MAAS-DoseInfluenceMatrix) | Eclipse scripting tool that exports your own patients in PortPy format | [Bring your own patients](../data/bring-your-own.md) |
| Varian Eclipse and other TPSs | import PortPy plans as DICOM-RT (or Eclipse optimal fluence) for final dose calculation | [Export to a TPS](../user-guide/export.md) |
| [3D Slicer](https://www.slicer.org/) | interactive 3D visualization; SlicerJupyter kernel | [3D Slicer](../user-guide/slicer.md) |
| [PyTorch](https://pytorch.org/) | deep-learning baselines in `portpy.ai` | [AI module](../user-guide/ai-module.md) |
| [TCIA](https://www.cancerimagingarchive.net/) | source of the de-identified CT images and contours | [Licenses](../data/licenses.md) |

## Built on PortPy by others

PortPy has been used in independent research in medical physics and machine learning venues,
including reinforcement-learning and language-model planning agents, dose prediction, and
optimization methods. If you have published work that uses PortPy, please
[let us know](../community/index.md) so we can list it on the [Publications](../publications.md) page.

## Adding your own extension

Keep project-specific code in its own repository that depends on `portpy`. You can host it under
the [PortPy-Project organisation](https://github.com/PortPy-Project) or on your own GitHub; in the
latter case tell us and we will fork and feature it. A customisable
[PortPy logo template](https://www.canva.com/design/DAFxivHC0Js/YqZREdr26pmEsIgCeuU-iA/view?utm_content=DAFxivHC0Js&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview)
is available for extension branding. See [Contributing](../community/contributing.md).
