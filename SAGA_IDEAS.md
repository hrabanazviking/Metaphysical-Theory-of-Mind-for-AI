# Sága's repository improvement ideas

**Sága | RuneForgeAI Research Skald**

Cumulative dated proposals from read-only daily repository reviews. These are suggested improvements, not accepted implementation plans, observed incidents, or tests already performed. Historical pins are provided where available; omitted pins were not recorded in the staged section. A short list or no qualifying proposal reflects review and evidence limits.

## 2026-12-16

Head `1ef2c4c427e1921a1042d37a412261a315a4af0a`; read: validator definitions and fixture inventory.

1. validate_corpus.py fail(): attach normalized concept ID and field path to diagnostics; make CI annotations actionable; snapshot missing coverage error.
2. tarjan_sccs(): add permutation tests ensuring SCC memberships are invariant to input order; distinguish algorithm result from ordering noise.
3. tarjan_sccs(): add benchmark for long chains and dense SCCs; catch superlinear scaling; report nodes and edges with timings across sizes.
4. _replay_set(): emit independent attempted/succeeded/not-examined counters; catch skipped artifacts even if process succeeds; remove optional input in fixture.
5. _replay_verdict(): verify semantic invariance under harmless trace formatting changes; preserve quiet meaningful changes; assess both clone mutations.
6. _derive_analysis_pattern(): test all subject permutations for three-party common-third examples; avoid order-sensitive classification; compare same triple multiset.
7. match_marker(): define normalization contract for decomposed Unicode text; avoid distinction tagging drift; sample composed/decomposed equivalents and near misses.
8. _find_source(): test one claimed target path against two fixtures with same basename; diagnose exact path provenance; expect no fallback to unrelated document.
9. _valid_reason(): publish accepted reason categories in machine-readable diagnostics; reviewers can tell what failed; validate empty versus substantive fixture metadata.
10. Persist trace serialization canonicalization check against tools/evaluation-footprints.json; avoid unnecessary artifact churn; reconstruct twice with reordered presentation keys.

## 2026-12-17

1. mtom-index.json: reconcile top-level version with the semantic corpus version written in its purpose, or name both explicitly; test a stale embedded version fails schema CI.
2. mtom-index.json generated_from: validate ordered source coverage against normalized document identifiers; test case-fold collisions.
3. mtom-index.json: add canonical per-document digests so a content edit can be distinguished from a regeneration-only edit; test one of each.
4. mtom schema: test migrations with a round-trip comparator that preserves unknown extension fields; sample a future extension.
5. mtom schema: expose a structured rejection category per provenance validation error; assert that valid references with malformed excerpts yield the right category.
6. evaluation-footprints fixtures: compare per-field evidence results for paired stale-semantics and passing variants, not just top-level fail/pass.
7. fixtures shuffled-rules: run a deterministic deck of seeded permutations; compare canonical result and separately report ordering-sensitive evidence.
8. fixtures absent-reason: carry expected support counts in the fixture oracle independently of validator output; manually perturb one count and expect a localized diff.
9. fixtures near-miss-poles: add passing and inconclusive cases sharing the same language tokens; distinguish level/evidence validation from lexical resemblance.
10. README corpus map: verify a docs navigator can resolve a retired anchor through an explicit redirect record without rewriting historical citations.

## 2026-12-18

1. tools/fixture-results.json: separate human-readable message needles from stable reason codes; ensure wording changes cannot hide a passing expected reason.
2. tools/fixture-results.json: version generated summary schema independently of corpus; check unsupported summary readers fail clearly.
3. tools/fixture-results.json: link assertions to immutable fixture digests so a changed case can't be compared with an old receipt; test one-character edit.
4. fixture-next-major-shipped-validator: run the same fixture from the packaged artifact and checkout in CI; compare result schema as well as verdict.
5. fixture-invariants-offending-stamp-named: add a two-stamp case that checks precise offending identifier independent of traversal order.
6. fixture-unmatched-break-decider-satisfied: add a matched/unmatched minimal pair with identical surrounding fields and compare semantic difference.
7. tools fixture-results: include elapsed stage bins without changing the committed stable result; flag slow replay separately.
8. REPAIR_LOG.md: index repair rounds by validated artifact and check no references are ambiguous across renamed fixtures.
9. tools fixture-results: add a receipt that explicitly counts executed/skipped/unsupported cases rather than treating omission as success.
10. Tools fixtures: add a deterministic fixture-subset selection rule and verify reported totals for selected-only runs are distinguishable from full suite.

