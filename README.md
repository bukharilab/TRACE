<p align="center"><img src="docs/trace-logo.png" alt="TRACE logo" width="124"></p>

<h1 align="center">TRACE</h1>
<p align="center"><strong>Task for Relation-Aware Citation Evaluation</strong></p>
<h2 align="center">Counterbalancing and the Cost of Abstention in Biomedical QA</h2>
<p align="center"><strong>Behraj Khan · Syed Ahmed Bukhari</strong><br>A research project by <a href="https://bukharilab.org/">Bukhari Lab</a></p>

<p align="center">
  <a href="https://bukharilab.github.io/TRACE/"><img src="https://img.shields.io/badge/Research_Blog-Explore_TRACE-0B766D?style=for-the-badge" alt="Research blog"></a>
  <a href="https://bukharilab.github.io/TRACE/#resources"><img src="https://img.shields.io/badge/arXiv-Forthcoming-B31B1B?style=for-the-badge" alt="arXiv forthcoming"></a>
  <a href="https://huggingface.co/datasets/BukhariLab/TRACE"><img src="https://img.shields.io/badge/Hugging_Face-Dataset_Card-DAA520?style=for-the-badge" alt="Hugging Face dataset card"></a>
</p>

## When the evidence stays fixed, should the answer change?

TRACE is a biomedical evidence-selection benchmark that compares decisions on identical claims and passages across different passage orders and answer-code mappings. It counts lost and restored abstentions so an unchanged aggregate false-citation count cannot conceal reversals.

<p align="center"><img src="docs/trace-protocol.png" width="100%" alt="TRACE evaluation protocol: check evidence, vary presentation, align scores, and pair decisions."></p>
<p align="center"><em>Figure 2 from the manuscript. Two passage orders × six answer-code assignments = twelve presentations. Scores are aligned to stable actions before paired decisions are compared. The example is illustrative.</em></p>

**Release status:** research blog, repository scaffold, source-data links and Hugging Face documentation are available. The approved preprint, official evaluation implementation, benchmark records and reproduction outputs are forthcoming.

## Benchmark at a glance

| Track | Calibration | Held-out test | Total |
|:--|--:|--:|--:|
| Controlled | 579 | 1,276 | 1,855 |
| Challenge | 231 | 448 | 679 |
| Natural | 135 | 224 | 359 |
| **All** | **945** | **1,948** | **2,893** |

Each context comprises a claim and two passages, with at most one sufficient passage. Models must select the sufficient passage or abstain. TRACE holds evidence fixed and varies presentation; the protocol measures both directions of change.

## What does counterbalancing actually change?

<p align="center"><img src="docs/trace-paired-decisions.png" width="490" alt="Paired decision matrix: 163 both abstain, seven lost abstentions, seven restored, and 19 both cite."></p>
<p align="center"><em>Figure 1. On 196 unsupported Natural test contexts, Qwen2.5-14B has 26 false citations under either decoder, yet seven false citations disappear and seven different errors appear.</em></p>

- **Recall improves:** Qwen2.5-14B's Natural macro-F1 point estimate rises from 0.707 to 0.751; the paired gain is uncertain.
- **Aggregate errors can conceal change:** the false endorsement rate stays at 13.3%, but 14 individual contexts change citation status.
- **Aggregation and weighting matter:** mean logits, mean probabilities, and plurality vote can behave differently; the apparent gains in preserving abstentions depend on how models are weighted.
- **Paired score diagnostic:** averaging the shared citation component alone reproduces 437 of 466 lost abstentions.

<p align="center"><img src="docs/trace-natural-results.png" width="47%" alt="Natural macro-F1 intervals and wrong-citation fractions."> <img src="docs/trace-decomposition.png" width="47%" alt="Abstention loss and restoration counts by model."></p>
<p align="center"><em>Figures 4 and 7 from the manuscript. See the <a href="https://bukharilab.github.io/TRACE/#results">research blog</a> for the full figures, weighting comparison, interactive demo and limitations. These are reported results, not newly rerun experiments.</em></p>

## Explore the research

Visit the [TRACE research blog](https://bukharilab.github.io/TRACE/) to try the interactive evidence-selection example, inspect original manuscript figures and explore paired decision changes. GitHub Pages deploys from `main`, directory `/docs`.

Preview locally:

```sh
python -m http.server 8000 --directory docs
```

## Repository layout

- `docs/`: standalone research blog and original manuscript figures.
- `src/`: evaluation implementation to be added by the research team; currently includes a small illustrative metric helper only.
- `data/`: release documentation and intended data location; no benchmark records are included.
- `results/`: selected manuscript summary; no raw experimental outputs.
- `tests/`: unit tests for the illustrative helper.
- `RELEASE_CHECKLIST.md`: release handoff for Behraj and the research team.

## Data and reproducibility

TRACE uses public biomedical evidence, not patient-level records. Original resources should be acquired from their providers rather than mirrored here: Open Targets 26.06, ClinGen, GWAS-derived evidence, Europe PMC literature and openFDA drug labels. See [data documentation](data/README.md) for official access links and reproduction requirements.

The [Hugging Face TRACE dataset card](https://huggingface.co/datasets/BukhariLab/TRACE) is available as documentation only. The team plans to release curated benchmark records, annotations and stable identifiers where permissions allow. Restricted source text must not be redistributed without permission. The complete dataset and official version-pinned scripts have not yet been released.

## Scope and limitations

TRACE does not evaluate retrieval, multi-passage synthesis, free-form citation generation, or clinical benefit/harm. Natural is limited to genetic claims and includes only 28 held-out supported examples. Interpret abstention relative to the supplied evidence, not evidence elsewhere.

## Citation and license

**Behraj Khan and Syed Ahmed Bukhari.** *Counterbalancing and the Cost of Abstention in Biomedical QA.* Official arXiv link and BibTeX forthcoming.

Code and data licensing will be specified after review; no blanket license is asserted for third-party source text.
