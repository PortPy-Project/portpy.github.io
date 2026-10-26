# Tutorials

Every tutorial is a Jupyter notebook from the
[`examples/`](https://github.com/PortPy-Project/PortPy/tree/master/examples) folder of the PortPy
repository, rendered here with its outputs. Click a title to read it; the GitHub link in each page
opens the source so you can download and run it. Plain-Python versions of most notebooks are in
[`examples/python_files/`](https://github.com/PortPy-Project/PortPy/tree/master/examples/python_files).

The **Needs** column lists what you need beyond `pip install portpy`. All notebooks use MOSEK by
default; for the convex problems any CVXPY solver works ([Solvers](../getting-started/solvers.md)).
Most notebooks download their patient from Hugging Face on first run.

## Start here

| Notebook | What you learn | Needs |
|---|---|---|
| [Basic tutorial](notebooks/1_basic_tutorial.ipynb) | Load a patient, create an IMRT plan, visualize and evaluate it, save and reload | – |
| [Structure operations](notebooks/structure_operations.ipynb) | Union, intersection, subtraction, expansion and shrinking of structures | – |
| [Influence-matrix down-sampling](notebooks/inf_matrix_down_sampling.ipynb) | Down-sample beamlets and voxels for faster experiments, and what it costs | – |
| [Influence-matrix sparsification](notebooks/inf_matrix_sparsification.ipynb) | Sparse vs. full influence matrix; truncation thresholds | – |

## IMRT and VMAT planning

| Notebook | What you learn | Needs |
|---|---|---|
| [VMAT with SCP](notebooks/vmat_scp_tutorial.ipynb) | VMAT planning with column generation + sequential convex programming; export the DICOM-RT plan | – |
| [Step-and-shoot IMRT with SCP](notebooks/imrt_scp_tutorial.ipynb) | IMRT with several apertures per beam via column generation + SCP | – |
| [Dose mimicking](notebooks/dose_mimicking.ipynb) | Optimize a plan to reproduce a given reference dose | Eclipse |

## How far from the global optimum? (mixed-integer references)

| Notebook | What you learn | Needs |
|---|---|---|
| [VMAT global optimum](notebooks/vmat_global_optimal.ipynb) | Globally optimal VMAT plan on a down-sampled problem vs. column generation and SCP | MIP solver |
| [IMRT global optimum](notebooks/imrt_global_optimal.ipynb) | Fluence map + leaf sequencing, column generation, SCP and a deliverability-constrained MIP compared | Gurobi |
| [Beam-orientation optimization](notebooks/beam_orientation_global_optimal.ipynb) | Globally optimal beam angles for IMRT | MIP solver |
| [DVH constraints](notebooks/dvh_constraint_global_optimal.ipynb) | Globally optimal plan that meets dose-volume-histogram constraints | Gurobi |

## AI dose prediction (`portpy.ai`)

| Notebook | What you learn | Needs |
|---|---|---|
| [Beamlet-dose prediction (Task 1)](notebooks/beamlet_dose_prediction.ipynb) | Predict the dose of individual beamlets with a 3D U-Net, assemble a predicted influence matrix, plan with it | GPU, `portpy[ai]` |
| [IMRT dose prediction (Task 2)](notebooks/imrt_dose_prediction.ipynb) | Predict a patient's 3D dose distribution and turn it into a deliverable IMRT plan | GPU, `portpy[ai]` |
| [VMAT dose prediction (Task 2)](notebooks/vmat_scp_dose_prediction.ipynb) | Predicted dose as the reference for SCP-based VMAT planning | GPU, `portpy[ai]` |

## Clinical integration

| Notebook | What you learn | Needs |
|---|---|---|
| [IMRT plan into a TPS](notebooks/imrt_tps_import.ipynb) | Leaf-sequence an IMRT plan to DICOM-RT and import it into a TPS; export optimal fluence to Eclipse | TPS / Eclipse |
| [VMAT plan into a TPS](notebooks/vmat_tps_import.ipynb) | Export a VMAT plan as DICOM-RT and import it into a TPS | TPS |
| [Your own patients from Eclipse](notebooks/eclipse_photon_dose_calculation.ipynb) | Extract beamlets, voxels and the influence matrix from Eclipse with Varian's MAAS tool, then plan in PortPy | Eclipse |
| [3D Slicer](notebooks/3d_slicer_integration.ipynb) | View CT, structures and dose in 3D Slicer from a Jupyter notebook | 3D Slicer |

!!! note "Running the notebooks"
    Clone the repository and start Jupyter inside `examples/`. The first cell adds the parent
    folder to `sys.path` so the notebooks run from a source checkout; with a pip install that line
    is harmless. Change `solver='MOSEK'` if you do not have MOSEK.