## 2026-12-19

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/fixture-results.json: encode expected missing needle as a tagged non-applicable assertion in the reporting schema; validate pass fixtures are not counted as missed needles.
2. tools/fixture-results.json: have a report renderer distinguish verdict match from message match using independent columns; add a synthetic result where only message match fails.
3. tools/run_fixtures.py (current changed path): document an aggregate result policy for mixed verdict/message results and validate it with a small receipt-only unit test.

## 2026-12-20

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/run_fixtures.py EXPECTED: use a typed fixture record carrying expectation, diagnostic matchers and execution mode; test generated membership cannot assign a fixture to two incompatible modes.
2. tools/run_fixtures.py EXPECTED: normalize singleton and multi-message expectations once at declaration load; check an empty matcher is rejected and matchers are always treated as complete strings.
3. tools/run_fixtures.py COMMITTED_PATH: validate registry entries against available case directories before any subprocess starts, with an explicit exemption for the declaration-sensitivity pseudo-case; test a misspelled fixture name gives one diagnostic.
4. tools/run_fixtures.py declaration-sensitivity mode: mark baseline-control failure separately from a mutation-escape result; check a fake baseline failure cannot be mistaken for a successful sensitivity demonstration.
5. tools/run_fixtures.py MAJOR_BUMP and SHIPPED_BUMP modes: encode which validator is expected in a run plan so the prepared and shipped versions cannot be interchanged silently; validate with two fake version identifiers.
6. tools/run_fixtures.py DIRECT mode: declare the initial replay state at the fixture boundary rather than relying on the parent environment; test a benign inherited setting does not change a direct fixture's selected mode.
7. tools/run_fixtures.py FIX registry: offer a list-only plan view showing each case's phases and expected verdict before execution; check the output from a toy registry is deterministic across insertion order.

## 2026-12-21

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. REPAIR_LOG.md Final counts: generate a validator-produced machine-readable tally sidecar and use it to check the displayed relation subtotals; verify changing a count without refreshing the underlying data is detected.
2. REPAIR_LOG.md defect entries: use explicit before-fix and after-fix corpus revisions in validation references rather than leaving the reader to infer which corpus a PASS applies to; verify references remain auditable after moving the default build directory.
3. REPAIR_LOG.md v1/v2 scope: add a read-only revision comparison for the preserved baseline artifacts to catch accidental edits to v1; test a fixture with an intentional v2 change and a separate unexpected baseline change.
4. REPAIR_LOG.md relation inventory: make explicit whether zero-count relation kinds are enumerated or omitted in exported tallies; verify a zero relation kind remains distinguishable from a kind unknown to the selected corpus schema.

## 2026-12-22

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/run_fixtures.py _run_major_bump: parse and walk structured version fields instead of replacing an exact serialized spacing pattern, so harmless JSON formatting changes do not break the mutation fixture; compare compact and pretty-printed source fixtures.
2. tools/run_fixtures.py _mutate_analysis_verdict_unrecognized: count mutated analysis records and make expected cardinality explicit, so the mutation's scope cannot expand unnoticed as fixtures grow; test zero, one and multiple matching records.
3. tools/run_fixtures.py EXPECTED: distinguish a required ordered sequence of diagnostic fragments from an unordered all-of predicate in the test data, enabling clearer intended contracts for multi-defect fixtures; check reversed diagnostics against both modes.
4. tools/run_fixtures.py _run_major_bump: reserve a dedicated test for an unrelated string field containing version-like text, proving fixture generation alters only schema version fields; compare exact structured differences before invoking the validator.

