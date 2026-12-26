# Selected reported results

The values below are transcribed from the provided manuscript, not newly rerun experiments. Check against the final preprint before public release.

- Figure 5: Qwen2.5-14B, Natural test, 196 unsupported contexts: 163 abstain→abstain, 7 abstain→cite, 7 cite→abstain, 19 cite→cite, fixed rule prompt vs full mean-logit averaging.
- Figure 7: Qwen2.5-14B, 64 held-out Challenge MIX− contexts: fixed 15; mean logits 25; plurality vote 13; mean probabilities 6 false citations.
- Table 7: equal model weights, switch vs LOO loss 36.4% vs 34.8%; restoration 20.8% vs 24.1%. Pooled starts: loss 12.1% vs 7.4%; restoration 10.6% vs 12.5%.
- Figure 6: 437 of 466 lost abstentions reproduced by averaging the shared citation preference component alone.
- Table 2: Qwen2.5-14B fixed/full Natural under rule instruction: macro-F1 .707/.751; grounded recall .893/.964; false endorsement rate .133/.133; selective risk .528/.491.

The actual prediction records, code outputs, and bootstrap results will be provided by the research team after verification.
