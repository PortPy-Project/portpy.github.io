# Publications

## Citing PortPy

If PortPy or the PortPy.AI benchmark is useful in your research, please cite:

> G. Jhanwar, M. Tefagh, Q. Huang, A. Golkarieh, L. Hong, H. Pham, V. T. Taasti, S. Tuomaala,
> A. Magliari, M. Folkerts, Y. Zhou, J. Yang, S. Nadeem, M. Zarepisheh.
> **PortPy.AI: A Benchmark for AI and Optimization in Cancer Radiotherapy Planning.**
> *Advances in Neural Information Processing Systems (NeurIPS), Evaluations and Datasets Track*, 2026. To appear.

```bibtex
@inproceedings{jhanwar2026portpyai,
  title     = {PortPy.AI: A Benchmark for AI and Optimization in Cancer Radiotherapy Planning},
  author    = {Jhanwar, Gourav and Tefagh, Mojtaba and Huang, Qijie and Golkarieh, Alireza and Hong, Linda and Pham, Hai and Taasti, Vicki Trier and Tuomaala, Seppo and Magliari, Anthony and Folkerts, Michael and Zhou, Ying and Yang, Jie and Nadeem, Saad and Zarepisheh, Masoud},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS), Evaluations and Datasets Track},
  year      = {2026}
}
```

A machine-readable `CITATION.cff` is in the repository (GitHub's *Cite this repository* button).
If you use the dataset, please also cite the TCIA source collections listed under
[Licenses and attribution](data/licenses.md).

## Methods implemented in PortPy

**Benchmark and platform**

- Jhanwar G. *et al.* PortPy.AI: A benchmark for AI and optimization in cancer radiotherapy planning. *NeurIPS 2026*, Evaluations and Datasets Track (to appear).

**VMAT and IMRT aperture optimization (column generation + sequential convex programming)**

- Dursun P., Hong L., Jhanwar G., Huang Q., Zhou Y., Yang J., Pham H., Cervino L., Moran J. M., Deasy J. O., Zarepisheh M. Automated VMAT treatment planning using sequential convex programming: algorithm development and clinical implementation. *Physics in Medicine & Biology* 68(15):155006, 2023.
- Dursun P., Zarepisheh M., Jhanwar G., Deasy J. O. Solving the volumetric modulated arc therapy (VMAT) problem using a sequential convex programming method. *Physics in Medicine & Biology* 66(8):085004, 2021.

**Automated planning with prioritized optimization (ECHO), source of the reference plans**

- Zarepisheh M., Hong L., Zhou Y., Huang Q., Yang J., Jhanwar G., Pham H. D., Dursun P., Zhang P., Hunt M. A., Mageras G. S., Yang J. T., Yamada Y., Deasy J. O. Automated and clinically optimal treatment planning for cancer radiotherapy. *INFORMS Journal on Applied Analytics* 52(1):69–89, 2022.
- Zarepisheh M., Hong L., Zhou Y., Oh J. H., Mechalakos J. G., Hunt M. A., Mageras G. S., Deasy J. O. Automated intensity modulated treatment planning: the expedited constrained hierarchical optimization (ECHO) system. *Medical Physics* 46(7):2944–2954, 2019.

**Deep-learning dose prediction**

- Jhanwar G., Dahiya N., Ghahremani P., Zarepisheh M., Nadeem S. Domain knowledge driven 3D dose prediction using moment-based loss function. *Physics in Medicine & Biology* 67(18):185017, 2022.

**Compression and fast optimization (CompressRTP extension)**

- Adeli S., Tefagh M., Jhanwar G., Zarepisheh M. Randomized sparse matrix compression for large-scale constrained optimization in cancer radiotherapy. *Advances in Neural Information Processing Systems* 37, 2024.
- Tefagh M., Jhanwar G., Zarepisheh M. Compressed radiotherapy treatment planning: a new paradigm for rapid and high-quality treatment planning optimization. *Medical Physics*, 2025.
- Tefagh M., Zarepisheh M. Built-in wavelet-induced smoothness to reduce plan complexity in intensity modulated radiation therapy (IMRT). *Physics in Medicine & Biology*, 2023.

## Talks and videos

- ECHO at the INFORMS Franz Edelman Award competition (2021 finalist): [video](https://www.youtube.com/watch?v=895M6j5KjPs&t=1025s).
- Conference presentations at AAPM and ICCR are linked from the repository's `docs/` folder and the
  [ECHO-VMAT](https://github.com/PortPy-Project/ECHO-VMAT) README.

## Work using PortPy

PortPy has been used by independent groups since 2023 in journals such as *Physics in Medicine &
Biology* and *Medical Physics* and at NeurIPS, AAPM, ASTRO and ICCR. A curated list is in
preparation; if your paper uses PortPy, please [tell us](community/index.md) and we will add it.
