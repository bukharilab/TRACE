# TRACE data and reproduction

TRACE uses public biomedical evidence; it does not use patient-level records. No original source databases or benchmark records are distributed in this repository at present.

## Original sources

| Source | Role in TRACE | Official access |
|---|---|---|
| Open Targets 26.06 | Integrated target–disease, approved-drug, GWAS credible-set and literature evidence; Natural uses the textMiningSentences field of evidence_europepmc | [Dataset downloads](https://platform-docs.opentargets.org/data-access/datasets) · [Licensing](https://platform-docs.opentargets.org/licence) |
| ClinGen | Gene–disease validity curation | [File downloads and APIs](https://search.clinicalgenome.org/kb/downloads) |
| GWAS Catalog | Underlying human association studies; TRACE accesses credible-set evidence through Open Targets | [Downloads](https://www.ebi.ac.uk/gwas/docs/file-downloads/) |
| Europe PMC | Literature evidence through Open Targets | [Literature access](https://europepmc.org/) |
| openFDA | Drug-label indications and mechanisms | [Drug label data](https://open.fda.gov/apis/drug/label/download/) · [Data licensing](https://open.fda.gov/license/) |

The manuscript specifies Open Targets release 26.06. Before release, record exact input filenames, retrieval dates, release identifiers, query parameters and checksums for all inputs as applicable. Do not silently substitute a current release.

## Planned TRACE release

| Track | Calibration | Held-out test | Total |
|---|---:|---:|---:|
| Controlled | 579 | 1,276 | 1,855 |
| Challenge | 231 | 448 | 679 |
| Natural | 135 | 224 | 359 |
| Total | 945 | 1,948 | 2,893 |

The proposed release includes stable context/claim/passage IDs, relation type, source record IDs and provenance, permissions, labels, exact split/group assignments, and permissible passage text. This is a proposed schema, not a claim about the unreleased files. Preserve the original split assignments, annotations and adjudications.

Original source databases should be acquired from their providers rather than mirrored here. Check each source and individual literature record for redistribution permissions before including passage text. Where full text cannot be shared, provide lawful source references and reconstruction steps, plus annotations and metadata where permitted. Do not apply a blanket license to third-party material. The team will publish the permissible curated benchmark and data card on Hugging Face if the review permits.

## Reproduction plan

The official pipeline is forthcoming. It should contain version-pinned input acquisition, filtering and template construction, source-to-context manifests, deterministic split and presentation mapping, annotation/label documentation, evaluation scripts and commands, model versions and dependency locks, and final result checksums. The illustrative helper in src is not the research implementation.

The [TRACE dataset card on Hugging Face](https://huggingface.co/datasets/BukhariLab/TRACE) has been created for documentation. No benchmark files or full source databases have been uploaded.
