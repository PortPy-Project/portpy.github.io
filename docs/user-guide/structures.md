# Structures

`Structures` holds one 3D binary mask per structure on the CT grid and the operations to derive new
structures from them. Notebook: [Structure operations](../tutorials/notebooks/structure_operations.ipynb).

```python
structs = pp.Structures(data)
structs.get_structures()                 # names
structs.get_volume_cc("PTV")             # volume in cc
mask = structs.get_structure_mask_3d("PTV")
```

## Boolean operations

```python
structs.union("LUNG_L", "LUNG_R", new_struct_name="LUNGS")
structs.intersect("PTV", "LUNGS", new_struct_name="PTV_IN_LUNG")
structs.subtract("PTV", "GTV", new_struct_name="PTV_MINUS_GTV")
```

If `new_struct_name` is omitted the first structure is modified in place. Pass `return_mask=True`
to get the mask without registering a structure.

## Margins

```python
structs.expand("PTV", margin_mm=5, new_struct_name="PTV_5mm")
structs.shrink("PTV", margin_mm=3, new_struct_name="PTV_core")
```

Expansion and shrinking are isotropic 3D morphological operations in millimetres, respecting the
CT voxel size.

## Creating, modifying, deleting

```python
structs.create_structure("MY_ROI", mask_3d)        # any boolean array on the CT grid
structs.modify_structure("MY_ROI", mask_3d)
structs.delete_structure("MY_ROI")
```

## Optimization structures from a protocol

The optimization-parameter files define helper structures with `structure_def` expressions, for
example rings around the target. `create_opt_structures` evaluates them in one call:

```python
structs.create_opt_structures(opt_params=opt_params, clinical_criteria=clinical_criteria)
# creates e.g. LUNGS_NOT_GTV = (LUNG_L | LUNG_R) - GTV, RIND_0 = (PTV+5) - PTV, ...
```

Expression grammar: `A | B` union, `A & B` intersection, `A - B` subtraction, `A + n` expand by
*n* mm, `A - n` shrink by *n* mm, `A + inf` the whole body. Call this **before** creating the
`InfluenceMatrix`, so the new structures receive optimization voxels.

## Visual check

```python
pp.Visualization.plot_2d_slice(ct=ct, structs=structs, slice_num=60, struct_names=["PTV", "PTV_5mm", "CORD"])
```

## Notes

- Structure names in the dataset are harmonised (`PTV`, `GTV`, `CORD`, `ESOPHAGUS`, `HEART`,
  `LUNG_L`, `LUNG_R`, `BODY`, `SKIN`, …; prostate: `PTV`, `RECTUM`, `BLADDER`, `URETHRA`,
  `FEMUR_L`, `FEMUR_R`, …). Check `data.display_patient_metadata()` for a given patient.
- `get_fraction_of_vol_in_calc_box` reports how much of a structure lies inside the dose calculation
  box; mean-dose constraints are scaled by it.
