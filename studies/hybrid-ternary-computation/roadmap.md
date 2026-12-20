# Roadmaps

## Actual
Concept → QAT MLP → isolated synthetic sparsity test → six-kernel benchmark → 125-combination validation search → archive.

## Optimized (proposal, not tested)
Start with matched integer kernel reference and shape/batch sweep; reject slow kernels; use held-out accuracy and whole-network latency for format selection; avoid exhaustive search on large models. No quantified improvement over original workflow yet.

## Future
- **HTC-T1** Run existing autotuner on target x86 AVX2 CPU and CUDA GPU; repeat and record actual device/version. Acceptance: Exact integer reference, median and spread, unsupported kernels logged; no claimed GPU gain without measurements.
- **HTC-T2** Compare custom packed2 CUDA kernel or ready BitNet engine and optimized CPU INT8; include activation quantization and transfers. Acceptance: End-to-end latency and memory, matched output quality, report regressions.
- **HTC-T3** Extend per-layer search to real LLM with bounded beam/coordinate search and independent evaluation. Acceptance: Compare whole-model FP/quantized baselines, held-out quality and tokens/s including placement costs.

Resume HTC-T1. No autonomous execution implied.

## Reuse-first update

Read [related work](related-work.md) before HTC-T1/T2/T3. Inspect compatibility and ready kernels, compare CPU-only/GPU-only/default offload/parallel hybrid, include transfer and synchronization in joint device/precision selection. Avoid assuming that the combined design is scientifically novel. HTC-T1 remains the checkpoint.
