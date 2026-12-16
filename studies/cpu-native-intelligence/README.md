# CPU-native intelligence — research retrospective

Canonical [record.json](record.json). Scope: the available current dialogue from its first CPU question through the audit; no unrelated chats or private logs. No physical benchmark was run.

## Findings
CPU-first design changes the computation, rather than merely accelerating dense inference: a cognitive scheduler dispatches a dependency graph to eligible logic, search, prediction, code, learning and validation executors. Shared physical RAM is a resource pool, not permission to share private unit memory. Reuse verified native tools and only invoke neural computation when required. Measure completed original tasks at fixed correctness, not tokens alone.

## Evidence and limits
Conditional DDR4-2133 peak: 2 × 2133 × 8 = 34,128 MB/s; 4 channels = 68,256 MB/s. This is arithmetic, not measured bandwidth or inference gain. The 18-core/36-thread illustrative allocation is not an optimized mapping; SMT and concurrent memory-bound tasks share resources. Earlier BitNet 2.37–6.17x figure is an unverified reported claim in this audit, not a target result. No measured negative performance result exists. The professor analogy and numerical potential ratings are conceptual, not empirical.

## Next experiment
Compare single CPU LLM with tools, static specialization and adaptive DAG scheduling under identical frozen task sets and resource limits. Collect topology, bandwidth, isolated and concurrent profiles, correctness, latency p50/p95, throughput, RAM, tokens and energy where measurable. Include serial tasks and memory-bound contention as counterexamples, and test transfer to synthetic Linux diagnostics/OCR. Preserve failures and raw aggregate timings. Prior-art review and target execution remain open.

## Reuse
[Resource inventory ALG-0063](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0063.json), [ALG-0070](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0070.json), [ALG-0077](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0077.json), [NCO](https://github.com/denis-linux/methodology/blob/main/neural-computation-offloading.md), [SBRA](https://github.com/denis-linux/methodology/blob/main/strength-based-role-allocation.md), [BDO](https://github.com/denis-linux/methodology/blob/main/bottleneck-driven-optimization.md). No new duplicate methodology or world-novelty claim.


## Deep retrospective
[Hidden mechanisms, counterexamples and transfer tests](hidden-mechanisms.md): 12 local candidates, four compositions, and a cross-level abstraction ladder. These are qualitative interpretations, not 12 new canonical algorithms or independent experimental findings.
