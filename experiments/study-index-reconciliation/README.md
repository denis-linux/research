# Study-index reconciliation: reproducible synthetic fixture

Six fixtures were evaluated with pure JavaScript in the current orchestration session. The [exact inputs](fixtures.json), [runnable Node.js validator](audit.js), and [recorded outputs](results.json) are separate files. Reproduce using `node audit.js`; compare its rows with the recorded result. The published Node.js script has not been separately run in a clean environment.

- Candidate detected 5/5 synthetic faults; file-existence-only baseline detected 1/5; unchanged control produced zero proposed writes.
- These are deterministic **synthetic test outputs**, not independent empirical proof of a reliable GitHub publication tool or an LLM-skill gain.
- Real GitHub inventory observation: 11 pre-existing study directories versus 2 initial indexed entries (intermediate index 5); after reconciliation 14 directories and 14 index entries.
- Next: use a disposable repo to inject stale SHA, missing index, wrong contents and no-op under concurrent updates; compare readback receipts and total human interventions. Keep this experiment distinct from physical model benchmarks.
