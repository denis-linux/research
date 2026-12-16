# Study-index reconciliation: deterministic synthetic fixture

Executed using pure JavaScript in the current connector orchestration runtime (not a local CPU/LLM experiment). Frozen inputs and observed outputs: [results](results.json). Minimal replay logic: [audit.js](audit.js).

- Candidate detected 5/5 injected mismatches; existence-only baseline detected 1/5.
- Unchanged case proposed 0 writes. This is a deterministic check of control logic, **not** a live GitHub write replay or independent evidence of operational reliability.
- Real repository observation: before reconciliation the research directory had 11 studies but index had 2 initially (later 5 due to other writes); index was subsequently extended to cover 14 directories. Verify on fresh GitHub readback separately.
- Next: inject stale SHA, missing index, wrong contents and no-op on a disposable test repository with concurrency and API errors. Record raw actual tool responses and compare with baseline. Do not modify real production data destructively.
