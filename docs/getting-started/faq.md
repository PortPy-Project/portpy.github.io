# Frequently asked questions

## Licensing

??? question "What license does PortPy use?"
    The code is distributed under the **Apache 2.0 license with the Commons Clause** and is free
    for non-commercial academic and research use. Commercial use requires a separate license;
    contact the principal investigator, Masoud Zarepisheh ([zarepism@mskcc.org](mailto:zarepism@mskcc.org)).

??? question "What license does the dataset use?"
    The benchmark dataset on Hugging Face is released under **CC BY-NC 4.0**. The underlying CT
    images and contours come from TCIA collections with their own licenses (CC BY-NC 3.0 for the
    lung collection, CC BY 4.0 for the prostate collection), which must be cited as well. See
    [Licenses and attribution](../data/licenses.md).

??? question "Can I use PortPy clinically?"
    No. PortPy is a research platform; it is not a medical device and must not be used for
    clinical decision-making or patient treatment.

## Data

??? question "How can I use my own patient data?"
    PortPy currently supports importing patient data from the **Varian Eclipse** treatment
    planning system through its scripting API, using Varian's open-source
    [MAAS-DoseInfluenceMatrix](https://github.com/Varian-MedicalAffairsAppliedSolutions/MAAS-DoseInfluenceMatrix)
    tool. It extracts everything PortPy needs, including the beamlet-to-voxel dose matrix.
    See [Bring your own patients](../data/bring-your-own.md).

??? question "Can I use another dose engine (matRad, TOPAS, ...) and PortPy only for optimization?"
    PortPy's goal is clinically deliverable plans whose dose matches a commercial TPS, so it does
    not integrate other dose engines today. If you compute a dose-influence matrix elsewhere you
    can still write it in PortPy's HDF5/JSON format ([Patient folder format](../data/format.md))
    and use PortPy for optimization and evaluation.

??? question "Do I need the whole 8 TB dataset?"
    No. Download the patients you need. One patient with expert-selected beams is about 2 GB;
    with all 72 candidate beams about 20 GB. See [Download data](download-data.md).

??? question "Which patients should I use for training, validation and testing?"
    Use the frozen patient-level splits shipped with PortPy
    (`DataExplorer.load_config_data_splits`). They differ between Task 1 and Task 2, see
    [Evaluation protocol](../benchmark/protocol.md).

## Planning

??? question "Does PortPy support proton therapy?"
    Not at the moment; PortPy supports photon (IMRT and VMAT) planning. The package is organised
    as `portpy.photon` so that other modalities can be added.

??? question "Does PortPy support VMAT?"
    Yes. VMAT planning with column generation and sequential convex programming is in
    `portpy.photon.vmat_scp`, and the resulting plans can be written as DICOM-RT. See
    [VMAT and IMRT with apertures](../user-guide/vmat-imrt-scp.md).

??? question "Do I need MOSEK or Gurobi?"
    Not to get started. The free solvers SCS and Clarabel are installed with PortPy. They are
    considerably slower, and the mixed-integer notebooks need a MIP-capable solver in practice.
    See [Solvers](solvers.md).

??? question "How do I add or change a clinical criterion or an objective weight?"
    Edit the JSON configuration files or modify them in Python before building the problem.
    See [Configuration files](../user-guide/configuration.md).

## People

??? question "I have a medical physics background but no optimization background. Can I use PortPy?"
    Yes. The notebooks and this documentation are written so that you can create, evaluate and
    export plans without writing optimization code. The [Concepts](../concepts/index.md) pages give
    the background when you want it.

??? question "I have an optimization or ML background but no medical physics background. Can I use PortPy?"
    Yes. Many contributors come from optimization and engineering. The
    [Radiotherapy planning 101](../concepts/radiotherapy-101.md) page and the
    [Benchmark](../benchmark/index.md) section are written for you.

??? question "How can I contribute or get help?"
    Open an [issue on GitHub](https://github.com/PortPy-Project/PortPy/issues) for bugs and
    questions, and read [Contributing](../community/contributing.md) for how to propose changes.
    Contact details are on the [Community](../community/index.md) page.
