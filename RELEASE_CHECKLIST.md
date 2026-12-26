# TRACE release checklist — for Behraj and the research team

- [ ] Confirm authorship order, affiliations, corresponding author, and official paper title.
- [x] Public project page authorized and deployed; project author credit added; approved preprint remains forthcoming.
- [ ] Upload the approved non-anonymized arXiv preprint; fill the verified arXiv link and BibTeX in docs/index.html and README.
- [ ] Copy the actual evaluation implementation, prompt templates, deterministic label mappings, dependency lock, model and dataset versions.
- [ ] Add exact commands for each track and aggregation rule (fixed, switch, full/LOO mean logit, mean probability, plurality vote).
- [ ] Audit raw outputs and manuscript summary values against the final camera-ready/preprint tables; update page if the paper changes.
- [ ] Document model revisions/hashes where available, seeded disease-cluster bootstraps, calibration assumptions, and unknowns.
- [ ] Record input dataset versions, filenames, queries, retrieval dates and checksums. Use Open Targets 26.06 as documented; do not silently substitute updated datasets.
- [ ] Confirm source-level and record-level redistribution rights for Open Targets, ClinGen, GWAS, Europe PMC, and openFDA; provide only permitted text, annotations and provenance; use references and reconstruction instructions where needed. Do not mirror full source databases.
- [x] Create [Hugging Face dataset card](https://huggingface.co/datasets/BukhariLab/TRACE) (documentation only).
- [ ] Release the permitted TRACE benchmark on Hugging Face with the original splits, actual schema, data card, source provenance and appropriately scoped license/terms; add its verified URL after publication.
- [ ] Add project code license and explicit data-specific license/terms only after approval.
- [ ] Test evaluation scripts in a fresh environment. The metric helper here is illustrative and is not the official reconstruction.
- [x] Enable GitHub Pages from main /docs.
- [ ] Link the live project page and repository from the Bukhari Lab website.
- [ ] Test paper, code, dataset, and citation links on mobile/desktop.
