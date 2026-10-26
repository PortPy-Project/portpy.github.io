# Bring your own patients

PortPy can plan any patient for which the [patient folder](format.md) exists. Today the supported
way to produce one is from the **Varian Eclipse** treatment planning system.

!!! note "Scope"
    Eclipse users only, photon beams only. PortPy does not include a dose engine; the beamlet
    doses are computed by Eclipse's clinically commissioned algorithm, which is what makes the
    resulting plans TPS-consistent.

## The extraction tool

Varian Medical Affairs Applied Solutions publishes
[**MAAS-DoseInfluenceMatrix**](https://github.com/Varian-MedicalAffairsAppliedSolutions/MAAS-DoseInfluenceMatrix),
an open-source Eclipse Scripting API (ESAPI) tool developed in collaboration with the PortPy team. For
a plan in Eclipse it:

1. splits each field into beamlets of a configurable size,
2. runs a dose calculation for every beamlet with the institution's commissioned photon model,
3. writes the CT, structures, optimization voxels, beam geometry and the sparse/full dose-influence
   matrices in PortPy's JSON + HDF5 format.

It runs as an Eclipse script (Tools → Scripts) or from the command line with a patient id, course and
plan name; a configuration file sets the output folder and beamlet size. The build must match your
Eclipse version, and the `Photon_EclipseVolumeDoseCalcModel` setting must match a calculation model
available at your site. Running thousands of beamlet dose calculations takes a while; plan for hours
per patient.

## Planning the extracted patient in PortPy

Follow the [Eclipse notebook](../tutorials/notebooks/eclipse_photon_dose_calculation.ipynb). The
differences from a dataset patient are small:

```python
data = pp.DataExplorer(data_dir=r"C:\PortPy_Export")      # folder written by the MAAS tool
data.patient_id = "MyPatient"
pp.create_ct_dose_voxel_map(os.path.join(data.data_dir, data.patient_id))   # once per patient

ct = pp.CT(data)
structs = pp.Structures(data)
beams = pp.Beams(data, load_inf_matrix_full=True)
clinical_criteria = pp.ClinicalCriteria(data, protocol_name="Lung_2Gy_30Fx")
opt_params = data.load_config_opt_params(protocol_name="Lung_2Gy_30Fx")
structs.create_opt_structures(opt_params=opt_params, clinical_criteria=clinical_criteria)
inf_matrix = pp.InfluenceMatrix(structs=structs, beams=beams, is_bev=True, is_full=True)
my_plan = pp.Plan(structs=structs, beams=beams, inf_matrix=inf_matrix, clinical_criteria=clinical_criteria)
```

- `create_ct_dose_voxel_map` adds the `ct_to_dose_voxel_map` dataset that PortPy needs.
- `is_bev=True` tells `InfluenceMatrix` to use the beam's-eye-view beamlet layout written by the tool.
- Structure names in your export must match the names in the protocol you use (`PTV`, `CORD`, …);
  rename in Eclipse before exporting, or edit the criteria JSON
  ([Configuration files](../user-guide/configuration.md)).

From here everything is the same: optimize, evaluate, and export the plan back as DICOM-RT or as an
Eclipse optimal-fluence file ([Export to a TPS](../user-guide/export.md)).

## Other sources

If you compute beamlet doses with another engine, write them in the
[patient folder format](format.md). PortPy will optimize and evaluate them, but the plans will only be
as TPS-consistent as your dose engine is.

## Contributing data

If you would like to contribute de-identified patients to the public benchmark, please
[contact us](../community/index.md) first; data must be shareable under a license compatible with
CC BY-NC 4.0.
