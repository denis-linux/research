# MIRROR/6 — cyclic transformations

Input: denis-linux/binary-predictor/nba_results_01.txt, blob f4f8b1ad7a58089ff89dea86155bfdd900cd39c7, 24337 bits. Chronological split at zero-based indices 14602 and 19469 (60/20/20). Six-bit blocks, offsets 0..5, lag 1..32 blocks, phase period 1..32 blocks: 6144 candidates. For each phase fit the transformation maximizing training bit agreement, ties choose lowest index: 0 identity, 1 reverse, 2 complement, 3 reverse-complement. Select by validation bit accuracy, stable enumeration order offset/lag/period for ties. Exclude blocks crossing split boundaries. Prior observed blocks only, no recursive predicted-bit feedback.

Winner: offset 2, lag 24 blocks (144 bits), period 19 blocks (114 bits), phase rule [2,0,0,2,1,3,2,1,3,3,1,0,2,3,0,0,1,2,3]. Training 7505/14454; validation 2558/4860 (52.63%); test 2451/4860 (50.43%). Matched always-one baseline 2460/4860 (50.6173%). Paired wins 1206, losses 1215. No demonstrated improvement. Dataset previously studied; not prospective. Search bounded to these transformations, lags and periods; no claim of exhaustive absence of structure. No betting use.

Earlier adjacent sliding 6-bit block counts (24326 windows): identity 362, reverse 365, complement 339, reverse-complement 396. IID fair expectation 380.09 each; overlapping windows are dependent.