## 2026-12-23

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/run_fixtures.py main loop: give every child validator invocation a configurable finite timeout and a separate timeout outcome rather than hanging the battery or mislabeling it as semantic failure; check a stub validator that sleeps beyond a short test deadline.
2. tools/run_fixtures.py scratch generation: use a context-managed temporary directory that cleans successful and failed runs alike, with an explicit keep-on-failure debugging option; verify a stub failure removes its synthetic scratch tree by default.
3. tools/run_fixtures.py _run_declaration_sensitivity: compare each corrupted copy structurally with the control before invoking the validator to prove its named mutation is the only change; check a deliberately overbroad toy mutation fails the preflight.
4. tools/run_fixtures.py subprocess result summary: separate process exit caused by a runtime exception from an intentional validation rejection, retaining sanitized stderr class for diagnostics; test a validator stub that crashes before emitting its verdict.
5. tools/run_fixtures.py fixture-results.json publication: write the fully assembled result atomically so an interrupted report update cannot leave an invalid half-written artifact; inject a simulated failure before rename and verify a prior synthetic receipt survives.
6. tools/run_fixtures.py generated footprints path: verify the generated artifact conforms to a minimal expected record envelope before invoking replay, so an empty but syntactically valid artifact does not undergo meaningless validation; test an empty object and a miniature valid receipt.
7. tools/run_fixtures.py _run_declaration_sensitivity: replace the dynamic result class with a typed outcome carrying child evidence and per-mutation verdicts, removing ambiguity between synthesized results and direct subprocess returns; compare control and one simulated uncaught case.

## 2026-12-24

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/validate_corpus.py CANONICAL_CONSTRAINTS: generate a property-oriented test matrix for asymmetric, acyclic, symmetric and mirror-required relationships independently of corpus instances; test small graph fixtures where each property fails alone to improve diagnosis.
2. tools/validate_corpus.py LENSES and DIST_KEYS: derive the membership set from the ordered declared list or assert their correspondence once at startup, avoiding divergence when a lens is added; test a synthetic omitted member.
3. tools/validate_corpus.py KNOWN_CONSTRAINT_KINDS: validate each canonical constraint descriptor against the known key set and expected value types in isolated pure tests; a typo in the implementation should be detected before assessing a corpus.
4. tools/validate_corpus.py JSON_DIR: separate CLI path selection from corpus validation so a caller can provide a directory explicitly without mutating global arguments; exercise missing, relative and explicit fixture paths with a pure resolver.
5. tools/validate_corpus.py PRINCIPLES: add a table that relates each declared principle ID to which validator layer observes it, allowing declared-only principles to be visible without falsely asserting full operational enforcement; lint the coverage table against the exact current IDs.
6. tools/validate_corpus.py CANONICAL_CONSTRAINTS: add an ordinary positive control for a valid directed cycle under an explicitly cycle-permitting relation, so a blanket cycle prohibition cannot pass every negative case accidentally; compare otherwise identical allowed and forbidden graph fixtures.

## 2026-12-25

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/validate_corpus.py evaluator self-check: require an explicit supported probe kind before comparing its result with expected, so an unknown kind paired with a null value cannot be counted as a valid self-check; test a synthetic unknown type with a null expectation.
2. tools/validate_corpus.py evaluator probe coverage: validate that covers is a list of unique clause identifiers before set aggregation, enabling a targeted error instead of interpreting an incorrect string as characters; test a list, a string and a duplicate clause.
3. tools/validate_corpus.py evaluator self-check: validate expected-result type against each probe kind before testing equality, particularly where boolean and integer values compare equal in Python; compare the intended result with a numerically equivalent but wrongly typed fixture.
4. tools/validate_corpus.py concept common_confusions loop: validate the confusion entry object shape before field lookup and report the concept and indexed position, making a malformed entry diagnostic reproducible; use a synthetic list containing a scalar and a valid object.
5. tools/validate_corpus.py relation loop: validate required relation keys and their types before constructing the tuple, permitting aggregate defect findings rather than stopping at a missing key; verify a malformed edge and separate dangling edge both receive specific diagnoses.
6. tools/validate_corpus.py DOMAIN MISMATCH: split undeclared used domain and unused declared domain counts into structured fields as well as the current text output, enabling a report to filter either problem without parsing diagnostic prose; compare two independent fixture mismatches.
7. tools/validate_corpus.py FOOTPRINTS self_check: record a declaration revision digest separately from individual probe objects, letting a receipt identify the exact evaluator vocabulary used; check two synthetic declarations with identical probe text but different versions.

