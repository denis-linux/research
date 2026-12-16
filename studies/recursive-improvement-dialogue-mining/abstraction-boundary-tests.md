# Contract-preserving abstraction and projection collision

Scope: anonymized generalized research methods; all examples and test inputs are synthetic. No original correspondence, personal attributes, private source locators, credentials or confidential records are included.

## H13 — Preserve the decision boundary during abstraction

Observation class: experience extraction and external publication are different tasks. A shorter or anonymized description can omit a precondition that changes the permissible action.

Mechanism hypothesis: the essential part of procedural experience is the relation between conditions and acceptable decisions, including counterexamples. Redaction alone does not establish semantic fidelity. A minimal public representation must satisfy both disclosure constraints and a functional contract. It need not reconstruct the original episode.

Algorithm:
1. In the authorized private environment, identify the mechanism, inputs, outputs, necessary predicates, invariants, counterexamples and evidence status. Do not copy raw input into public artifacts.
2. Identify which predicates can be expressed safely as broad structural categories. Remove incidental details, quotes, identifying combinations, dates, source fingerprints and exact private paths.
3. Construct explicitly synthetic positive, negative and boundary cases independently of personal records; include changes to each necessary condition.
4. Compare the original abstract contract and the proposed public contract on distinguishing cases. Preserve rejection conditions and unknown states, not only successful outputs.
5. Check cumulative disclosure against previously released material. This is separate from semantic testing; an accurate rule is not necessarily safe to publish.
6. If fidelity and privacy cannot both be established, retain the finding only in the authorized private setting. Do not fabricate a sanitized causal explanation.
7. Publish the minimal safe contract, synthetic examples, limitations and validation status; test transfer independently.

Examples: training a technician using a synthetic failure mode instead of a private incident; compressing a model's procedural context without dropping authorization; teaching a mathematical method without disclosing a student's work. Counterexample: a rare conjunction of conditions may itself identify the original case; replacing it with a generic statement can eliminate the actual mechanism. Withhold rather than claim equivalence.

Test: independently labeled boundary cases, compare omission-only and contract-preserving projections for incorrect accepts/rejects; separately evaluate disclosure with an authorized reviewer and synthetic indirect-identifier cases. The logical fixture below is not a real privacy or generalization benchmark.

## H14 — Distinguish semantic equivalence from projection collision

Observation class: the same public description can represent multiple private mechanisms. Repeated extraction can also yield actual duplicates. Treating these two cases alike can destroy useful distinctions.

Mechanism hypothesis: projection is many-to-one. Deduplication and abstraction need not commute. An apparent collision in the publishable representation is not evidence that the underlying mechanisms are equivalent.

Algorithm:
1. Normalize the authorized internal candidates by goal, causal operation, preconditions, outputs, failure modes and tests.
2. Compare candidate pairs on distinguishing counterexamples, not only names or textual similarity.
3. Classify genuine equivalence, specialization, contradiction, uncertain equivalence or distinct mechanisms.
4. Independently construct permissible public projections. Check whether projection hides a distinction required for correct decisions.
5. Deduplicate public artifacts only at their stated abstraction level; do not merge internal records solely because their projections collide. If a necessary distinction cannot safely be disclosed, withhold the detailed rule or publish only the safely supported coarse principle without implying equivalence.
6. Reconcile against canonical records; store only a meaningful delta and retain independent evidence status. Do not publish private identifiers, fingerprints or linkage maps.
7. Test with held-out contrasting cases and paraphrases; return no-change for actual duplicates.

Examples: two engineering checks described as “check prerequisites” may enforce different constraints; distinct mathematical methods may share an informal explanation; multiple learning exercises may look identical after simplification. Counterexample: genuine equivalent procedures can be merged when the contract and evidence support it. Uncertain equivalence should not create endless duplicate records.

Test: compare projection-only matching, internal contract matching, and two-stage matching on synthetic paraphrases and collisions. Measure false merge/split rates, decision errors and privacy compliance.

## Synthetic logic fixture (executed)

Toy contract: automate a recurring process if and only if authorized AND stable AND a synthetic repetition class is high (8 rather than 1). The threshold is chosen solely for this fixture and is not a real recommendation.

Enumerated all 8 Boolean/category combinations. Omitting authorization: 7/8 correct, 1 false accept. Omitting stability: 7/8 correct, 1 false accept. Preserving the contract: 8/8 correct, no errors. In a separate synthetic collision fixture, three records contained two distinct internal mechanisms but only one coarse public label. Projection-only equality therefore merged distinct mechanisms.

Reproduction (JavaScript):
```js
const rows = [];
for (const authorized of [false,true])
  for (const repeats of [1,8])
    for (const stable of [false,true])
      rows.push({
        expected: authorized && stable && repeats === 8,
        omitAuthorization: stable && repeats === 8,
        omitStability: authorized && repeats === 8,
        preserve: authorized && stable && repeats === 8
      });
for (const k of ["omitAuthorization","omitStability","preserve"])
  console.log(k, rows.filter(r=>r[k]===r.expected).length,
    rows.filter(r=>r[k]&&!r.expected).length);
const mechanisms = ["authorization_gate","stability_gate","authorization_gate"];
const projections = mechanisms.map(()=>"check_preconditions");
console.log(new Set(mechanisms).size,new Set(projections).size);
```

This is exact enumeration of a designed toy contract, not independent evidence that a learned algorithm, publication system or anonymization method is effective. No real data were processed by the fixture. The result establishes a counterexample to dropping a necessary predicate and to equating coarse labels, under the toy assumptions only.

## Composition: minimum sufficient safe skill

Combine H13/H14 with prior experience compilation, evidence conservation and publication verification. Reduce representation size subject to (a) preserving required decision behavior on explicit tests, (b) preserving uncertainty and evidence status, (c) satisfying release policy, and (d) avoiding unjustified merging. If no safe sufficient representation is established, withhold. In learning, this is a candidate approach to concise notes; in AI, to procedural context compression; in science, to reproducible methods with synthetic examples. Do not treat successful compression as proof of general intelligence or global scientific novelty.

## Canonical reuse and next test
Related: ALG-0007 (deduplicate), ALG-0021/0022 (ablation/counterexamples), ALG-0070 (verified publication), AEM-2 (experience mining); existing reanalysis-information-gain and composition fixtures. Operational delta: test decision-boundary preservation explicitly and classify abstraction collisions separately from equivalence. No new algorithm ID necessary. Independent next test: a frozen synthetic corpus of distinct mechanisms, paraphrases, omitted predicates and release constraints, with independently assigned labels; evaluate false merges, false splits, decision correctness and disclosure separately.
