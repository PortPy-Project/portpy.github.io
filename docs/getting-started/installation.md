# Installation

PortPy requires **Python 3.11 or newer** and runs on Windows, Linux and macOS.

## With pip

=== "Core"

    ```bash
    pip install portpy
    ```

    Data access, optimization with CVXPY (the free solvers Clarabel and SCS are included),
    evaluation and visualization.

=== "With the data downloader (recommended)"

    ```bash
    pip install "portpy[data]"
    ```

    Adds `huggingface_hub` and `pydicom`, which the Hugging Face downloader and the DICOM
    reference files need.

=== "With MOSEK and DICOM export"

    ```bash
    pip install "portpy[mosek,pydicom]"
    ```

    MOSEK is a commercial solver with a free [academic license](https://www.mosek.com/products/academic-licenses/).
    `pydicom` is needed to write DICOM-RT plans and read RT Dose files.

=== "With the AI module"

    ```bash
    pip install "portpy[ai]"
    ```

    Adds PyTorch and the training utilities for `portpy.ai`. For GPU training install the
    CUDA build of PyTorch first, following the [PyTorch instructions](https://pytorch.org/get-started/locally/),
    then install PortPy. The MedNeXt total-dose models additionally need the
    [`nnunet_mednext`](https://github.com/MIC-DKFZ/MedNeXt) package.

=== "Everything"

    ```bash
    pip install "portpy[all]"
    ```

## From source

```bash
git clone https://github.com/PortPy-Project/PortPy.git
cd PortPy
pip install -e ".[all]"
```

The editable install (`-e`) is what you want if you plan to modify PortPy or run the test-suite
(`pip install -e ".[test]"` then `pytest`).

## Optional external software

| Software | Needed for | Notes |
|---|---|---|
| [MOSEK](https://www.mosek.com/) or [Gurobi](https://www.gurobi.com/) | Fast solves; the mixed-integer notebooks | Free academic licenses. See [Solvers](solvers.md). |
| [3D Slicer](https://www.slicer.org/) | Advanced visualization | Desktop viewer or the SlicerJupyter kernel. See [3D Slicer](../user-guide/slicer.md). |
| Varian Eclipse + [MAAS-DoseInfluenceMatrix](https://github.com/Varian-MedicalAffairsAppliedSolutions/MAAS-DoseInfluenceMatrix) | Planning your own patients | Eclipse scripting tool, photon only. See [Bring your own patients](../data/bring-your-own.md). |
| [HDFView](https://www.hdfgroup.org/downloads/hdfview/) | Inspecting the HDF5 data files | Optional. |

## Check the installation

```python
import portpy, cvxpy
print(portpy.__version__)
print(cvxpy.installed_solvers())
```

You should see a version such as `1.2.1` and a solver list that includes at least `CLARABEL` and `SCS`.

## Troubleshooting

??? question "`ImportError: huggingface_hub` when downloading data"
    Install the data extra: `pip install "portpy[data]"`.

??? question "`SolverError` mentioning MOSEK"
    The notebooks default to `solver='MOSEK'`. Either install MOSEK with a license
    (`pip install "portpy[mosek]"`) or pass a free solver, for example `opt.solve(solver='SCS')`.
    See [Solvers](solvers.md).

??? question "Windows: `OSError` about long paths while downloading"
    The downloader sets a short Hugging Face cache inside your output folder. If you still hit
    the 260-character limit, use a short output path such as `C:\pp_data` or enable long paths in
    Windows.

??? question "Jupyter cannot find `portpy` after a source install"
    The notebooks start with `sys.path.append('..')` so they can run from the cloned repository
    without installing. If you installed with pip, remove or ignore that line.