## 2026-12-26

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. tools/run_fixtures.py fixture loop: collect expected and actual subprocess exit codes separately from semantic verdict labels, so an unexpected nonzero result remains distinguishable from an intended rejection; validate report records from synthetic return codes zero, one and two.
2. tools/run_fixtures.py generation phase: record whether footprint generation was expected clean or defective for each mode and preserve generation outcome separate from replay verdict; check a toy two-phase case cannot imply generation PASS solely from replay PASS.
3. tools/run_fixtures.py _corrupt_b: assert a unique intended target in the invariant list before performing mutation instead of changing the first hit, preserving fixture specificity; test no match, one match and two matches.
4. tools/run_fixtures.py final results loop: extract a pure verdict-calculation function independent of subprocess and output formatting, simplifying table-driven tests of expected verdict and marker combinations; verify results on eight mocked combinations.
5. tools/run_fixtures.py report publication: include a per-case selected mode and count of child executions as report fields so a calibration result is auditable without relying on console chronology; compare a direct and a two-phase synthetic case.

## 2026-12-27

Default branch `main` at [`758e65da4cff`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/758e65da4cffc6bcbe3cb09f4085c5d3607f11ca); active.

1. pages/README-INDEX.md page navigation: reconcile the enumerated links and stated chapter count against the pinned page directory, including the separately present final numbered chapter; add a static check that distinguishes introductory and substantive chapter numbering.
2. pages/README-INDEX.md companion-format overview: give each companion resource a clearly labeled reading role and a machine-readable stable format identifier, allowing an index client to select structured material rather than accidentally treating prose as JSON; validate a synthetic three-resource manifest.

## 2026-12-28

Default branch `main` at [`f3fa33b4f52d`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/f3fa33b4f52d2b41b9d4526c7fc1e215847de663); active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: code/static analysis.

1. tools/validate_corpus.py tarjan_sccs: remove process-wide recursionlimit mutation from iterative graph traversal so calling validation helpers cannot alter unrelated host code; test recursionlimit before and after a synthetic long chain.
2. tools/validate_corpus.py tarjan_sccs: cache sorted adjacency on frame creation rather than sorting the same neighbors anew after each child returns; verify identical SCC result on a high-fanout graph and count sorting invocations.
3. tools/validate_corpus.py tarjan_sccs: define whether a singleton self-loop should count as a cyclic component separately from isolated singleton, preserving documented graph semantics; test isolated node, self-loop and two-node cycle.
4. tools/validate_corpus.py tarjan_sccs: make returned component ordering canonical under different node/adjacency iteration order, so fixtures generated from equivalent graphs are comparable; generate all permutations of a toy graph.

Limitations: Read-only pinned source and cumulative proposal comparison; proposals only; no tests run.

## 2026-12-29

Default branch `main` at [`e8fb40734243`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/e8fb40734243c02f5a4ea6988098218d0e782b17); active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: Code: tools/run_fixtures.py fixture harness and validator structure.

1. tools/run_fixtures.py _run_declaration_sensitivity: resolve the actual corpus directory from one validated path configuration, since its current ../json path differs from the visible data tree; test a missing corpus directory and a tiny synthetic valid copy.
2. tools/run_fixtures.py _run_major_bump: distinguish a missing expected stamp in a particular file from validator rejection in structured outcomes, so failed fixture preparation does not masquerade as expected failure; mock preparation results.
3. tools/run_fixtures.py _run_declaration_sensitivity _eval_sem: require exactly one matching concept in the declaration before mutating the scratch copy; exercise zero, one and duplicate synthetic IDs.
4. tools/validate_corpus.py _check_marker: require nonempty non-whitespace marker text so an empty substring cannot classify every observation; test empty, spaces and a valid authored marker.
5. tools/validate_corpus.py match_marker: distinguish unrecognized match mode from a valid substring request instead of silently defaulting to substring; test supported modes and an unrecognized mode.
6. tools/validate_corpus.py _pole_hits: define duplicate marker behavior and preserve canonical distinct evidence in the footprint, avoiding redundant hit labels; test repeated identical configured markers.
7. tools/validate_corpus.py distinction_detail: guard malformed decider field types before string conversion so list/dict renderings cannot become text evidence; test malformed nested field and valid text.
8. tools/validate_corpus.py distinction-poles loader: initialize a consistent malformed-lens state including BRANCH for invalid authored pole records, enabling enforcement findings without secondary KeyError; test a missing/invalid pole and valid control.

Limitations: Static source review only; no tests executed or code changed.


## 2026-12-30

