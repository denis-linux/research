# Instruction-first neuroprocessors, executable experience and recovery

Status: partial evidence; no new runtime experiment claimed.

## Findings
- Re-enter normal execution path after learning; avoid special first-run behavior.
- Dual representation repair: recipe references executable, executable metadata can regenerate recipe; repair minimal missing part.
- Backup and skill memory share a recovery invariant: preserving bytes is insufficient without successful reconstruction.
- Separate function, experience, and execution backend; specialization need not imply model residency.

## Evidence and limits
- 25 functions proposed, not 25 resident models; 5-component starter pipeline proposed.
- Current Linux Agent README reports direct disk/RAM tools and predecessor temperature reuse: three tests about 3 s, second request no model; raw logs absent, no independent reproduction.
- Backup script generated and published, not executed on target. Wiki detection best effort; Git metadata not full platform backup.
- All historical writes returned commit SHAs; prior user-facing messages did not perform explicit post-write readback. A separate request was needed to publish backup.
- Earlier research citations in dialogue not backed by retrieved web results in visible history; sources are leads only.

## Failure analysis
- extra request to publish backup: publication not included in initial explicit request; avoidable only where standing authorization applies. Prevention: record requested artifact/destination and verify when authorized. Test: replay explicit publication vs script-only request
- backup may lose earlier moved refs despite no-prune: no-prune prevents deletion, not forced ref replacement. Prevention: immutable snapshots and restore test. Test: local bare repository force-push and restore old commit
- Wiki probe conflates absence and access/network failure: stderr discarded and boolean pipeline. Prevention: classify absent vs inaccessible; manifest per resource. Test: mock 404/403/network failure
- historical publication success not independently read back: write acknowledgment treated as sufficient. Prevention: read target branch and compare content plus links. Test: simulate accepted write with wrong target or concurrent edit
- unverified scientific citations: visible source retrieval missing. Prevention: verify original sources before publication; otherwise label leads. Test: missing source fixture

## Continuation
- P1: Implement isolated mock recipe/tool/teacher fixture with missing recipe, missing tool, API unavailable, stale values and unsafe candidate. Acceptance: correct fresh outputs, zero teacher calls on healthy repeat, no unsafe activation
- P2: Test local Git mirror force-push and immutable snapshot restoration; mock Wiki statuses. Acceptance: old and current refs recoverable; no silent failure
- P3: Benchmark direct LLM, tool-first, instruction-first and specialization with frozen tasks and equal budgets. Acceptance: report accuracy, latency, calls and regressions
- P4: Verify cited primary literature and compare cognitive architecture mechanisms. Acceptance: source-specific evidence and no novelty overclaim

Full chronological record, provenance, counterexamples, hypotheses, quantitative cost model and checkpoint: [record.json](record.json). Related prior study: [AGI scaling](../agi-autonomous-scaling/record.json). No raw private transcript retained here.
