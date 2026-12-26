# TRACE — Task for Relation-Aware Citation Evaluation

**Counterbalancing and the Cost of Abstention in Biomedical QA**

TRACE is a biomedical evidence-selection benchmark that compares decisions on identical claims and passages across different presentation orders and answer-code mappings. It counts both lost and restored abstentions so aggregate citation counts do not conceal reversals.

**Release status:** project-page scaffold; preprint, final author list, official implementation, dataset, and reproduction artifacts are forthcoming. This repository is not a claim that the evaluation pipeline or data have been released.

## Project page

The dependency-free page is in `docs/index.html`. Open it directly, or preview locally:

```sh
python -m http.server 8000 --directory docs
```

Visit the [live project page](https://bukharilab.github.io/TRACE/) or http://localhost:8000. It contains the benchmark protocol, an illustrative interactive demo, exact selected manuscript results, and limitations.

GitHub Pages is configured to deploy from `main`, folder `/docs`. Author identities and the preprint link remain forthcoming.

## Repository layout

- `docs/`: standalone research project page.
- `src/`: original evaluation implementation to be added by the research team; currently includes only a small illustrative metric helper.
- `data/`: release documentation and intended data location; no benchmark records are included.
- `results/`: selected manuscript summary documentation; no raw experimental outputs are included.
- `tests/`: unit tests for the illustrative metric helper.
- `RELEASE_CHECKLIST.md`: Behraj's handoff checklist.

## Benchmark at a glance

| Track | Calibration | Held-out test | Total |
|---|---:|---:|---:|
| Controlled | 579 | 1,276 | 1,855 |
| Challenge | 231 | 448 | 679 |
| Natural | 135 | 224 | 359 |
| All | 945 | 1,948 | 2,893 |

Each context comprises a claim and two passages, with at most one sufficient passage. The protocol crosses two passage orders and six answer-code mappings to produce twelve presentations. Decisions are mapped back to stable passage identities before comparison.

## Data sources and reproducibility

TRACE uses public biomedical evidence, not patient-level records. The original resources should be downloaded from their providers rather than mirrored here: Open Targets 26.06, ClinGen, GWAS-derived evidence, Europe PMC literature evidence, and openFDA drug labels. See [Data documentation](data/README.md) for official links, release policy, and reproduction requirements.

The team plans to release the curated TRACE benchmark, annotations and stable source identifiers where permissions allow; restricted passage text must not be redistributed without permission. The official version-pinned construction pipeline and evaluation scripts are forthcoming. The complete benchmark is not currently available.

## Important limitations

TRACE does not evaluate retrieval, multi-passage synthesis, free-form citation generation, or clinical benefit/harm. Natural is limited to genetic claims and has only 28 held-out supported examples. Source redistribution conditions must be reviewed before publishing any text or evidence records.

## Citation and license

The approved author list, permanent preprint URL, citation, and code/data license decisions will be added at release. No open-source or dataset license is asserted by this scaffold.
