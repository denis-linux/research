# Actual journey

## 1. Represent each computational step with -1,0,+1

Action: Separate ternary weights from skip/wait/execute control; choose unambiguous fixed-width encoding

Observed outcome: Two distinct mechanisms; no new hardware required

Lesson: Ternary numerical representation and three-valued control are independent


## 2. Test real network

Action: Train FP32 and ternary QAT MLP 64-256-128-10, C11/AVX2 inference, digits 1347/450

Observed outcome: 1.58x, 98% vs 97.11%; skip slower because no entirely zero activation blocks

Evidence: [reports/011-ternary-step-neural-network.md](reports/011-ternary-step-neural-network.md)

## 3. Isolate zero-block skipping

Action: Test 2048x2048 synthetic layer with 0/50/75% zero blocks

Observed outcome: Up to 9.89x vs FP32, 2.31x vs ternary dense at 75%; exact outputs

Lesson: Sparsity must pay for detection and dispatch; artificial sparsity is not natural network sparsity


## 4. Let measured results choose format

Action: Compare six CPU kernels across 18 shape/batch/sparsity conditions; enumerate 125 MLP layer combinations with validation accuracy constraint

Observed outcome: FP32/ternary INT8 dense/FP32 selected; test 1.564x, 96.11% vs 96.67%; all 108 synthetic outputs exact

Evidence: [reports/012-hybrid-ternary-autotuning.md](reports/012-hybrid-ternary-autotuning.md)

## 5. Preserve checkpoint

Action: Copy original code and archived JSON, verify blobs/readback; add searchable research record

Observed outcome: CPU evidence archived; CUDA and LLM measurements remain pending


Exact intermediate timestamps and full runtime logs unavailable; chronology reconstructed from recorded experiments, not invented.

## 6. Search existing implementations before further development

Action: Review MPWN/HAQ/AutoQuantize, BitNet/T-MAC/TernaInfer/TWLA and CPU/GPU schedulers PowerInfer/Q-Infer/ATSInfer/APEX/FlexGen.

Outcome: [Related work and integration plan](related-work.md). Primary abstracts and project documentation partly rechecked; no new local runtime measurements.

Lesson: The separate mechanisms and mixed-precision search already exist. Reuse before implementing; benchmark joint selection, and establish novelty separately.
