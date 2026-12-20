# Monte Carlo rule search — 2026-12-21

## Observed historical replay
Source: [binary-predictor input](https://github.com/denis-linux/binary-predictor/blob/main/nba_results_01.txt), Git blob f4f8b1ad7a58089ff89dea86155bfdd900cd39c7. 24337 bits, 12416 ones. Warmup 128; chronological training 12040 scored events, validation 6084, final test 6085. Previously studied dataset; not genuinely new prospective evidence.

Generate 4096 unique Boolean truth-table rules using 1–4 distinct past lags in 1..128. Fixed PRNG xorshift32 seed 20261221. Select top 64 by training score, rank by validation, freeze winner and top-15 majority ensemble. Independent random bit candidate control: 4096 seeds, select on train only. Baselines: training majority, previous bit, Markov 1/2/3/4/6/8 trained on first half. No future inputs or test-label selection in this run.

| Model | Train % | Validation % | Final test % |
|---|---:|---:|---:|
| Majority 1 | 50.723 | 51.709 | 50.813 |
| Random bit winner | 51.761 | 50.493 | 50.337 |
| Rule winner (validation) | 51.171 | 52.350 | 50.008 |
| Rule winner (train only) | 51.919 | 51.742 | 50.452 |
| Top-15 ensemble | 52.151 | 52.498 | 50.452 |
| Markov 4 | 51.229 | 50.033 | 50.616 |
| Markov 8 | 55.141 | 50.000 | 50.025 |

Final ensemble 3070/6085 vs majority 3092/6085, 22 fewer correct predictions. No improvement established. Validation winner uses lags 51,93,117, truth-table integer 244; apparent historical patterns did not generalize. One seed, exploratory split, limited model class; no claim of independence of source events, future accuracy or profits.

Reproduction: [Node script](https://github.com/denis-linux/binary-predictor/blob/main/archive/random_rule_search_20261221.js) and [full result](https://github.com/denis-linux/binary-predictor/blob/main/archive/random_rule_search_20261221.json), executed in JS tool on fetched actual dataset and read back from GitHub. Next research: pre-register rolling forward protocol on genuinely new data; compare adaptive contextual predictors to majority and simple fixed rules, report paired differences, abstention coverage and uncertainty. Do not select by final test or claim a pattern exists based on best in-sample fit.