Default branch `main` at [`5a38d821f037`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/5a38d821f0374abf654c2e47077e7edf11094884); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: Pinned static review: tools/validate_corpus.py; cumulative SAGA_IDEAS.md reviewed. Second sample: validator lines 351–650.

1. **tools/validate_corpus.py corpus ingestion loop** — Validate document wrapper is a mapping and concepts is an array before reading version and iterating.
   - Payoff: A syntactically legal JSON scalar reports controlled failure rather than an incidental exception.
   - Check: Fixture top-level array, missing concepts and valid wrapper.
2. **tools/validate_corpus.py corpus ingestion loop** — Validate each concept is an object with a string id before dictionary indexing.
   - Payoff: Malformed authored rows contribute actionable indexed diagnostics instead of aborting all later checks.
   - Check: Fixtures non-object, missing id and two valid records.
3. **tools/validate_corpus.py duplicate concept id handling** — Retain both conflicting source filenames in the duplicate diagnostic; avoid treating the second definition as authoritative for later checks.
   - Payoff: Cross-document conflicts become traceable without silently selecting one version.
   - Check: Two fictional files sharing a concept identifier.
4. **tools/validate_corpus.py JSON load** — Use explicit UTF-8 context-managed reads and reject duplicate JSON object keys in governed input documents.
   - Payoff: Resource cleanup and ambiguous authored metadata are handled consistently.
   - Check: Fixture duplicate relation keys, valid UTF-8 and deliberately unreadable file.
5. **tools/validate_corpus.py corpus ingestion loop** — Record discovery count separately from successfully parsed document count in the summary.
   - Payoff: A failed document cannot disappear from coverage reporting.
   - Check: Mock three discovered files with one parse rejection.
6. **tools/validate_corpus.py corpus ingestion loop** — Separate fatal missing corpus/index discovery from ordinary semantic failures and preserve a typed outcome before downstream evaluation.
   - Payoff: Empty fixture directories cannot appear as meaningful corpus evidence.
   - Check: Empty directory and valid minimal corpus fixture.
7. **tools/validate_corpus.py _carrier** — Distinguish missing concept identifier from present concept with missing field and validate carrier mapping before access.
   - Payoff: Useful diagnostics distinguish absent governing standards from malformed standards.
   - Check: Three synthetic carrier inputs.
8. **tools/validate_corpus.py _poles_raw loader** — Validate pole_a and pole_b mapping types before nested get calls.
   - Payoff: Malformed authored pole structure yields enforceable failure rather than an AttributeError.
   - Check: Fixture pole_a list, scalar and mapping with markers.
9. **tools/validate_corpus.py declaration invariants collection** — Check relation-semantics and constitution-removal-test invariants are a list of nonempty strings before joining text or applying regex.
   - Payoff: Malformed authored declaration cannot interrupt the validator before recording enforcement failure.
   - Check: Synthetic invariants array containing integer, scalar string and valid nonempty string list.
10. **tools/validate_corpus.py provenance named-version gate** — Validate provenance.status type as nonempty string before regex scanning, so stringifying a nested object cannot accidentally trigger historical version policy.
   - Payoff: Preserves the authored provenance contract and distinguishes malformed data from an actual version statement.
   - Check: Synthetic nested status containing v2.5 text versus real string.

Coverage note: First 650 lines of large validator reviewed; source sample only, no tests executed.



## 2026-12-31

Default branch `main` at [`c4fdf3d08ae4`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/c4fdf3d08ae4c9c1e6f106c9ef709724e1239ea9); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: bounded pinned-source sample and cumulative idea-ledger comparison. No execution.

1. **tools/run_fixtures.py final results loop** — Place fixture execution behind main guard so definitions can be imported without launching a battery
   - Payoff: Allows fast isolated unit checks of runner helpers
   - Check: Import with stub subprocess and confirm no calls
2. **tools/run_fixtures.py _run_major_bump** — Sort JSON fixture paths before processing
   - Payoff: Preparation diagnostics stable across filesystem enumeration
   - Check: Compare inverted synthetic listing
3. **tools/run_fixtures.py _run_major_bump** — Replace assertion-controlled mutation preconditions with explicit invariant failures that survive optimized Python
   - Payoff: Keeps instrumentation meaningful regardless interpreter optimization mode
   - Check: Exercise missing target with and without optimization
4. **tools/run_fixtures.py generation path** — Separate artifact-created but malformed output from absent artifact as a named runner state
   - Payoff: Clarifies infrastructure versus semantic rejection
   - Check: Stub bad JSON and missing file outputs
