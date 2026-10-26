# Licenses and attribution

## Code

PortPy is distributed under the **Apache License 2.0 with the Commons Clause**. You may use,
modify and share the code for non-commercial academic and research purposes. The Commons Clause
withholds the right to *sell* the software, which includes offering it as a hosted or consulting
service or incorporating it into a commercial product. Commercial use requires a separate license;
contact Masoud Zarepisheh ([zarepism@mskcc.org](mailto:zarepism@mskcc.org)).
Full text: [`LICENSE.txt`](https://github.com/PortPy-Project/PortPy/blob/master/LICENSE.txt).

## Benchmark dataset

The derived planning data on Hugging Face (dose-influence matrices, beams, voxels, reference plans,
clinical criteria) is released under **CC BY-NC 4.0**, matching the most restrictive source
collection.

## Source imaging collections

The CT images and contours come from The Cancer Imaging Archive (TCIA). Users must follow TCIA's
[data usage policies](https://www.cancerimagingarchive.net/data-usage-policies-and-restrictions/)
and cite the collections:

| Site | Collection | License | Citation |
|---|---|---|---|
| Lung | [NSCLC-Radiomics](https://www.cancerimagingarchive.net/collection/nsclc-radiomics/) | CC BY-NC 3.0 | Aerts, H. J. W. L. *et al.* Data from NSCLC-Radiomics (version 4). The Cancer Imaging Archive, 2014. |
| Prostate | [Prostate-Anatomical-Edge-Cases](https://doi.org/10.7937/QSTF-ST65) | CC BY 4.0 | Kanwar, A. *et al.* Stress-testing pelvic autosegmentation algorithms using anatomical edge cases. *Physics and Imaging in Radiation Oncology* 25, 100413 (2023). |

`DataExplorer.get_tcia_metadata()` returns the TCIA collection and subject id of each PortPy patient
so that the original images can be retrieved.

## Citing PortPy

Please cite the NeurIPS 2026 paper when you use the toolkit or the benchmark; the BibTeX entry is
on the [Publications](../publications.md) page, and the repository carries a `CITATION.cff` for
GitHub's *Cite this repository* button.

## De-identification and intended use

All data are retrospective and de-identified; the lung and prostate images do not include the
head. PortPy and the baselines are intended solely for research and development and must not be
used for clinical decision-making or patient treatment.
