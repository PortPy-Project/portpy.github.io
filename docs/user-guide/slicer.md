# 3D Slicer

[3D Slicer](https://www.slicer.org/) is a free, open-source platform for medical image computing.
PortPy uses it for interactive 3D visualization of CT, structures and dose. Notebook:
[3D Slicer integration](../tutorials/notebooks/3d_slicer_integration.ipynb).

## Option 1: open the desktop application from Python

```python
pp.save_nrrd(plan, sol=sol, data_dir=out_dir)                       # writes ct.nrrd, dose.nrrd, rtss.seg.nrrd
pp.Visualization.view_in_slicer(plan, slicer_path=r"C:\ProgramData\NA-MIC\Slicer 5.2.1\Slicer.exe",
                                data_dir=out_dir)
```

`view_in_slicer` launches Slicer with a start-up script (`portpy/photon/utils/slicer_script.py`)
that loads the NRRD files, sets the dose colour map and shows the structures. Adjust `slicer_path` to
your installation.

## Option 2: inside a Jupyter notebook

Install the **SlicerJupyter** extension in 3D Slicer and start a notebook on the Slicer kernel.
Then:

```python
pp.Visualization.view_in_slicer_jupyter(plan, sol=sol, show_ct=True, show_dose=True, show_structs=True)

import JupyterNotebooksLib as slicernb
slicernb.ViewDisplay()           # embed the Slicer view in the notebook
```

The Slicer kernel runs Slicer's own Python, so PortPy and its dependencies must be installed into
it (`pip install portpy` from within Slicer's Python, or via `slicer.util.pip_install`).

## Beyond viewing

Slicer's RT extension ([SlicerRT](https://slicerrt.github.io/)) adds DICOM-RT import/export,
segmentation editing, registration and DVH tools. A typical loop is: edit or add a structure in
Slicer, export the mask, register it in PortPy with `structs.create_structure`, re-optimise.
