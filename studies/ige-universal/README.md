# IGE Universal / ICEG — extension of IGE/1 (2026-12-21)
Canonical parent: https://github.com/denis-linux/methodology/blob/main/global-infinite-experience-generator.md ; ALG-0090 https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0090.json . Not a competing global methodology.
## Unified loop
Source → extract observation, candidate cause, mechanism, conditions → backward abduction and forward prediction → freeze intervention, matched control, metric and falsification criterion → bounded experiment → record outcome and uncertainty → transfer, replicate, improve generator → checkpoint. Reuse-first, RCP, ESG, UEE, OIE, IRI, DDR, FNA external memory, ART ternary abstention, cross-domain mining. Directions -1 backward, 0 current, +1 forward; separate verdict -1 refuted, 0 unresolved, +1 supported within scope. E0 source, E1 hypothesis, E2 simulation, E3 target observation, E4 independent replication. Never upgrade simulation to human evidence.
## Adapter registry (proposed, not installed)
| Domain | Source / environment | Test |
|---|---|---|
| Math | https://github.com/leanprover/lean4 | proof or counterexample |
| Algorithms | https://github.com/TheAlgorithms/Python | correctness, complexity |
| Software | https://github.com/denis-linux/research | benchmark, regression |
| Physics | https://github.com/google-deepmind/mujoco | trajectory, energy |
| RL | https://github.com/Farama-Foundation/Gymnasium | reward, held-out tasks |
| Causal RL | https://github.com/CausalAILab/Causal-Gymnasium | intervention, counterfactual |
| Causal inference | https://github.com/py-why/dowhy | assumptions, refutation |
| Games | https://github.com/google-deepmind/open_spiel | strategy performance |
| Evolution | https://github.com/devosoft/avida | digital fitness |
| Cellular automata | https://github.com/Chakazul/Lenia | pattern persistence |
| Ecology / social systems | https://github.com/projectmesa/mesa | agent-based outcomes |
| Biology | https://www.ebi.ac.uk/biomodels/ | published nonhazardous model reproduction |
| Psychology | https://osf.io/ | published consented anonymized data, replication analysis |
| Neuroscience | https://github.com/the-virtual-brain/tvb-root | computational models only |
| Optimization | https://github.com/optuna/optuna | equal-budget baseline |
| Literature | https://openalex.org/ | provenance, latest replication, unresolved questions |
## Safety and verification
No autonomous human/animal intervention, drug experiments, hazardous biology, private data scraping or external actions. Human studies require appropriate ethics, consent and expert oversight. Use public licensed data and safe simulations. No fabricated observations. Record source version, seed, parent, hypothesis, control, intervention, metric, outcome, limitations. Separate model effect from real-world causality. Correct multiple comparisons; reserve independent validation. Stop on budget, duplicates, plateau, missing permissions. Measure held-out transfer and cost per useful result, not record count. 
## Immediate executable seed
See generate.py: dependency-free toy models with exact paired counterfactuals and SQLite storage. No external adapters implemented. Each result is E2 only. The finite run is resumable by iteration index. No automatic claims about people or biological systems.
