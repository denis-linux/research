# AGI / llm.asm — research retrospective

Primary data: [measurements.json](measurements.json). Full retrospective and continuation: [record.json](record.json). Prior report: [AGI experiment](https://github.com/denis-linux/AGI/blob/364b7e2e29dc544de3c523f43e88bacc847889a9/experiments/asm-runtime/results-2026-12-15.md).

**Observed:** 44.98 vs 43.5958 tok/s at best tested decode configurations (+3.175%, 4 vs 8 configured threads). At 18 threads +44.84% is a different denominator. Prefill is slower for ASM at all sampled thread counts; batching differs. Three reps each, different cache seed and 63 vs 64 timed decode passes. No quality, energy, concurrent throughput or GPU result established.

**Transfer:** evaluate component by workload phase, resource budget and end-to-end benefit; negative results can identify a narrower role. Preserve raw sample precision and provenance, and reconcile copied diagrams against canonical invariants before publishing. Do not equate tool generation with weight learning or thread allocation with actual CPU use.

**Next:** matched CPU concurrency and quality, then real routing, GPU and learning tests. No production architecture replacement. The original archive is not published; measurements are allowlisted derivatives. See record for hypotheses, errors, prevention, alternatives and checkpoint.

## Deep experience analysis
[12 hidden mechanisms and 3 compositions](deep-mechanisms.json): source observations, reconstructed mechanisms, steps, examples, limits, counterexamples and tests. Conditional routing crossover is illustrative only; independent transfer and system experiments remain pending.
