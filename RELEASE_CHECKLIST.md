# TRACE release checklist — for Behraj and the research team

- [ ] Confirm authorship order, affiliations, corresponding author, and official paper title.
- [ ] Confirm anonymous review requirements and when the repository and site may be published.
- [ ] Upload the approved non-anonymized arXiv preprint; fill the verified arXiv link and BibTeX in docs/index.html and README.
- [ ] Copy the actual evaluation implementation, prompt templates, deterministic label mappings, dependency lock, model and dataset versions.
- [ ] Add exact commands for each track and aggregation rule (fixed, switch, full/LOO mean logit, mean probability, plurality vote).
- [ ] Audit raw outputs and manuscript summary values against the final camera-ready/preprint tables; update page if the paper changes.
- [ ] Document model revisions/hashes where available, seeded disease-cluster bootstraps, calibration assumptions, and unknowns.
- [ ] Confirm redistribution rights for Open Targets, ClinGen, GWAS, Europe PMC, and openFDA records; release IDs/provenance or permitted text only.
- [ ] Create the final Hugging Face dataset with the verified split files, schema, data card, provenance, and license; add the exact dataset URL to the project page.
- [ ] Add project code license and explicit data-specific license/terms only after approval.
- [ ] Test evaluation scripts in a fresh environment. The metric helper here is illustrative and is not the official reconstruction.
- [ ] Enable GitHub Pages from main /docs after public release is authorized.
- [ ] Link the live project page and repository from the Bukhari Lab website.
- [ ] Test paper, code, dataset, and citation links on mobile/desktop.