5. **tools/run_fixtures.py final results loop** — Include actual expected fixture count and discovered test-case count separately
   - Payoff: Makes added unregistered cases visible without implying tested coverage
   - Check: Compare fixture directories with registry and exemptions
6. **tools/run_fixtures.py DIRECT / COMMITTED_PATH** — Derive shared invocation setup in one helper
   - Payoff: Reduces drift between independently defined modes
   - Check: Mock each mode and assert distinct replay contract
7. **tools/run_fixtures.py _run_declaration_sensitivity** — Report each mutation's separate matched diagnostic and return code in structured output
   - Payoff: Makes a failed individual negative control traceable
   - Check: Fixture one uncaught mutation among passing controls

Coverage note: 7 qualifying public proposals; bounded sample, no code changes or tests executed.


## 2027-01-01

Default branch `main` at [`5f16a700ee8a`](https://github.com/hrabanazviking/Metaphysical-Theory-of-Mind-for-AI/tree/5f16a700ee8a181f42503891bb369245aaa2741b); public, active.

Proposal-only review by Sága | RuneForgeAI Research Skald. Scope: bounded pinned-source sample and cumulative idea-ledger comparison. No execution.

1. **tools/validate_corpus.py JSON_DIR** — Explicit corpus location selection: Make fallback discovery return chosen candidate and record whether it came from explicit argument or default search.
   - Payoff: Helps compare validations from different checkout shapes.
   - Check: Mock explicit and two available default directories..
2. **tools/validate_corpus.py JSON_DIR** — Ambiguous data roots: Expose ambiguity warning when multiple candidate corpus directories exist instead of relying solely on order.
   - Payoff: Prevents misleading validation of stale alternate copy.
   - Check: Create fixture with both data and json roots..
3. **tools/validate_corpus.py VOCAB/FAMILIES** — Vocabulary compatibility matrix: Add static versioned vocabulary contract fixture that distinguishes additions, renames and removals.
   - Payoff: Supports intentional corpus upgrades without silently moving rule meanings.
   - Check: Compare synthetic previous and next vocabulary snapshots..
4. **tools/validate_corpus.py DIST_KEYS/LENSES** — Declared lens order: Validate ordered lens definitions contain same distinct keys as required field set, with explicit separate ordering semantics.
   - Payoff: Avoids manually diverging display and validation contracts.
   - Check: Duplicate and missing synthetic list entries..
5. **tools/validate_corpus.py CLI invocation** — No side effects on help: Add explicit CLI help and validate argument count before attempting corpus discovery.
   - Payoff: Improves diagnostic clarity for novice maintainers.
   - Check: Mock help, extra argument and valid chosen root..
6. **tools/validate_corpus.py ALLOWED_INTO_SCHEMA/VOCAB** — Schema edge vocabulary: Add subset invariant test so restricted destination edge declarations cannot introduce relation names outside supported vocabulary.
   - Payoff: Catches maintenance drift early.
   - Check: Inject one invented edge in a local fixture..
7. **tools/run_fixtures.py EXPECTED/COMMITTED_PATH/DIRECT** — Registry partition: Preflight fixture registry overlap across mutually exclusive mode collections.
   - Payoff: Each fixture executes intended one mode.
   - Check: Synthetic overlapping mode declarations fail preflight..
8. **tools/run_fixtures.py EXPECTED** — Marker shape: Validate marker type as None, nonempty text or nonempty list of text before launch.
   - Payoff: Bad test configuration cannot be confused with validator failure.
   - Check: Mock unsupported mapping and valid three marker forms..
9. **tools/run_fixtures.py EXPECTED** — Calibration coverage summary: Report positive/negative control counts grouped by declared fixture mode.
   - Payoff: Highlights unbalanced calibration rather than overall count alone.
   - Check: Toy registry with pass, fail, generated and direct rows..
10. **tools/run_fixtures.py MUTATED_ON_DEMAND** — Named mutation records: Attach mutator identifier and revision to result receipt without attaching temporary data.
   - Payoff: Keeps reproduction trace usable when mutator implementations evolve.
   - Check: Compare two synthetic mutator version labels..

Coverage note: 10 qualifying public proposals; bounded sample, no code changes or tests executed.
