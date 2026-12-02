# Evidence inventories and figure scripts

Supporting data and code for the review *From Static Folds to Validated Ensembles: Artificial Intelligence in Structure-Based Drug Discovery* (Erhan Keles, Bogazici University; ORCID [0000-0003-1201-9158](https://orcid.org/0000-0003-1201-9158)). The review is submitted to the *European Journal of Medicinal Chemistry*.

**Archived copy (cite this):** Zenodo DOI to be added after the first release.

## Contents

- `inventories/Table_S1.tsv` to `Table_S5.tsv`: the per-method inventories behind Table 7 of the review. One row per method family (44 in all), with the highest validation level reported among the cited publications (C0–C5, defined in Table 2 of the review) and the DOI identities needed to check each cited publication. Grades are author assessments and have not been independently re-coded. Row counts must not be added as a unique-study total, because a publication can appear in several rows.
- `scripts/`: Python scripts that regenerate Figures 1, 2 and 4 and the graphical abstract (`build_*.py`), a label-overflow check for the graphical abstract, the AlphaFold DB model used in Figure 5 panel (a) (`AF-O00329-F1-model_v6.pdb`, public, from https://alphafold.ebi.ac.uk) and a README with run instructions. Figures 3 and 5 have no generating script; Supporting Methods S1 and S2 in the Supporting Information describe how they were built.

## Use of AI tools

The information in the inventories was extracted from the cited publications with a large language model (Claude, Anthropic; model version not recorded) and graded by the author. The graphical-abstract script was written with Claude (Anthropic; Opus 5, Opus 5.5 and Sonnet 5.5, December 2026) and its content is taken from Figure 1 and Table 7 of the review.

## Licence

- Data (`inventories/`): CC BY 4.0, see `LICENSE-DATA.md`.
- Code (`scripts/`): MIT, see `LICENSE`.
- The Zenodo record carries one licence field, set to CC BY 4.0.

## Citation

See `CITATION.cff` (GitHub's "Cite this repository" button reads it). After the first release, use the Zenodo DOI; once the article is published, cite the article as well.
