# Patient folder format

```
Lung_Patient_3/
├── CT_MetaData.json                 geometry of the CT volume
├── CT_Data.h5                       ct_hu_3d  (slices × rows × cols, int16)
├── StructureSet_MetaData.json       list of structures with names and volumes
├── StructureSet_Data.h5             one uint8 mask per structure, same shape as the CT
├── OptimizationVoxels_MetaData.json dose-voxel resolution, calculation box
├── OptimizationVoxels_Data.h5       ct_to_dose_voxel_map  (CT voxel → optimization voxel index)
├── PlannerBeams.json                {"IDs": [0, 6, 12, 18, 24, 30, 35]}  expert-selected beams
├── Beams/
│   ├── Beam_0_MetaData.json         angles, isocenter, jaws, MLC, energy, SSD/SAD, file pointers
│   ├── Beam_0_Data.h5               beamlets, BEV contours, inf_matrix_sparse, inf_matrix_full
│   ├── Beam_5_MetaData.json
│   ├── Beam_5_Data.h5
│   └── …                            72 beams, ids 0–71, gantry = 5° × id
└── DicomFiles/                      ECHO reference RT-Dose / RT-Plan (and original DICOM for some patients)
    ├── rt_dose_echo_imrt.dcm
    └── rt_plan_echo_imrt.dcm
```

Every `*_MetaData.json` entry that ends in `_File` points to a dataset inside an HDF5 file, written
as `"<file>.h5/<dataset path>"`. The numbers below are for `Lung_Patient_3`.

## CT

`CT_MetaData.json`

```json
{"origin_xyz_mm": [-250.11, -250.11, -305.9],
 "resolution_xyz_mm": [0.98, 0.98, 3],
 "size_xyz_mm": [512, 512, 107],
 "direction": [1, 0, 0, 0, 1, 0, 0, 0, 1],
 "ct_hu_3d_File": "CT_Data.h5/ct_hu_3d"}
```

`CT_Data.h5` holds `ct_hu_3d` with shape `(107, 512, 512)` (z, y, x) in Hounsfield units.

## Structures

`StructureSet_MetaData.json` is a list of structures (name, volume, file pointer).
`StructureSet_Data.h5` has one dataset per structure, a `uint8` mask on the CT grid:
`BODY, CORD, ESOPHAGUS, GTV, HEART, LUNG_L, LUNG_R, PTV, SKIN` for this patient. Names are
harmonised across the dataset so that clinical criteria apply to every patient.

## Optimization voxels

Optimization runs on a coarser grid than the CT. `OptimizationVoxels_MetaData.json`:

```json
{"ct_voxel_resolution_xyz_mm": [0.98, 0.98, 3],
 "dose_voxel_resolution_xyz_mm": [2.93, 2.93, 3],
 "ct_to_dose_voxel_map_File": "OptimizationVoxels_Data.h5/ct_to_dose_voxel_map",
 "cal_box_xyz_start": [-242.78, -198.82, -193.4],
 "cal_box_xyz_end": [248.67, 107.22, -65.9]}
```

`ct_to_dose_voxel_map` maps every CT voxel to the index of its optimization voxel (−1 outside the
calculation box). Rows of the dose-influence matrix are indexed by optimization voxel.

## Beams

Each beam has a metadata file and a data file. `Beam_0_MetaData.json` (abridged):

```json
{"ID": 0, "gantry_angle": 0, "collimator_angle": 0, "couch_angle": 0,
 "iso_center": {"x_mm": 47.8, "y_mm": -2.0, "z_mm": -127.2},
 "jaw_position": {"top_left_x_mm": -42.5, "top_left_y_mm": 40, "bottom_right_x_mm": 35, "bottom_right_y_mm": -40},
 "MLC_name": "VARIAN MILLENIUM 120", "beam_modality": "Photon", "energy_MV": "6",
 "SSD_mm": 868.61, "SAD_mm": 1000,
 "beamlets": {"id_File": "Beam_0_Data.h5/beamlets/id", "width_mm_File": "...", "position_x_mm_File": "...", "MLC_leaf_idx_File": "..."},
 "influenceMatrixSparse_File": "Beam_0_Data.h5/inf_matrix_sparse",
 "influenceMatrixFull_File": "Beam_0_Data.h5/inf_matrix_full", ...}
```

`Beam_0_Data.h5`:

| Dataset | Shape | Meaning |
|---|---|---|
| `beamlets/id`, `width_mm`, `height_mm`, `position_x_mm`, `position_y_mm`, `MLC_leaf_idx` | (544, 1) | geometry of each beamlet in the beam's-eye view and the MLC leaf row it belongs to |
| `MLC_leaves_pos_y_mm` | (60, 1) | y positions of the MLC leaf rows |
| `BEV_structure_contour_points/<structure>/Segment-k` | (n, 2) | projected contours of target structures in the beam's-eye view |
| `inf_matrix_full` | (432753, 544) float32 | dense dose-influence columns of this beam: optimization voxels × beamlets |
| `inf_matrix_sparse` | (1098259, 3) float32 | the same matrix in COO form (row, column, value) after thresholding small entries |

PortPy loads the sparse representation by default; `pp.Beams(data, load_inf_matrix_full=True)` loads
the dense one, needed for the most accurate final dose and for dose correction (see
[Influence matrix](../user-guide/influence-matrix.md)). `InfluenceMatrix` concatenates the selected
beams' columns into one matrix \(A\) and renumbers beamlets.

## DICOM reference files

`DicomFiles/` contains the ECHO reference plan as DICOM RT-Dose and RT-Plan. The RT-Plan serves as
a **template** when PortPy writes its own plan (`write_rt_plan_imrt`, `write_rt_plan_vmat`), and the
RT-Dose is the Task 2 ground truth. For some patients the original DICOM CT and structure set are
included too. The command-line downloader fetches `DicomFiles/**` with every patient.

## Sizes

| Item | Size |
|---|---|
| CT, structures, voxels, metadata | ~30 MB |
| One beam with sparse and full matrix | 150–300 MB |
| Patient with 7 expert beams | ~2 GB |
| Patient with all 72 beams | ~20 GB |

## Writing your own data

Anything that produces the files above in this layout can be planned in PortPy. The supported
route is Varian's Eclipse extraction tool ([Bring your own patients](bring-your-own.md)); for data
from other sources, mirror the format and run `pp.create_ct_dose_voxel_map(<patient folder>)` to
generate the voxel map if your exporter does not.
