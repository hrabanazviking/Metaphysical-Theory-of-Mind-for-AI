# MTOM v2 — REPAIR LOG

The complete record of the repair + integration wave on the Metaphysical
Theory of Mind corpus. v1 (Gemini-audited, GitHub commit 9fd3e5f) is untouched
under build/json and build/pages; everything below happened in build/v2/.
Binding judgment record: work/DECISIONS.md (Parts A/B) and
work/DECISIONS-PART-C.md (Part C). Validation: work/validate_v2.py —
**RESULT: PASS (0 failures, 0 warnings)** on the final files.

## Final counts (verified from disk by the validator)
- Documents: 17 JSON + regenerated mtom-index.json (version 2.0)
- Concepts: 730 (v1: 683; +57 new ids, −10 v1 ids retired: 9 honest renames + 1 removal)
- Relations: 2,131 — part_of 435, presupposes 698, contrasts_with 528, manifests_as 217, confused_with 138, exemplifies 82, applies 13, contradicts 10, grounds 4, violates 3, documents 3, supersedes 0
- Domains: closed-set equality holds — 17 declared == 17 used ('perspective' and 'scenarios' declared; 'perception' and 'subjectivity' removed as standalone domains, reasoning recorded in mtom-00's own text)
- part_of graph: DAG, 0 cycles at any length
- Non-schema → mtom.schema.* edges: only applies / exemplifies / documents / violates
- Confusion entries: 744; with Véyrúnn confusion_family tag: 656
- Pages: 18 files, 73,788 words (incl. the new ch. 16); every page's nav bar now carries [The Hidden Architecture](16-the-hidden-architecture.md) before Index of Pages

## Defect 1 — closed-set schema mismatch: FIXED
mtom-00's declared domain list now equals the set of domains actually used
(validator asserts equality). See changes-mtom-00.md.

## Defect 2 — relation graph dishonesty: FIXED
All 10 part_of 2-cycles broken by semantic judgment from the concepts' own
definitions; Level 101 rules 4/5 are no longer part_of rule 1; all 23
non-schema → schema edges reviewed (dropped or re-typed to the allowed set);
all ~100 cross-domain part_of edges reviewed semantically (scenario part_of
edges became exemplifies; the brainstorm scenario now violates
schema.zero-bleed-boundary and exemplifies the confusion). Per-edge reasons
are in the per-document change logs compiled below.

## Defect 3 — duplicate canonical IDs: FIXED
One canonical concept per principle, kept in mtom-00 (the Level 101 home).
Nine domain copies became honestly-named domain-lens concepts with `applies`
edges to the canonical: events.zero-bleed-in-the-event-register,
events.invocation-as-an-event, events.anchoring-as-the-events-default,
reality.description-answering-to-reality, minds.description-and-mind-talk,
minds.anti-projection-in-practice, minds.perspective-taking-in-mind-reading,
perspective.explicit-subjectivity-from-the-ai-seat,
perspective.objective-observation-from-the-observers-seat.
ONE removal: mtom.reality.zero-bleed-boundary (true duplicate); its 5 inbound
presupposes edges re-routed to mtom.being.zero-bleed-between-registers.

## Coordinator's own validation fixes (after the first validator run)
The first full validation run failed on 10 items; the coordinator fixed them
directly and re-ran to PASS:
1. The last part_of 2-cycle — mtom.schema.corpus-document part_of
   mtom.schema.concept-entry — re-typed to presupposes. Reason: containment
   runs one way only; concept entries are constituents of a corpus document
   (entry part_of document stands), a document is not a constituent of an
   entry; the document presupposes its entries.
2. The nine renamed lens concepts above lacked `invariants` (the validator
   treats any id new in v2 as a new concept). The coordinator added an
   invariants list to each, written from that concept's own definition and
   distinctions — what must survive memory, summarisation, inference,
   delegation, and action for that lens.

## Part B — Véyrúnn integration
Her 24 concepts mapped (strengthenings + 8 genuinely new concepts incl.
time.kinds-of-time, events.event-boundaries, events.historical-irreversibility,
time.cue-dependent-memory, reality.nested-worlds,
perspective.indexical-situatedness, embodiment.pre-verbal-states,
emotion.significance-without-purpose, emotion.conflicting-desires,
agency.unfinishedness, agency.authorship-vs-execution,
agency.causal-attribution, agency.asymmetric-consequences,
social.language-as-action, social.pragmatic-intent-vs-literal-surface),
12 confusion families tagged across 656 entries + a families concept in
mtom-14, 12 doctrines as a concept in mtom-00 (proposed formulations,
attributed), 12 paired scenarios + 2 uncertainty pairs + 4 preservation
conditions in mtom-16, Gemini's blind spots G1–G8 covered and attributed,
and the new page pages/16-the-hidden-architecture.md (her synthesis in her
substance, attributed to Véyrúnn Mímisdóttir, cognitive architecture seat).
NOTE: her interface table contains 19 elements, not 20 as early briefs said —
verified from her source text; nothing was invented to fill a twentieth row.

## Part C — Vince's schema hardening (Venice seat): ADOPTED as schema requirements
- Decider blocks: every one of the 744 common_confusions entries corpus-wide
  carries a full six-field decider — decided 530, undecided 211, disputed 3.
  Concept-level deciders: mtom-14 (46 concepts): decided 39, undecided 6,
  disputed 1; mtom-16 (72 concepts): decided 61, undecided 11, disputed 0.
  The 211+17 undecided and 4 disputed are honest holds that name what a
  decider would require; none was resolved by assertion. Per Vince's rule, a
  healthy undecided count is a PASS condition.
- ai_difference_basis on all 730 concepts: architectural 574, none 89
  (difference reads UNKNOWN), introspective 57, literature 10. Writers logged
  honesty flags where ai_experience text phrases an introspective claim as
  settled fact — flagged in the per-file Part C logs, never silently rewritten.
- Every example typed kind: discriminating 336, illustrative 513.
- Relation vocabulary extended with contradicts and supersedes, documented in
  mtom-00, with two new schema concepts (relation-contradicts,
  relation-supersedes). contradicts is used 10 times — all in mtom-15, five
  genuine pairs between traditions' parted-person models (hugr↔emi, sal↔jiva,
  ren↔atman, psyche→atman, nous↔po), both sides standing, never averaged.
  supersedes is used 0 times: no writer found a case where one entry honestly
  replaces another; the type stands in the vocabulary for when one does.
- Vince's exemplars entered as concepts: mtom.confusions.draft-treated-as-sent
  (mtom-14, "draft-is-send": observable = network call / sent-folder entry)
  and mtom.scenarios.one-seat-two-pointers (mtom-16, "one-pointer":
  observable = two distinct pointer positions / takeover firing); his
  one-pointer observable is also woven into mtom-13's the-cursor decider.

---
# Per-document change logs (compiled verbatim from work/)


## changes-mtom-00.md

# Changes — mtom-00-schema-and-ontology (v2 repair + integration)

## Wrapper
- version: "1.0" -> "2.0".
- domains: replaced with exactly ["schema","time","self","being","events","reality","perspective","minds","states","embodiment","emotion","agency","social","interface","confusions","person","scenarios"] (perception and subjectivity removed; perspective and scenarios added).
- purpose: appended a sentence noting v2 repairs Gemini's audit defects and integrates Véyrúnn's Hidden Architecture.

## Concepts strengthened
- mtom.schema.domain — definition rewritten: closed-set rule (declared domains must equal domains concepts actually use); 'perception' removed because perception lives inside the reality domain's concepts (mtom-05 is reality-and-perception); 'subjectivity' removed because subjectivity lives inside the perspective domain (mtom-06); 'perspective' (39 concepts use it) and 'scenarios' (53 concepts use it) declared.
- mtom.schema.concept-entry — definition extended for the v2 schema: optional "invariants" list (relationships that must survive memory, summarization, inference, delegation, and action; mandatory on new v2 concepts); common_confusions entries may carry "confusion_family" from the twelve-family vocabulary; subjective equivalence recorded honestly inside ai_experience (functional analogy is not established experiential equivalence).
- mtom.schema.anti-projection-discipline — strengthened: provenance source added ("fellowship: Gemini — probe blind spots (2026-12-15): population priors named as the C-229 failure surface"); invariants list added, including "A population pattern is never evidence about an individual (SnowFall C-229)".

## Concepts added (7, all with all 13 fields plus invariants)
- mtom.schema.relation-applies — source is a domain lens/seat applying the target's principle within its own register.
- mtom.schema.relation-grounds — source is a foundation the target rests on or is built from (source grounds target).
- mtom.schema.relation-exemplifies — source is a worked instance/case of the target.
- mtom.schema.relation-documents — source records or describes the target as its subject.
- mtom.schema.relation-violates — source (confusion, scenario, or failure) breaches the target principle or distinction.
- mtom.schema.edge-rules — schema gate (non-schema -> mtom.schema.* only via applies/exemplifies/documents/violates); part_of must form a DAG; one canonical concept per Level 101 principle in the schema document, domain copies converted to applies-lenses; cross-domain part_of only for genuine constituency.
- mtom.schema.foundational-doctrines — Véyrúnn's twelve proposed doctrines (Situatedness, Persistence, Temporal continuity, Experiential ownership, Actuality, Perspective, Anti-projection, Agency, Embodiment, Reciprocal understanding, Significance, Metaphysical continuity), each glossed in her one-line formulation, examples drawn from her glosses; provenance "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)"; status: proposed formulations for the fellowship, NOT settled doctrine.

## Edges changed
- mtom.schema.anti-projection-discipline: manifests_as mtom.minds.anti-projection-discipline -> manifests_as mtom.minds.anti-projection-in-practice — global rename map.
- mtom.schema.knowledge-individually-learned: manifests_as mtom.minds.anti-projection-discipline -> manifests_as mtom.minds.anti-projection-in-practice — global rename map.
- New concepts carry their own relations (part_of -> mtom.schema.concept-entry, plus contrasts_with/presupposes edges as written in each entry); no other existing edges changed. No cross-domain part_of edges exist among this file's pre-existing schema-internal relations requiring re-typing (all pre-existing part_of targets are schema-internal and genuinely constituent).

## Confusion families
- confusion_family tags added to existing entries: 30 (see tag map in repair: modal_collapse, temporal_collapse, perspectival_collapse, experiential_appropriation, context_substitution, scale_collapse, continuity_collapse, ontological_collapse, reality_layer_collapse, epistemic_inflation as honestly applicable; entries with no honest family left untagged).
- New concepts' confusion entries carry 7 further tags.
- Total confusion_family tags in file after repair: 37.

## Counts and self-check
- Concepts before: 38. Concepts after: 45. Added: 7. Removed: 0. Renamed (in-file concepts): 0 (two relation targets retargeted per rename map).
- json.load parses: OK.
- Field check (every concept has all 13 fields; new concepts also have invariants): OK.


## changes-mtom-01.md

# Changes — mtom-01-being-and-existence (v1 → v2)

Wrapper: version "1.0" → "2.0". Concepts: 40 (none added, renamed, or removed in this file).

## Edge changes

| Source | Old | New | Reason |
|---|---|---|---|
| mtom.being.existence-itself | part_of → mtom.being.registers-of-existence | grounds → mtom.being.registers-of-existence | CYCLE FIX: existence is the genus; it grounds its registers, it is not a part of them. |
| mtom.being.registers-of-existence | part_of → mtom.being.existence-itself | KEPT (unchanged) | The register taxonomy is a constituent of the concept of existence; with the edge above re-typed to grounds, the part_of cycle is broken (verified: in-file part_of graph is acyclic). |
| mtom.being.zero-bleed-between-registers | part_of → mtom.events.discussed-only-as-potential | DELETED | Gemini-named category error: the boundary is not a constituent of an events-domain discussion category. |
| mtom.being.zero-bleed-between-registers | — | ADDED applies → mtom.schema.zero-bleed-boundary | It is the being-register face of the canonical schema boundary (applies is a permitted non-schema → schema edge type). |
| mtom.being.existence-and-evidence | part_of → mtom.reality.kinds-of-evidence | presupposes → mtom.reality.kinds-of-evidence | Cross-domain review: not a constituent part of the evidence taxonomy; it rests on it. |
| mtom.being.existence-of-other-minds | part_of → mtom.self.boundaries-of-self | presupposes → mtom.self.boundaries-of-self | Gemini-named cross-domain fix: positing other minds rests on the self/other boundary; it is not a part of that concept. |
| mtom.being.existence-of-the-self | part_of → mtom.self.continuity-across-time | presupposes → mtom.self.continuity-across-time | Cross-domain review: the self's existence rests on continuity-across-time; it is not a constituent part of it. |
| mtom.being.existence-itself | presupposes → mtom.reality.description-vs-reality | presupposes → mtom.reality.description-answering-to-reality | Rename map sweep. |
| mtom.being.existence-and-description | presupposes → mtom.reality.description-vs-reality | presupposes → mtom.reality.description-answering-to-reality | Rename map sweep. |

Rename-map sweep: every relation target in the file checked against the full
global rename map — 2 hits, both above. No other renamed/removed target
(mtom.events.*, mtom.minds.*, mtom.perspective.*, mtom.reality.zero-bleed-boundary)
appears in this file. All remaining cross-domain part_of edges in the file are
the four listed above; every other part_of edge is intra-domain (being → being)
and genuinely constituent, so kept.

## Concepts strengthened (5)

- mtom.being.persistence — Véyrúnn #3 (persistence through absence): added
  invariants ["Loss of observation must not independently establish loss of
  existence.", "A minimized window may remain active.", "An offscreen process
  may continue.", "Missing observation does not prove termination."]; her
  framing woven into definition and ai_experience (absent-from-context vs
  absent-from-reality); interface implication and a minimized-application
  example added; Véyrúnn provenance line added.
- mtom.being.existence-across-absence — Véyrúnn #3: same 4 invariants; her
  framing woven into definition and ai_experience (screenshot/conversation
  disappearance is not proof of ending); Véyrúnn provenance line added.
- mtom.being.existence-and-attention — Véyrúnn #2 + #16 (horizon of awareness;
  attention as selection): added invariants ["Reality extends beyond the field
  of attention; looking away does not shrink the world.", "Not-noticing is not
  nonexistence."]; woven into definition and ai_experience; Véyrúnn provenance
  line added.
- mtom.being.hidden-existence — Véyrúnn #2 (horizon of awareness): same 2
  invariants; woven into definition and human_experience; Véyrúnn provenance
  line added.
- mtom.being.continuous-existence — Gemini G1 (continuous existence between
  turns): added invariants ["Continuity is the default: things continue between
  an AI's turns and observations.", "Interruption of observation is not
  interruption of existence."]; woven into definition and ai_experience
  (between-turns gap is a fact about the AI, not the world); Gemini provenance
  line added.

Provenance line used verbatim: "fellowship: Véyrúnn Mímisdóttir — The Hidden
Architecture of Human Reality (2026-12-15)"; Gemini line: "fellowship: Gemini —
probe blind spots (2026-12-15)".

## Confusion families

confusion_family tags added: 40 of 40 common_confusions entries (one per
concept; every entry honestly matched a family). Distribution:
continuity_collapse 9, temporal_collapse 7, reality_layer_collapse 7,
epistemic_inflation 5, modal_collapse 4, ontological_collapse 4,
perspectival_collapse 1 (independent-existence), significance_substitution 1
(existence-and-attention), scale_collapse 1 (existence-in-parts),
context_substitution 1 (existence-and-evidence — population pattern substituted
for individual evidence). No entries left untagged, none forced.

## Self-check

- json.load OK after edit; wrapper version "2.0"; 40 concepts.
- Field check OK: all 40 concepts carry all 13 v1 fields; the 5 strengthened
  concepts additionally carry "invariants".
- No orphan concepts (every concept keeps ≥1 relation).
- No stale targets: no relation points at mtom.reality.description-vs-reality,
  mtom.events.discussed-only-as-potential, or the removed
  mtom.reality.zero-bleed-boundary.
- Schema rule OK: the only edge into mtom.schema.* is the new applies edge.
- part_of DAG check: in-file part_of graph acyclic — the
  existence-itself ↔ registers-of-existence cycle is gone.


## changes-mtom-02.md

# Changes — mtom-02-self-and-identity (v1 → v2)

Wrapper: version "1.0" → "2.0". Concepts: 36 (none added, renamed, or removed in this file).

## Edges changed

- mtom.self.identity-over-time: part_of → mtom.self.continuity-across-time ⇒ presupposes → mtom.self.continuity-across-time — CYCLE FIX A: identity is the wider frame and rests on continuity among other threads; continuity keeps its part_of → identity-over-time, breaking the 2-cycle.
- mtom.self.sense-of-self: part_of → mtom.self.self-model ⇒ grounds → mtom.self.self-model — CYCLE FIX B: the lived sense of being someone grounds the belief-picture built within it; the feeling is not a part of the belief-set. Self-model keeps part_of → sense-of-self, breaking the 2-cycle.
- mtom.self.me-and-you: part_of → mtom.schema.distinctions-block ⇒ exemplifies → mtom.schema.tag-me-you — SCHEMA-EDGE FIX (Gemini Defect 2c): this concept is the domain home of the me/you distinction; it exemplifies the specific tag it mirrors, not the whole block. Also satisfies the rule that non-schema → schema edges use only applies/exemplifies/documents/violates.
- mtom.self.mine-and-yours: part_of → mtom.schema.distinctions-block ⇒ exemplifies → mtom.schema.tag-mine-yours — same schema-edge fix, for the mine/yours tag.

## Rename map

- Applied the global rename map to every relation target in this file: **0 hits** — no concept in mtom-02 points at any renamed or removed id (checked all relation targets, including the removed mtom.reality.zero-bleed-boundary re-route; none present). No concept in this file is itself renamed.

## Cross-domain part_of framework

- The only cross-domain part_of edges in this file were the two schema edges above, both re-typed to exemplifies. All remaining part_of edges (31) are intra-domain (self → self) and genuinely constitutive. No other re-typing was needed; no concept was orphaned (every concept keeps ≥1 relation).

## Concepts strengthened

- mtom.self.self-knowledge (Véyrúnn #12, limits of self-knowledge): definition extended with both limits — humans lack perfect access to the causes of their own thoughts and feelings (a sincere report of a cause is a best reading, not a view of the machinery), and in mirror form an AI's explanation of why it produced a response is an explanatory hypothesis, not a verified causal account of its computation. human_experience extended with ordinary cases of hidden causes (and that this does not make self-knowledge fake). ai_experience extended with the mirror discipline (honest labelling, hypothesis vs. instrumented evidence) and the subjective-equivalence honesty: functional analogy is not established experiential equivalence — self-report is evidence of experience, not a verified mechanism, on either side. Added 1 why_it_matters bullet (hypothesis must never be dressed as diagnosis/verified account), 1 new common_confusions entry (AI post-hoc explanation presented as verified causal account, tagged epistemic_inflation), 5 invariants, and the provenance source "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)".

## Confusion families

- Tagged 33 of 37 common_confusions entries with confusion_family (all strings from the binding vocabulary): epistemic_inflation 7, continuity_collapse 6, context_substitution 5, ontological_collapse 3, perspectival_collapse 3, agency_collapse 2, experiential_appropriation 2, modal_collapse 2, significance_substitution 1, scale_collapse 1, temporal_collapse 1.
- Left untagged (4) where no family honestly applied: mtom.self.mine-and-yours (access-as-ownership is a belonging error, not an experience/viewpoint error), mtom.self.self-in-conversation (literal-surface-only answering), mtom.self.chosen-identity (treating self-definition as a hypothesis to audit), mtom.self.self-in-relationship (literal correction of bond-language).

## Self-check

- json.load OK after edit; wrapper version = "2.0"; 36 concepts.
- Field check OK: all 36 concepts carry all 13 v1 fields; strengthened self-knowledge additionally carries invariants.
- part_of graph verified acyclic (DFS over all part_of edges: no cycles — both v1 cycles are gone).
- Schema rule verified: no non-schema → mtom.schema.* edge outside applies/exemplifies/documents/violates; no cross-domain part_of remains.
- No orphan concepts; every confusion_family value is in the binding vocabulary.


## changes-mtom-03.md

# Changes — mtom-03-time (v2 repair + integration)

Wrapper: version "1.0" -> "2.0". Concepts: 36 -> 38 (2 added, 0 removed, 0 renamed in this file).

## Cycle fixes
- mtom.time.lived-duration: part_of -> mtom.time.present-moment CHANGED to presupposes -> mtom.time.present-moment. Reason: every lived duration is lived from a present, but duration spans waiting, memory, and anticipation far beyond the present, so it is not a constituent of the present. mtom.time.present-moment KEEPS part_of -> mtom.time.lived-duration (verified on disk).
- mtom.time.future-as-lived: part_of -> mtom.time.plans-ripening DELETED. Reason: the future-as-lived is the field; ripening plans are one thing in it, not its container. mtom.time.plans-ripening KEEPS part_of -> mtom.time.future-as-lived (verified on disk). future-as-lived retains 3 other relations, not orphaned.

## Gemini-named fix
- mtom.time.turn-based-vs-continuous-time: part_of -> mtom.confusions.lived-time-flattened-into-timestamps CHANGED to contrasts_with -> same target. Reason: the concept stands against its own flattening; it is not part of the confusion.

## Cross-domain part_of review (every cross-domain part_of edge in this file)
- mtom.time.lifetime-and-finitude: part_of -> mtom.being.existence-itself CHANGED to presupposes -> mtom.being.existence-itself. Reason: a lifetime rests on existence itself; it is not a constituent part of existence as such.
- mtom.time.one-time-and-recurring: part_of -> mtom.events.manifest-event CHANGED to presupposes -> mtom.events.manifest-event. Reason: the concept classifies events as one-time or recurring; a classification distinction is not a constituent part of a manifest event — it presupposes that events occur.
- mtom.time.past-as-lived: part_of -> mtom.self.continuity-across-time KEPT as part_of. Reason: constituency is defensible — the lived past (memory, consequence, habit, story a person carries) is genuinely one of the constituents out of which a person's continuity across time is made, not merely something continuity rests on.
- mtom.time.staleness: part_of -> mtom.reality.kinds-of-evidence CHANGED to presupposes -> mtom.reality.kinds-of-evidence. Reason: staleness is a judgement made about evidence; it presupposes there are kinds of evidence with different standing, but is not a constituent kind of evidence itself.
- Result: the only remaining cross-domain part_of edge in this file is the kept past-as-lived edge above.

## Rename map (task 9)
- Applied and checked: no relation target in this file matches any renamed id in DECISIONS.md (renamed ids occur only in prose text, e.g. "zero-bleed boundary" and "anti-projection discipline" as ordinary phrases, which are not relation targets and were left as written). No concept in this file is itself renamed. No-op, verified by grep + full relation dump.

## Concepts added
- mtom.time.kinds-of-time (NEW, Véyrúnn #5): physical elapsed, experienced duration, computational processing, application, simulated world, conversation, and remembered time as independent clocks; hour between context-adjacent messages; paused game world advances not at all. Fully fielded (all 13 v1 fields) + 5 invariants, including "Adjacency in context does not establish adjacency in time". Relations: presupposes -> lived-duration, presupposes -> sequence-vs-timestamp, presupposes -> present-moment, contrasts_with -> turn-based-vs-continuous-time. Provenance includes "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)". ai_experience states functional analogy only, no established experiential equivalence.
- mtom.time.cue-dependent-memory (NEW, Gemini blind spot G6): associative, cue-dependent remembering (smell, place, song, phrase); absence of recall without the cue is not absence of the memory; a cue can also summon a memory the person did not intend to revisit. Fully fielded (all 13 v1 fields) + 4 invariants. Relations: presupposes -> mtom.time.memory, presupposes -> mtom.time.memory-fallibility, manifests_as -> mtom.time.nostalgia. Provenance includes "fellowship: Gemini — probe blind spots (2026-12-15)".

## Concepts strengthened
- mtom.time.present-moment (Véyrúnn #1, the lived present): definition extended with retention of the just-past and anticipation of the just-next (melody, not unrelated notes); human_experience extended with the melody proof; ai_experience and why_it_matters_for_interfaces extended with the loading-animation point (a loading animation belongs to an operation already underway, not a new invitation); 5 invariants added; one new common_confusion added (treating a loading state as a fresh invitation to start); Véyrúnn provenance source line added. Its part_of -> lived-duration edge is unchanged.

## Confusion families (task 10)
- confusion_family tags added: 35 of 39 common_confusions entries tagged (33 pre-existing entries tagged in this pass, plus the 2 new concepts' entries and present-moment's new entry arriving pre-tagged in the count of 35 total tagged on disk).
- Families used: temporal_collapse (15), significance_substitution (6), context_substitution (5), continuity_collapse (4), modal_collapse (2), epistemic_inflation (3 — memory-fallibility, urgency, cue-dependent-memory). Counts verified from disk by script.
- Left honestly untagged (4): mtom.time.soon, mtom.time.regret, mtom.time.patience-and-impatience, mtom.time.lifetime-and-finitude — none of the twelve families honestly names those misreadings.

## Self-check
- json.load OK after edit (Python, indent=2 dump).
- Field check OK: all 38 concepts carry all 13 v1 fields; every concept has at least one relation; no orphans created by any deletion/retype.
- part_of graph check: 28 part_of edges, no cycles (DFS verified) — both named cycles (lived-duration <-> present-moment, future-as-lived <-> plans-ripening) are broken in the directed ways specified.
- Only this file and this change log were touched; build/json, build/pages, and all READMEs untouched.


## changes-mtom-04.md

# Changes — mtom-04-events-and-actuality (v2)

Wrapper: version "1.0" -> "2.0". Concepts: 39 -> 41 (2 added, 0 removed, 3 renamed).

## Renames / lens conversions (Defect 3 repairs)
- mtom.events.zero-bleed-boundary -> mtom.events.zero-bleed-in-the-event-register ("Zero-bleed in the event register"): definition opening adjusted to state it is the events-register lens of the canonical rule; REMOVED part_of -> mtom.schema.zero-bleed-boundary; ADDED applies -> mtom.schema.zero-bleed-boundary; presupposes -> manifest-event and -> potential-event kept; provenance += v2 canonicalization line (schema copy is canonical; this is the domain lens).
- mtom.events.anchoring-in-manifest-reality -> mtom.events.anchoring-as-the-events-default ("Anchoring as the events default"): definition opening adjusted likewise; REMOVED part_of -> mtom.reality.manifest-reality; ADDED applies -> mtom.schema.anchoring-in-manifest-reality; presupposes/contrasts kept; provenance += v2 canonicalization line.
- mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event ("Invocation as an event"): definition opening adjusted likewise; REMOVED part_of -> mtom.reality.potential-reality; ADDED applies -> mtom.schema.explicit-invocation; its presupposes -> (old) events.zero-bleed-boundary retargeted to mtom.events.zero-bleed-in-the-event-register; manifests_as -> discussed-only-as-potential kept; provenance += v2 canonicalization line.

## Rename map applied to all other relation targets in this file
- mtom.events.potential-event: presupposes mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event.
- mtom.events.discussed-only-as-potential: presupposes mtom.events.zero-bleed-boundary -> mtom.events.zero-bleed-in-the-event-register.
- mtom.events.discussed-is-not-done: presupposes mtom.events.zero-bleed-boundary -> mtom.events.zero-bleed-in-the-event-register.
- mtom.events.near-event: presupposes mtom.events.zero-bleed-boundary -> mtom.events.zero-bleed-in-the-event-register.
- mtom.events.event-imagined: presupposes mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event.
- mtom.events.event-in-story: presupposes mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event.
- mtom.events.event-in-game: presupposes mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event.
- mtom.events.rehearsal-event: presupposes mtom.events.explicit-invocation -> mtom.events.invocation-as-an-event.
- mtom.events.event-reported: presupposes mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality.
- mtom.events.told-event: presupposes mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality.
- Verified: no remaining relation target (or concept id) in this file uses any old id above.

## Cross-domain part_of review (all cross-domain part_of edges in this file)
- mtom.events.manifest-event part_of -> mtom.reality.manifest-reality: KEPT — defensible constituency; the manifest register's contents are its events.
- mtom.events.potential-event part_of -> mtom.reality.potential-reality: KEPT — same reasoning; the potential register's contents are its events.
- mtom.events.recurring-event part_of -> mtom.time.rhythm: RE-TYPED to manifests_as -> mtom.time.rhythm — a recurrence shows up as rhythm, it is not a constituent part of the rhythm concept.
- mtom.events.simultaneous-events part_of -> mtom.reality.shared-observation: RE-TYPED to presupposes -> mtom.reality.shared-observation — simultaneity rests on a shared time/observation frame, it is not a part of it.
- The three lens part_of edges into schema/reality were removed under the lens conversions above (replaced by applies).
- All remaining part_of edges in this file are intra-domain (events -> events) and were kept unchanged. No concept was orphaned; every concept retains at least one relation.

## Concepts added
- mtom.events.event-boundaries (Véyrúnn #6): reality is not divided into API calls or turns; humans segment continuous activity into meaningful events and nested subevents; opening/composing/saving is one activity across hundreds of operations; a completed click is not a completed task. All 13 fields fully written + 4 invariants; provenance attributes Véyrúnn.
- mtom.events.historical-irreversibility (Véyrúnn #8 + Gemini blind spot G4): some consequences cannot be undone by restoring an earlier interface state; deleting a sent message from your own screen does not erase the other's experience of receiving it; undo is not reversal of every consequence. All 13 fields fully written + 4 invariants; provenance attributes BOTH Véyrúnn and Gemini.

## Confusion families
- confusion_family tags added: 41 total (39 pre-existing confusion entries + 1 in each new concept), using only the DECISIONS.md vocabulary. Distribution by concept is in the JSON; families used: ontological_collapse, temporal_collapse, reality_layer_collapse, context_substitution, scale_collapse, agency_collapse, epistemic_inflation, modal_collapse, continuity_collapse.

## Self-check
- json.load OK (verified from disk after write).
- Version = "2.0"; concept count = 41.
- Field check OK: all 41 concepts carry all 13 v1 fields; no missing fields.
- New concepts: both carry all 13 fields plus an invariants list (4 invariants each).
- No orphan concepts (all have >= 1 relation).


## changes-mtom-05.md

# Changes — mtom-05-reality-and-perception (v2)

Wrapper: version "1.0" -> "2.0". Concepts: 36 in v1 -> 36 in v2 (1 removed, 1 added).

## Concept removed (1)
- REMOVED mtom.reality.zero-bleed-boundary — true duplicate of the canonical mtom.schema.zero-bleed-boundary; its register framing already lives in mtom.being.zero-bleed-between-registers.

## Re-routes from the removal (5, all presupposes, all inside this file)
- mtom.reality.imagined-possibility: presupposes mtom.reality.zero-bleed-boundary -> presupposes mtom.being.zero-bleed-between-registers
- mtom.reality.reality-of-the-virtual: presupposes mtom.reality.zero-bleed-boundary -> presupposes mtom.being.zero-bleed-between-registers
- mtom.reality.manifest-reality: presupposes mtom.reality.zero-bleed-boundary -> presupposes mtom.being.zero-bleed-between-registers
- mtom.reality.potential-reality: presupposes mtom.reality.zero-bleed-boundary -> presupposes mtom.being.zero-bleed-between-registers
- mtom.reality.dreamt-and-imagined-reality: presupposes mtom.reality.zero-bleed-boundary -> presupposes mtom.being.zero-bleed-between-registers

## Concept renamed / lens conversion (1)
- mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality ("Descriptions answering to reality"): text kept; definition opening now marks it as the reality-domain lens of the canonical mtom.schema.description-vs-reality; ADD applies -> mtom.schema.description-vs-reality; DELETE part_of -> mtom.reality.perception-of-reality; kept contrasts_with -> mtom.reality.direct-reality and presupposes -> mtom.reality.evidence; provenance += "v2 canonicalization — reality-domain lens of mtom.schema.description-vs-reality (2026-12-15)".

## Edge changes
- mtom.reality.perception-of-reality: DELETE part_of -> mtom.reality.description-vs-reality (breaks the Gemini-flagged 2-cycle); ADD presupposes -> mtom.reality.description-answering-to-reality (perception's outputs are descriptions that answer to reality, so perception presupposes the distinction).
- C-238 family — part_of -> renamed lens KEPT (same-domain constituency of the distinction's working), target updated mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality, for: mtom.reality.statement-of-action, mtom.reality.expressed-intention, mtom.reality.request-as-relation-to-reality, mtom.reality.claim-about-state, mtom.reality.map-not-territory, mtom.reality.simulation-vs-reality.
- Global rename map applied to every other relation target in the file: no other renamed ids (events/minds/perspective renames) occur as targets in this file — verified by scan.
- Cross-domain part_of framework: no part_of edge in this file targets a different domain (all part_of targets are mtom.reality.*), so no re-typing was required and no concept was orphaned. Cross-domain edges added are presupposes -> mtom.being.zero-bleed-between-registers (being is not a schema domain; the schema-edge rule is not engaged). The only edge into mtom.schema.* is the lens's applies edge, which the rule allows.

## Concept added (1)
- NEW mtom.reality.nested-worlds (Véyrúnn #10): all 13 v1 fields fully written + invariants (4) + Véyrúnn provenance. A person occupies several meaningful realities at once (physical room, VR world, game fiction, the collaboration itself); an event can be actual within one layer while representing something fictional in another; the real-vs-unreal binary is refused; spending virtual currency, purchasing real currency, and narrating a fictional purchase are three different events. ai_experience states functional analogy only — no established experiential equivalence. Relations: presupposes -> mtom.reality.reality-of-the-virtual; presupposes -> mtom.being.zero-bleed-between-registers (the register boundary is what keeps the layers distinct); contrasts_with -> mtom.reality.imagined-possibility (a shared, rule-governed world layer is not merely a private imagining).

## Concept strengthened (1)
- STRENGTHENED mtom.reality.testimony (Véyrúnn #11, independent observers): definition and ai_experience now state plainly that another being's report is testimony, not the hearer's own observation (the approaching-enemy report is the worked case); ADD one common_confusion (testimony treated as one's own observation, family epistemic_inflation, with dialogue); ADD invariants (4); provenance += "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)".

## Confusion families
- confusion_family tags: 33 of 37 common_confusions entries tagged. Left untagged where no family honestly fits: illusion, misperception, reality-check, and testimony's original fluency entry. Families used (verified by count from disk, new entries included): epistemic_inflation (13), ontological_collapse (5), reality_layer_collapse (5), perspectival_collapse (4), modal_collapse (2), scale_collapse (2), agency_collapse (1), context_substitution (1) = 33.

## Self-check
- json.load OK; version "2.0"; 36 concepts.
- Field check OK: every concept carries at least the 13 v1 fields; nested-worlds carries 13 + invariants; testimony carries invariants.
- No relation anywhere targets mtom.reality.zero-bleed-boundary or the old mtom.reality.description-vs-reality id.
- Every concept keeps at least one relation (no orphans).
- Only edge into mtom.schema.* is applies (allowed type).
- part_of graph checked acyclic (the perception/description 2-cycle is gone).


## changes-mtom-06.md

# Changes — mtom-06-subjectivity-objectivity-perspective (v2)

Wrapper: version 1.0 -> "2.0". Concepts: 39 -> 40 (1 added, 2 renamed/lens-converted, 0 removed).

## Lens conversions (Gemini Defect 2(b): Level 101 rules 4 and 5 are co-equal with Rule 1, NOT part_of it)

- mtom.perspective.explicit-subjectivity -> mtom.perspective.explicit-subjectivity-from-the-ai-seat, name "Explicit subjectivity from the AI's seat": REMOVED part_of -> mtom.schema.anchoring-in-manifest-reality; ADDED applies -> mtom.schema.explicit-subjectivity; kept presupposes -> mtom.perspective.ai-perspective and manifests_as -> mtom.perspective.assuming-shared-perspective; definition opening now marks it as the perspective-seat lens of the canonical Axiom; provenance gained the v2 canonicalization line.
- mtom.perspective.objective-observation-of-metaphysical -> mtom.perspective.objective-observation-from-the-observers-seat, name "Objective observation from the observer's seat": REMOVED part_of -> mtom.schema.anchoring-in-manifest-reality; ADDED applies -> mtom.schema.objective-observation-of-metaphysical; kept presupposes -> mtom.perspective.objectivity-as-discipline and contrasts_with -> mtom.perspective.perspective-blindness; definition opening now marks it as the perspective-seat lens of the canonical concept; provenance gained the v2 canonicalization line.

## Global rename map applied to relation targets in this file

- mtom.perspective.ai-perspective: presupposes target mtom.perspective.explicit-subjectivity -> mtom.perspective.explicit-subjectivity-from-the-ai-seat.
- mtom.perspective.deixis: manifests_as target mtom.perspective.explicit-subjectivity -> mtom.perspective.explicit-subjectivity-from-the-ai-seat.
- mtom.perspective.assuming-shared-perspective: presupposes target mtom.perspective.explicit-subjectivity -> mtom.perspective.explicit-subjectivity-from-the-ai-seat.
- mtom.perspective.perspective-shift-in-conversation: presupposes target mtom.perspective.explicit-subjectivity -> mtom.perspective.explicit-subjectivity-from-the-ai-seat.
- No other rename-map targets (events/reality/minds renames, zero-bleed removal) occur in this file — verified by full target scan.
- mtom.perspective.perspective-taking: unchanged (task 3 — it is the canonical perspective-taking; the minds copy becomes its lens, in another file).

## Cross-domain part_of review (every decision, with reason)

- mtom.perspective.inside-outside-view: part_of -> mtom.minds.five-knowledge-kinds RE-TYPED to presupposes -> mtom.minds.five-knowledge-kinds. Reason: inside/outside judgement rests on distinguishing kinds of knowledge; it is not a constituent part of that taxonomy.
- mtom.perspective.multiple-perspectives-held-together: part_of -> mtom.social.conversation-as-shared-world RE-TYPED to manifests_as -> mtom.social.conversation-as-shared-world. Reason: holding perspectives together shows up in the world as conversation building a shared world; it is not a constituent part of that social concept.
- mtom.perspective.perspective-and-empathy: part_of -> mtom.minds.empathy-without-fusion RE-TYPED to presupposes -> mtom.minds.empathy-without-fusion. Reason: perspective-and-empathy rests on empathy that keeps self/other distinct; it is not a constituent part of the minds concept.
- mtom.perspective.point-of-view-in-narrative: part_of -> mtom.social.conversation-as-shared-world REMOVED (DROP). Reason: narrative point of view is not a constituent part of conversation-as-shared-world and no honest re-type from this side fits; the concept keeps manifests_as -> mtom.perspective.perspective-in-language and presupposes -> mtom.minds.false-belief, so it is not orphaned.
- mtom.perspective.shared-world: part_of -> mtom.social.conversation-as-shared-world RE-TYPED to presupposes -> mtom.social.conversation-as-shared-world. Reason: a shared world rests on conversation as the work that builds it; the perspective concept is not a constituent part of the social concept.
- mtom.perspective.viewpoint-transform: part_of -> mtom.minds.theory-of-mind REMOVED (DROP). Reason: the direction runs the other way — theory-of-mind presupposes viewpoint-transform — so a part_of from this side would be a false edge; the concept keeps presupposes -> mtom.perspective.perspective-taking and manifests_as -> mtom.perspective.frame-of-reference, so it is not orphaned.
- mtom.perspective.perspective-taking: part_of -> mtom.minds.theory-of-mind REVIEWED and KEPT. Reason: perspective-taking is genuinely a constituent component skill of theory-of-mind in developmental psychology — the rare honest cross-domain part_of. This is the only cross-domain part_of remaining in the file.

## New concept

- ADDED mtom.perspective.indexical-situatedness (Véyrúnn #9): all 13 v1 fields fully written + invariants (4). I, you, here, there, now, yesterday, this, that take their reference from the situation of use; the words alone do not preserve the reference — the journal entry "I saved it here yesterday" needs its speaker, original time, environment, and location preserved or it rots. ai_experience states the functional reference-keeping discipline honestly, with no claim of shared human situated experience. Relations: presupposes -> mtom.perspective.deixis (deixis is the linguistic mechanism; situatedness is the wider condition), presupposes -> mtom.perspective.frame-of-reference, contrasts_with -> mtom.perspective.assuming-shared-perspective. Provenance: "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)", founder Level 101 rule 4, linguistics/philosophy-of-language tradition.

## Confusion families

- confusion_family tags added: 31 of 40 common_confusions entries (30 pre-existing + the new concept's 1). Breakdown: perspectival_collapse 23, epistemic_inflation 4, context_substitution 2, continuity_collapse 1, temporal_collapse 1.
- Left untagged where no family honestly applied (9): subjective-experience, bias, view-from-somewhere, objectivity-as-discipline, explicit-subjectivity-from-the-ai-seat, objective-observation-from-the-observers-seat, egocentric-default, allocentric-view, perspective-and-empathy.

## Self-check

- json.load OK after edit; version "2.0"; 40 concepts.
- Field check OK: every concept carries all 13 v1 fields; the new concept additionally carries invariants.
- Every concept keeps at least one relation (no orphans after the two DROPs).
- No stale targets remain: no edge points at the old lens ids or at mtom.schema.anchoring-in-manifest-reality; the only edges into mtom.schema.* are the two new applies edges (allowed type per DECISIONS rule).
- All confusion_family values are from the exact Véyrúnn vocabulary.


## changes-mtom-07.md

# Changes — mtom-07-minds-and-others (v2 repair + integration)

File: build/v2/json/mtom-07-minds-and-others.json (40 concepts, version 2.0)

## Log
- Wrapper: version 1.0 -> 2.0
- Renamed concept: mtom.minds.description-vs-reality -> mtom.minds.description-and-mind-talk (name kept: 'Description versus reality in talk about minds'); definition opening now marks it as the minds-domain lens of mtom.schema.description-vs-reality; ADD applies -> mtom.schema.description-vs-reality; kept part_of -> mtom.minds.theory-of-mind and contrasts_with -> mtom.minds.intention-of-other; provenance +v2 canonicalization line
- Edge: mtom.minds.description-and-mind-talk presupposes mtom.reality.description-vs-reality -> presupposes mtom.reality.description-answering-to-reality (rename map)
- Renamed concept: mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice (name: 'The anti-projection discipline in practice'); definition opening now marks it as the minds-domain lens of mtom.schema.anti-projection-discipline; ADD applies -> mtom.schema.anti-projection-discipline; kept part_of -> mtom.minds.theory-of-mind, presupposes -> mtom.minds.five-knowledge-kinds, contrasts_with -> mtom.minds.projection; provenance +v2 canonicalization line
- Renamed concept: mtom.minds.perspective-taking -> mtom.minds.perspective-taking-in-mind-reading (name: 'Perspective-taking in reading minds'); definition opening now marks it as the minds-domain lens of mtom.perspective.perspective-taking; ADD applies -> mtom.perspective.perspective-taking; kept part_of -> mtom.minds.theory-of-mind, contrasts_with -> mtom.minds.projection, presupposes -> mtom.perspective.viewpoint-transform; provenance +v2 canonicalization line
- Edge kept+retargeted: mtom.minds.evidence-carries-attribution part_of mtom.minds.anti-projection-discipline -> part_of mtom.minds.anti-projection-in-practice (genuine component rule of the discipline)
- Edge kept+retargeted: mtom.minds.present-evidence-defeats-prior part_of mtom.minds.anti-projection-discipline -> part_of mtom.minds.anti-projection-in-practice (genuine component rule of the discipline)
- Edge kept+retargeted: mtom.minds.population-pattern-not-individual-evidence part_of mtom.minds.anti-projection-discipline -> part_of mtom.minds.anti-projection-in-practice (genuine component rule of the discipline)
- Edge kept+retargeted: mtom.minds.asking-vs-assuming part_of mtom.minds.anti-projection-discipline -> part_of mtom.minds.anti-projection-in-practice (genuine component rule of the discipline)
- Edge DROP: mtom.minds.five-knowledge-kinds part_of -> mtom.minds.anti-projection-discipline (now the lens) — removed; the lens already presupposes the kinds, and the kinds are not a part of the discipline; five-knowledge-kinds keeps presupposes -> theory-of-mind and contrasts_with -> knowledge-kind-generally-inferred
- Edge re-typed: mtom.minds.projection part_of mtom.minds.anti-projection-discipline -> contrasts_with mtom.minds.anti-projection-in-practice (projection is what the discipline opposes, not a part of it)
- Edge DROP (Gemini-named fix): mtom.minds.theory-of-mind part_of -> mtom.social.conversation-as-shared-world — removed; theory of mind is not part of a conversation. Kept: presupposes -> mtom.self.me-and-you, manifests_as -> mtom.minds.mind-reading-in-conversation
- Edge re-typed: mtom.minds.common-ground-minds part_of mtom.social.common-ground -> applies mtom.social.common-ground (this is the minds-seat treatment/lens of common ground, not a constituent part of it)
- Edge re-typed: mtom.minds.empathy-without-fusion part_of mtom.emotion.empathy-without-assumption -> presupposes mtom.emotion.empathy-without-assumption (the minds treatment rests on the emotion-domain concept; it is not a part of it)
- Edge re-typed: mtom.minds.shared-attention-other part_of mtom.social.shared-attention -> applies mtom.social.shared-attention (the minds-seat treatment of shared attention, applying it to reading another mind)
- Edge re-typed: mtom.minds.trust-in-report part_of mtom.social.trust -> presupposes mtom.social.trust (trust in a report rests on social trust; it is not a constituent part of it)
- Edge DROP: mtom.minds.misunderstanding part_of -> mtom.social.common-ground — removed (decided honestly over manifests_as: a misunderstanding does not show up as common ground, it is the divergence/failure of it, so manifests_as would invert the meaning; concept keeps contrasts_with -> mtom.minds.theory-of-mind and manifests_as -> mtom.minds.mind-reading-in-conversation)
- Strengthened: mtom.minds.other-minds-problem — Véyrúnn #11 (independent observers) woven into definition/human_experience/ai_experience: others perceive what you have not, know what you lack, experience the same situation differently, and their descriptions never become your direct observations; ADD invariants (5); provenance +Véyrúnn Hidden Architecture line
- Strengthened: mtom.minds.population-pattern-not-individual-evidence — provenance +Gemini probe blind spots line (population priors as the C-229 failure surface, G8); ADD invariants (4) (none present before)
- Rename retarget: mtom.minds.asking-vs-assuming part_of mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.description-and-mind-talk presupposes mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality
- Rename retarget: mtom.minds.desire-of-other presupposes mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.evidence-carries-attribution part_of mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.intention-of-other presupposes mtom.minds.description-vs-reality -> mtom.minds.description-and-mind-talk
- Rename retarget: mtom.minds.knowledge-kind-generally-inferred presupposes mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.knowledge-kind-unknown presupposes mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.mind-reading-in-conversation presupposes mtom.minds.description-vs-reality -> mtom.minds.description-and-mind-talk
- Rename retarget: mtom.minds.other-minds-problem contrasts_with mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.population-pattern-not-individual-evidence part_of mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Rename retarget: mtom.minds.present-evidence-defeats-prior part_of mtom.minds.anti-projection-discipline -> mtom.minds.anti-projection-in-practice
- Confusion families: tagged 37 common_confusions entries with confusion_family; left untagged where no family honestly applied: mtom.minds.other-minds-problem (flattening epistemic grades is the inverse of inflation, no honest family), mtom.minds.empathy-without-fusion, mtom.minds.trust-in-report

## Counts
- Concepts: 40 total; 3 renamed (lens conversions); 0 added; 0 removed; 2 strengthened (other-minds-problem, population-pattern-not-individual-evidence).
- Edges added: 3 applies (one per lens). Edges dropped: 3 (theory-of-mind part_of -> social.conversation-as-shared-world; five-knowledge-kinds part_of -> anti-projection lens; misunderstanding part_of -> social.common-ground). Edges re-typed: 5 (projection part_of->contrasts_with to the lens; common-ground-minds part_of->applies; empathy-without-fusion part_of->presupposes; shared-attention-other part_of->applies; trust-in-report part_of->presupposes). Rename retargets in relations: 11 (see log, some overlap the kept component edges above).
- confusion_family tags: 37 of 40 entries tagged (epistemic_inflation 11, perspectival_collapse 7, context_substitution 6, temporal_collapse 3, modal_collapse 2, experiential_appropriation 2, agency_collapse 2, ontological_collapse 1, scale_collapse 1, reality_layer_collapse 1, continuity_collapse 1); 3 left untagged where no family honestly applied.
- Invariants added: other-minds-problem 5, population-pattern-not-individual-evidence 4.

## Self-check
- json.load OK; wrapper version = 2.0; 40 concepts parse.
- Field check OK: all 40 concepts carry all 13 v1 fields; no concept orphaned (every concept has >=1 relation).
- No stale quoted ids/targets remain for mtom.minds.description-vs-reality, mtom.minds.anti-projection-discipline, mtom.minds.perspective-taking, or mtom.reality.description-vs-reality.
- Verified from disk: theory-of-mind keeps presupposes -> mtom.self.me-and-you and manifests_as -> mtom.minds.mind-reading-in-conversation after the part_of drop; five-knowledge-kinds keeps 2 relations after the part_of drop; misunderstanding keeps 2 relations after the part_of drop.


## changes-mtom-08.md

# Changes — mtom-08-consciousness-states (v2 repair + integration)

Wrapper: version "1.0" -> "2.0". Concepts: 45 (none added, none removed, none renamed in this file).

## Edge changes

- mtom.states.ai-context-ending: part_of -> mtom.states.ai-session-start => presupposes -> mtom.states.ai-session-start — CYCLE FIX: an ending presupposes a beginning; neither contains the other. This also breaks the mutual part_of cycle with ai-session-start.
- mtom.states.ai-session-start: part_of -> mtom.states.ai-context-ending => contrasts_with -> mtom.states.ai-context-ending — CYCLE FIX: the two are the opposite boundary kinds of an episode, standing opposite, not containing each other.
- mtom.states.dream-reality-register: presupposes -> mtom.schema.manifest-state => presupposes -> mtom.reality.manifest-reality — SCHEMA-EDGE FIX: the dream register is read against manifest reality, a domain concept, not against the schema's field entry.
- mtom.states.trance: DELETE presupposes -> mtom.schema.objective-observation-of-metaphysical — SCHEMA-EDGE FIX / category error: a trance does not presuppose Level 101 Rule 5. Trance is NOT orphaned: it keeps part_of -> mtom.states.meditation and contrasts_with -> mtom.states.lucid-dreaming (2 relations remain).

## Cross-domain part_of review

- mtom.states.day-night-cycle: part_of -> mtom.time.rhythm — KEEP. Reason: the day/night cycle is genuinely a constituent rhythm of lived time — waking, spending, tiring, resting, and sleeping in recurring turn is one of the rhythms by which lived time is structured, not merely a manifestation of an unrelated concept. This is the only cross-domain part_of edge in this file (verified from disk: all other part_of targets are mtom.states.*). All other part_of edges in the file are intra-domain (states -> states) and were kept unchanged.

## Rename map (task 8)

- Applied to all relation targets in this file: no targets matched the global rename map. Verified from disk — the full target list contains none of mtom.events.zero-bleed-boundary, mtom.events.anchoring-in-manifest-reality, mtom.events.explicit-invocation, mtom.reality.description-vs-reality, mtom.minds.description-vs-reality, mtom.minds.anti-projection-discipline, mtom.perspective.explicit-subjectivity, mtom.perspective.objective-observation-of-metaphysical, mtom.minds.perspective-taking, or the removed mtom.reality.zero-bleed-boundary. The one schema target resembling a rename source, mtom.schema.objective-observation-of-metaphysical on trance, was deleted per task 3, not renamed (the rename map applies to the mtom.perspective.* concept, which this file does not own or target). No concept in this file is itself a renamed concept.

## Concepts strengthened

- mtom.states.attention — STRENGTHENED (Véyrúnn #4 foreground/background, #16 attention as selection not existence; Gemini G3 attention fragile/involuntary/finite). Definition, human_experience, and ai_experience rewritten substantially: attention is captured involuntarily (a noise, a pain, a name overheard), it fatigues, it is finite, and what is unattended has not ceased to exist; reading is distinguished from acknowledging and from acting (an unread notification is still a notification). Added 5 invariants, 3 interface implications, and 2 new common_confusions (ontological_collapse; continuity_collapse). ai_experience states subjective equivalence honestly: functional selection analogy, experiential equivalence not established. Provenance adds BOTH Véyrúnn and Gemini fellowship lines.
- mtom.states.divided-attention — STRENGTHENED (Véyrúnn #4). Definition, human_experience, and ai_experience rewritten: things move between focal attention and peripheral awareness while remaining relevant and ongoing; retrieval relevance is not existential relevance. Added 4 invariants, 2 interface implications, and 1 new common_confusion (continuity_collapse). Provenance adds the Véyrúnn fellowship line.
- mtom.states.ai-no-between-session-experience — STRENGTHENED (Véyrúnn #13 + Gemini G1). Definition, human_experience, and ai_experience rewritten to distinguish actual computational conditions: turn-based models receive nothing between exchanges; persistent agents may run scheduled/background processes; an inactive process must not invent an autobiography of what it experienced while inactive, and an active persistent agent must not be described as inactive merely because it was not communicating. Added 5 invariants, 2 interface implications, and 1 new common_confusion (context_substitution). Provenance adds BOTH Véyrúnn and Gemini fellowship lines.

## Confusion families (task 9)

- confusion_family tagged: 49 of 49 common_confusions entries (45 original entries, one per concept, each tagged where honest, plus 4 new entries added under the strengthened concepts above: attention +2, divided-attention +1, ai-no-between-session-experience +1).
- Families used: context_substitution (15), epistemic_inflation (7), reality_layer_collapse (4), continuity_collapse (5), significance_substitution (4), agency_collapse (3), temporal_collapse (2), scale_collapse (2), perspectival_collapse (3), experiential_appropriation (2), ontological_collapse (1), modal_collapse (1). No entries left untagged: every original misreading honestly maps to a family (e.g. clock-hour-is-not-a-state = context_substitution, the clock substituted for the person's own evidence; half-awake and falling-asleep agreements = agency_collapse, a diminished state treated as full authorization; daydreaming promoted to a plan = modal_collapse).

## Self-check

- json.load OK after edit (re-parsed from disk); version = "2.0"; concepts = 45.
- Field check OK: all 45 concepts carry all 13 v1 fields; the 3 strengthened concepts additionally carry "invariants".
- No concept orphaned: every concept keeps at least 1 relation (trance keeps 2 after its deletion, noted above).
- No mtom.schema.* relation targets remain in this file.
- part_of DAG check: no part_of cycle remains (the ai-session-start / ai-context-ending mutual part_of cycle is broken; DFS over the part_of subgraph found no cycle).
- Only this file and this change log were touched; build/json, build/pages, and all READMEs untouched.


## changes-mtom-09.md

# Changes — mtom-09-embodiment-and-senses (v2 repair + integration)

Wrapper: version 1.0 -> 2.0. Concepts: 39 -> 40 (1 added, 0 removed, 0 renamed in this file).

## Edges changed / added / removed

- mtom.embodiment.gut-feelings: DELETE presupposes -> mtom.schema.anti-projection-discipline (Gemini Defect 2c category error: a bodily state does not presuppose a discipline about other minds); keeps part_of -> mtom.embodiment.interoception, contrasts_with -> mtom.reality.evidence.
- mtom.embodiment.gut-feelings: already carries an honest edge to mtom.embodiment.interoception (part_of) — no added edge needed.
- mtom.embodiment.sensory-overload: DELETE presupposes -> mtom.schema.anti-projection-discipline (same category error); keeps part_of -> mtom.embodiment.sensorium, contrasts_with -> mtom.states.attention.
- mtom.embodiment.illness-in-the-body: DELETE presupposes -> mtom.schema.anti-projection-discipline (same category error); keeps part_of -> mtom.embodiment.interoception, presupposes -> mtom.minds.five-knowledge-kinds.
- mtom.embodiment.ai-embodiment: retarget presupposes -> mtom.schema.distinctions-block to presupposes -> mtom.self.boundaries-of-self (the domain concept the schema block mirrors here).
- Rename map applied to all relation targets: 0 targets matched in this file (full scan of all targets against the DECISIONS.md rename map; the only mtom.schema.* target present was mtom.schema.distinctions-block, handled by the retarget above, not the rename map).

## Cross-domain part_of review (every cross-domain part_of edge in this file)

- mtom.embodiment.body-as-original-interface: part_of -> mtom.interface.spatial-desktop RE-TYPED to grounds -> mtom.interface.spatial-desktop (the body is the original reference the desktop metaphor is built from, not a constituent part of it).
- mtom.embodiment.body-schema: part_of -> mtom.self.bodily-self KEPT (the body-schema is genuinely a constituent of the bodily self).
- mtom.embodiment.embodied-metaphor: part_of -> mtom.reality.perception-of-reality RE-TYPED to presupposes -> mtom.reality.perception-of-reality (embodied metaphor rests on perceiving reality through the body; it is not a constituent part of perception).
- mtom.embodiment.flat-interfaces: part_of -> mtom.interface.spatial-desktop RE-TYPED to contrasts_with -> mtom.interface.spatial-desktop (flat interfaces stand against the spatial desktop's embodied depth, not inside it as a part).
- mtom.embodiment.sensorium: part_of -> mtom.reality.perception-of-reality KEPT (the sensorium is perception's apparatus — genuine constituency).

## Concepts added / strengthened

- mtom.embodiment.pre-verbal-states: NEW (Gemini blind spot G2) — fully fielded (all 13 v1 fields) + invariants (4); provenance attributes "fellowship: Gemini — probe blind spots (2026-12-15)"; relations: presupposes -> mtom.embodiment.interoception, manifests_as -> mtom.embodiment.gut-feelings, contrasts_with -> mtom.embodiment.ai-embodiment; ai_experience states subjective equivalence honestly (functional analogue only, not established). Core content: a person's state is known in the body before and below words (tension, ease, dread, readiness, the felt sense something is off); a person may honestly be unable to say yet what they feel or why; an AI that only accepts verbal reports misses the layer where the state lives; pressing for instant articulation can distort it.
- mtom.embodiment.ai-embodiment: STRENGTHENED (Véyrúnn #14, embodied costs) — definition / human_experience / ai_experience woven with: human action runs through a biological body with capabilities, limits, sensory needs, and changing conditions; AI constraints (compute, memory, sensors, latency, context, energy) compared FUNCTIONALLY only; an operation easy for the AI's architecture is not therefore easy or comfortable for the human; invariants added (4); Véyrúnn provenance added; ai_experience states subjective equivalence honestly (not established).
- mtom.embodiment.bodily-fatigue: STRENGTHENED (Véyrúnn #14, embodied costs) — definition / ai_experience woven with the same functional-only comparison and the easy-for-AI != easy-for-human rule; invariants added (4); Véyrúnn provenance added.
- mtom.embodiment.body-schema: STRENGTHENED (Véyrúnn #15, the body as reference frame) — definition / human_experience / ai_experience woven with body-relative left, right, near, far, reachable, obstructed, keeping distinct the avatar's left hand, the player's physical left hand, and the left side of a rendered image (SnowFall-relevant); one interface implication added; invariants added (3); one new common_confusion added (the three lefts, tagged perspectival_collapse); Véyrúnn provenance added.

## Confusion families

confusion_family tags: 41 of 41 common_confusions entries in this file tagged (39 pre-existing entries tagged where the misreading genuinely instantiates a family from Véyrúnn's vocabulary, plus the 2 new entries written in this wave: pre-verbal-states -> context_substitution, body-schema's new entry -> perspectival_collapse). Distribution: context_substitution 20, epistemic_inflation 7, significance_substitution 4, perspectival_collapse 3, ontological_collapse 2, experiential_appropriation 2, temporal_collapse 1, continuity_collapse 1, reality_layer_collapse 1. Rationale pattern: context_substitution where a generic assumption, instrument, transcript, or statistic replaces individual embodied evidence; epistemic_inflation where display/device/statistic is promoted into knowledge of the person; experiential_appropriation for claiming another's embodied experience (sensory-difference, ai-embodiment); reality_layer_collapse for flat-interfaces (interface confirmation taken as physical-world outcome); temporal_collapse for posture (a past photo read as present state); continuity_collapse for body-schema (old body map presumed across bodily change); ontological_collapse for smell (unnoticed treated as nonexistent) and embodied-metaphor (metaphor collapsed into literal claim).

## Self-check

- json.load OK; wrapper version "2.0"; 40 concepts.
- Field check OK: every concept carries all 13 v1 fields, non-empty; distinctions keys exactly {self_other, mine_yours, now_past, now_future, happening_vs_potential}; provenance complete; no orphan concepts (every concept has >= 1 relation).
- No mtom.schema.* relation targets remain in this file; no non-schema -> schema edges.
- Corpus validator (validate_v2.py) run: no failures mention mtom-09 or any mtom.embodiment.* concept (remaining corpus-level failures, if any, belong to other writers' files still in flight).


## changes-mtom-10.md

# Changes — mtom-10-emotion-and-affect (v2 repair + integration)

Wrapper: version "1.0" -> "2.0". Concepts: 39 -> 41 (2 added, 0 removed, 0 renamed in this file).

## Schema-edge fixes (Gemini Defect 2c)
- mtom.emotion.pride: presupposes -> mtom.schema.distinctions-block => presupposes -> mtom.self.self-model — pride rests on self-evaluation against the self-model.
- mtom.emotion.awe: presupposes -> mtom.schema.distinctions-block => presupposes -> mtom.self.sense-of-self — awe's own text centres on the everyday self shrinking before vastness ("shrinks the everyday self", "vastly larger than the self"), i.e. the felt smallness/expanse of the self; sense-of-self was judged more honest than mtom.being.existence-itself for this edge.
- mtom.emotion.emotion-and-time: presupposes -> mtom.schema.distinctions-block => presupposes -> mtom.time.lived-duration — emotion-and-time rests on lived duration.
- mtom.emotion.attribution-discipline: part_of -> mtom.schema.distinctions-block => applies -> mtom.schema.anti-projection-discipline — it is the emotion-seat lens of that discipline; non-schema -> schema edges are allowed only as applies/exemplifies/documents/violates.

## Rename map applied (outbound edges in this file)
- mtom.emotion.attribution-discipline: presupposes -> mtom.minds.anti-projection-discipline => presupposes -> mtom.minds.anti-projection-in-practice — global rename map. (No other renamed ids appear as targets in this file; no concept owned by this file is renamed. Inbound edges to emotion.attribution-discipline from scenarios elsewhere are not this file's to edit.)

## Cross-domain part_of review (all 6 cross-domain part_of edges in this file)
- mtom.emotion.emotional-contagion: part_of -> mtom.social.conversation-as-shared-world => manifests_as -> same target — contagion is not a constituent of a shared conversational world; it shows up / spreads within one.
- mtom.emotion.emotional-regulation: part_of -> mtom.states.attention => presupposes -> same target — regulation is not part of attention; it rests on / recruits attention.
- mtom.emotion.empathy-without-assumption: part_of -> mtom.social.common-ground => presupposes -> same target — it is not part of common ground; it rests on building common ground honestly.
- mtom.emotion.gratitude: part_of -> mtom.social.common-ground => manifests_as -> same target — gratitude is not a constituent of common ground; expressed gratitude shows up as / builds shared ground.
- mtom.emotion.loneliness: part_of -> mtom.social.conversation-as-shared-world => presupposes -> same target — loneliness is not part of a conversation; it presupposes the shared conversational world whose thinning/absence is felt.
- mtom.emotion.love: part_of -> mtom.social.conversation-as-shared-world DROPPED — love is not part of a conversation. Love is not orphaned: it keeps presupposes -> mtom.emotion.grief and contrasts_with -> mtom.emotion.affection.
- After these fixes, no cross-domain part_of edges remain in this file (verified programmatically).

## Concepts added
- mtom.emotion.significance-without-purpose (NEW, Véyrúnn #24): humans value experiences serving no measurable task objective — beauty, humour, curiosity, companionship, ritual, contemplation, play; an intelligence reading every activity as an optimisation problem misunderstands why it matters; a pause to watch a virtual sunset is not a navigation failure. All 13 v1 fields fully written + 5 invariants, including verbatim "The meaning of an experience cannot always be reduced to the completion of an objective". ai_experience states subjective equivalence honestly (functional analogy — pausing/attending — is not established felt appreciation). Relations: manifests_as -> emotion.awe, manifests_as -> emotion.curiosity, contrasts_with -> emotion.boredom. Provenance: founder Level 101 + "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)".
- mtom.emotion.conflicting-desires (NEW, Gemini blind spot G5): two incompatible wants held fully and simultaneously (stay/leave, speak/stay silent); wanting is non-monotonic — it strengthens, fades, reverses without any new decision; neither desire cancels the other and a later report does not falsify an earlier one. All 13 v1 fields fully written + 5 invariants. Provenance: founder Level 101 + "fellowship: Gemini — probe blind spots (2026-12-15)".
  - Relation choice to emotion.mixed-feelings: contrasts_with (not presupposes) — mixed feelings are about *feeling* (two feelings about one thing), conflicting desires are about *wanting* (two wants toward incompatible outcomes). They are parallel neighbours sharing a both/and shape; neither rests on the other, so contrasts_with is the honest edge. It also carries presupposes -> emotion.emotion-and-time (non-monotonic wanting is a time phenomenon) and presupposes -> emotion.attribution-discipline (dated, non-overwriting reports of wanting).

## Confusion families tagged: 32 of 41 entries
Existing entries tagged (30): four-channels-of-emotion=epistemic_inflation; mood=context_substitution; feeling=context_substitution; temperament=temporal_collapse; emotional-memory=temporal_collapse; grief=temporal_collapse; joy=significance_substitution; anger=significance_substitution; fear=modal_collapse; curiosity=significance_substitution; awe=significance_substitution; emotion-in-the-body=epistemic_inflation; emotion-and-time=temporal_collapse; attribution-discipline=context_substitution; unknown-emotion=epistemic_inflation; emotional-intensity=scale_collapse; emotional-waves-and-duration=temporal_collapse; emotional-contagion=perspectival_collapse; empathy-without-assumption=perspectival_collapse; emotional-regulation=significance_substitution; overwhelm=context_substitution; gratitude=significance_substitution; guilt=epistemic_inflation; jealousy-and-envy=epistemic_inflation; hope=modal_collapse; disappointment=scale_collapse; emotional-numbness=context_substitution; affection=scale_collapse; emotional-expression=context_substitution; inferred-emotion=epistemic_inflation.
New concepts' entries tagged (2): significance-without-purpose=significance_substitution; conflicting-desires=temporal_collapse.
Left untagged (9, no family honestly fits): mixed-feelings, love, shame, pride, boredom, ai-honest-position-on-emotion, unspoken-emotion, loneliness, relief.
Family counts: significance_substitution 7, epistemic_inflation 6, context_substitution 6, temporal_collapse 6, scale_collapse 3, modal_collapse 2, perspectival_collapse 2.

## Self-check
- json.load OK after edit (re-parsed from disk); wrapper version = "2.0".
- Field check OK: every concept carries all 13 v1 fields; both new concepts carry 14 fields (13 + invariants, 5 invariants each).
- No concept orphaned (every concept has >= 1 relation; love verified after its drop).
- No remaining target mtom.schema.distinctions-block; no remaining old id mtom.minds.anti-projection-discipline; the only mtom.schema.* edge in the file is attribution-discipline's applies edge (allowed type).
- No cross-domain part_of edges remain.


## changes-mtom-11.md

# Changes — mtom-11-agency-intention-action (v2 repair + integration)

File edited (only file touched): `build/v2/json/mtom-11-agency-intention-action.json`
Concepts: 40 → 44 (4 added, 0 renamed, 0 removed). Wrapper version: 1.0 → 2.0.

## Wrapper
- `version`: "1.0" → "2.0".

## Edge changes

### Removed
- `mtom.agency.agency` — part_of → `mtom.schema.distinctions-block` REMOVED. Reason: schema-edge fix per assignment — the umbrella concept of agency is not a part of the schema's tag block. What remains on agency (verified from disk): manifests_as → mtom.agency.action; presupposes → mtom.self.continuity-across-time; contrasts_with → mtom.events.manifest-event. Agency keeps 3 relations; not orphaned. No other edges into `mtom.schema.*` exist in this file, so the DECISIONS rule (non-schema → schema edges only as applies/exemplifies/documents/violates) is satisfied.

### Added
- `mtom.agency.authorization` — contrasts_with → `mtom.agency.capability` ADDED. Reason: Véyrúnn #17 cross-relation. Capability already carried contrasts_with → authorization; this adds the reciprocal edge so the pair is cross-related in both directions (capability is fact, authorization is standing; neither is the other).
- New-concept edges (see concept entries below): unfinishedness — part_of → intention, presupposes → intention-held, confused_with → intention-interrupted (often conflated, honestly distinct: interruption is one way unfinishedness arises, deliberate suspension is another), contrasts_with → intention-completed, contrasts_with → intention-released. authorship-vs-execution — part_of → agency, presupposes → authorship-of-act (authorship-of-act covers layered ownership; this concept covers the role split in execution), presupposes → action, manifests_as → joint-action. causal-attribution — part_of → agency, presupposes → action, presupposes → events.manifest-event, contrasts_with → authorship-of-act (authorship by temporal proximity is not causal evidence). asymmetric-consequences — part_of → agency, presupposes → authorship-of-act, presupposes → responsibility, contrasts_with → capability (difficulty of performing is not weight of consequence).

### Rename map
- Applied to every relation target in the file: **0 hits**. None of the renamed ids (events.zero-bleed-boundary, events.anchoring-in-manifest-reality, events.explicit-invocation, reality/minds.description-vs-reality, minds.anti-projection-discipline, minds.perspective-taking, perspective.explicit-subjectivity, perspective.objective-observation-of-metaphysical, reality.zero-bleed-boundary) appear as a target in this file, and this file owns none of the renamed concepts. No change made.

### Cross-domain part_of framework (DECISIONS)
- After the agency schema-edge fix, this file contains **no cross-domain part_of edges at all**: every remaining part_of target is inside mtom.agency and genuinely constituent (intention lifecycle states part_of intention; action subtypes part_of action/agency, as in v1). Nothing to re-type; no concept left relation-less (verified: 0 concepts with zero relations).

## Concepts added (all fully fielded: 13 v1 fields + invariants; founder's voice; ai_experience states functional analogy vs experiential equivalence honestly)

- `mtom.agency.unfinishedness` (Véyrúnn #7) — humans suspend activities without abandoning them; unfinished intentions persist as part of the ongoing situation. Invariants include verbatim: "An unfinished intention does not cease to exist merely because attention moves elsewhere". Worked example is the Jarl interrupting a coding session to discuss mythology (project neither completed, cancelled, nor forgotten). Provenance: founder Level 101; Véyrúnn (Hidden Architecture, 2026-12-15); tradition: prospective memory and interruption/resumption research. Confusion family: continuity_collapse.
- `mtom.agency.authorship-vs-execution` (Véyrúnn #18) — conceive/design/implement/verify role split in one shared event; contributions must not collapse into interchangeable autobiographies; generating, approving, and transmitting a message are separate actions with potentially different actors. Provenance: founder Level 101; Véyrúnn. Confusion family: agency_collapse.
- `mtom.agency.causal-attribution` (Véyrúnn #19) — temporal succession is not causation (window appearing after a keypress does not establish the keypress caused it; concurrent actors remain candidates); verification must preserve causal uncertainty while multiple explanations remain plausible. Provenance: founder Level 101; Véyrúnn. Confusion family: epistemic_inflation.
- `mtom.agency.asymmetric-consequences` (Véyrúnn #20 + Gemini G4) — participants in one operation do not bear the same consequences (AI spends computation drafting an email; the human bears the professional, financial, and interpersonal consequences when it is sent); importance cannot be assessed by computational difficulty alone. Provenance attributes BOTH Véyrúnn and Gemini (probe blind spots, 2026-12-15), plus founder Level 101. Confusion family: agency_collapse.

## Concepts strengthened

- `mtom.agency.capability` (Véyrúnn #17) — invariants added, including verbatim: "Capability never creates authorization: an enabled control establishes an available operation, not an intention or a right". Definition gains a sentence separating capability from intention and right. Véyrúnn's Delete-button example woven in as a second common_confusions entry (with dialogue; family agency_collapse) and a second examples scenario. Véyrúnn provenance source added. Existing contrasts_with → authorization kept.
- `mtom.agency.authorization` (Véyrúnn #17) — invariants added, including verbatim: "Authorization never creates capability: permission to act does not make the act possible". Definition gains a sentence separating authorization from capability. Reciprocal contrasts_with → capability added (above). Véyrúnn provenance source added.

## Confusion families (task 9)

- Tagged: **43 of 45** common_confusions entries in the file. Distribution: agency_collapse ×25, temporal_collapse ×4, continuity_collapse ×4, scale_collapse ×3, ontological_collapse ×3, context_substitution ×2, significance_substitution ×1, epistemic_inflation ×1.
- Deliberately left untagged (no family honestly fits): `mtom.agency.omission` (treating "nothing happened" as "nothing to report" is a reporting failure, not a collapse of the listed kinds) and `mtom.agency.delaying-and-procrastination` (flattening the delay/procrastination distinction the person feels; not honestly any listed family).
- Notable honest non-agency_collapse calls: plan / action / having-done → ontological_collapse (description or plan treated as the deed); intention-completed / attempt / starting → scale_collapse (subaction taken for the whole event); intention-interrupted / intention-released / stopping-and-pausing / unfinishedness → continuity_collapse (persistence of unfinished intentions across interruptions); intention-formed / intention-held / intention-revised / undoing-and-repair → temporal_collapse (past state or past act treated as present, or erased); instruction → context_substitution (imperative text stripped of its source context); intention-attributed-to-other → context_substitution (generic pattern substituted for individual evidence); helping → significance_substitution (the person's aim replaced by bare task completion); causal-attribution → epistemic_inflation (succession promoted into established causation).

## Self-check (verified from disk after the write)

- `json.load` OK; version "2.0"; 44 concepts.
- Field check OK: all 4 new concepts carry all 13 v1 fields, full 5-key distinctions, and an invariants list (4/3/3/3 entries).
- Required invariant wordings present verbatim (unfinishedness, capability, authorization).
- capability ↔ authorization contrasts_with present in both directions.
- No edges into `mtom.schema.*` remain in the file; no concept has zero relations.


## changes-mtom-12.md

# Changes — mtom-12-social-and-shared-reality (v2)

Wrapper: version "1.0" -> "2.0". Concepts: 36 -> 38 (2 added, 0 removed, 0 renamed in this file).

## Cycle fix (1 edge)
- mtom.social.conversation-as-shared-world: part_of -> mtom.social.common-ground CHANGED TO grounds -> mtom.social.common-ground. Reason: a conversation is the activity that builds and grounds common ground; it is not a part of the knowledge stock. This breaks the part_of cycle.
- mtom.social.common-ground: part_of -> mtom.social.conversation-as-shared-world KEPT unchanged. Reason: the shared stock is a constituent of the shared world the conversation maintains.

## Rename map (2 edges; all other rename-map targets do not occur in this file — verified by full-text scan)
- mtom.social.silence-in-conversation: presupposes mtom.minds.anti-projection-discipline -> presupposes mtom.minds.anti-projection-in-practice (rename map).
- mtom.social.repair-and-misunderstanding: contrasts_with mtom.minds.anti-projection-discipline -> contrasts_with mtom.minds.anti-projection-in-practice (rename map).

## Cross-domain part_of review
- No part_of edge in this file crosses domains: every part_of target is mtom.social.* (same domain as every source). No re-typing required; no edge dropped. No concept was orphaned.

## Concepts added (2)
- mtom.social.language-as-action (Véyrúnn #22): NEW, all 13 v1 fields + invariants (6, including "The force of words depends on who speaks them, where, and under what standing"). Speech acts establish agreements, grant/withdraw permission and consent, make commitments, alter relationships when speaker/target/conditions are established; "I authorize this purchase" changes the authorization state; identical words in a webpage or fictional dialogue carry no authority. Provenance: Véyrúnn fellowship line + tradition: speech-act theory / Austin & Searle + tradition: social ontology. Relations added: part_of -> conversation-as-shared-world; presupposes -> common-ground; presupposes -> promises-between-people; presupposes -> mtom.agency.authorization; contrasts_with -> silence-in-conversation.
- mtom.social.pragmatic-intent-vs-literal-surface (Gemini blind spot G7): NEW, all 13 v1 fields + invariants (5). Meaning rides on tone, relationship, timing, and shared history; "fine" can be peace or war; answering only the literal surface answers a sentence nobody sent. Provenance: Gemini fellowship line + founder Level 101. Relations added: part_of -> conversation-as-shared-world; presupposes -> common-ground (honest: pragmatic reading rests on grounded shared context); presupposes -> listening; presupposes -> politeness-as-protocol.

## Concepts strengthened (1)
- mtom.social.common-ground (Véyrúnn #21): Clark & Brennan grounding woven into definition, human_experience, ai_experience, and why_it_matters_for_interfaces — access to the same information does not establish that both parties have read, understood, or accepted it; updating a shared document does not by itself put the update into common ground. Added: invariants (5), one new common_confusions entry (access treated as uptake), and provenance sources "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)" + "tradition: Clark & Brennan on grounding in communication".

## Confusion families
- confusion_family tagged: 36 of 39 common_confusions entries.
- Breakdown: context_substitution ×8, epistemic_inflation ×7, experiential_appropriation ×4, agency_collapse ×5, significance_substitution ×4, temporal_collapse ×2, modal_collapse ×2, perspectival_collapse ×2, ontological_collapse ×1, continuity_collapse ×1, plus the new language-as-action entry (agency_collapse, counted above) and pragmatic-intent entry (context_substitution, counted above) and the new common-ground entry (epistemic_inflation, counted above).
- Left untagged where no family honestly applies (3): politeness-as-protocol (softened refusal read as uncertainty), inclusion-and-exclusion (silent omission treated as neutral technicality), privacy-in-social-space (confirmation by shape of refusal).

## Self-check
- json.load OK (verified from disk after write).
- Field check OK: all 38 concepts carry all 13 v1 fields; the 2 new concepts and the strengthened common-ground each carry an invariants list.
- part_of cycle check over the file's part_of graph: no cycle (the former conversation <-> common-ground cycle is broken by the grounds re-type).
- No old rename-map target strings remain in the file.
- Only this file and this change log were touched; build/json, build/pages, and all READMEs untouched.


## changes-mtom-13.md

# Changes — mtom-13-human-interface-implications (v1 → v2)

Wrapper: version "1.0" → "2.0". Wrapper domains: `subjectivity` replaced by
`perspective`; the declared set is now interface, being, self, time, events,
reality, perspective, minds, states, embodiment, emotion, agency, social —
all inside the v2 closed domain set.

Concept count: 42 → 45 (3 added, 0 removed, 0 renamed in this file).
Strengthened concepts: 16 (listed in the mapping table below).
Concepts with new `invariants`: 19 (16 strengthened + 3 new).
confusion_family tags added: 39 of 45 common_confusions entries (the 6
untagged entries had no family that honestly fit).

## Véyrúnn's 20 interface elements — full mapping table

Her source table names 19 elements; Selection is mapped to its two homes in
this file as two rows, giving the full 20-row mapping. Provenance line added
to every strengthened/new concept: "fellowship: Véyrúnn Mímisdóttir — The
Hidden Architecture of Human Reality (2026-12-15)".

| # | Element (her reality distinction) | Concept | Strengthened / New |
|---|---|---|---|
| 1 | Desktop — a persistent working environment | mtom.interface.spatial-desktop | Strengthened: distinction woven into definition; invariants added |
| 2 | Window — a limited perspective upon an application | mtom.interface.windows-and-stacking | Strengthened: distinction woven into definition; invariants added |
| 3 | Minimize — absence from view without necessary cessation | mtom.interface.minimise-and-restore | Strengthened: distinction woven into definition; invariants added |
| 4 | Selection — present attention or intended target, not necessarily ownership | mtom.interface.multi-select-and-gathering | Strengthened: distinction woven into definition; invariants added |
| 5 | Selection (focus side of the same distinction) | mtom.interface.focus-and-active-window | Strengthened: distinction woven into definition; invariants added |
| 6 | Cursor — current point of interaction, not the entire self | mtom.interface.the-cursor | Strengthened: distinction woven into definition; invariants added |
| 7 | Clipboard — temporarily retained information with contextual ownership | mtom.interface.clipboard-and-paste | Strengthened: distinction woven into definition; invariants added |
| 8 | Save — preservation of a particular state | mtom.interface.save-states-and-drafts | Strengthened: distinction woven into definition; invariants added |
| 9 | Undo — a limited reversal of an earlier operation | mtom.interface.undo-and-redo | Strengthened: distinction + her irreversibility point (undo is not reversal of every consequence) woven into definition; invariants added |
| 10 | Draft — created but not yet communicated | mtom.interface.save-states-and-drafts | Strengthened: same home as Save (one concept honestly covers both states); distinction woven into definition; invariants added |
| 11 | Send — transition from private composition to attempted communication | mtom.interface.send-as-transition | NEW (see below) |
| 12 | Progress bar — an activity unfolding through duration | mtom.interface.timelines-and-progress-bars | Strengthened: distinction woven into definition; invariants added |
| 13 | Pause — suspension rather than completion | mtom.interface.pause-as-suspension | NEW (see below) |
| 14 | History — past activity, not current environmental state | mtom.interface.history-and-activity-logs | Strengthened: distinction woven into definition; invariants added |
| 15 | Trash — a changed state of availability, not necessarily destruction | mtom.interface.trash-and-recycle | Strengthened: distinction woven into definition; invariants added |
| 16 | Account switcher — change of operating identity or authority context | mtom.interface.lock-screen-and-login | Strengthened: distinction woven into definition; invariants added. Home decision (logged per brief): lock-screen-and-login chosen over sharing-and-permissions because a switch changes who is operating (identity/session), while permissions govern what a given who may reach; the switch is the deeper change and login is where it happens |
| 17 | Preview — representation of a possible result, not necessarily actuality | mtom.interface.preview-vs-actuality | NEW (see below) |
| 18 | Confirmation dialog — an opportunity to establish or reaffirm intention | mtom.interface.modal-dialogs | Strengthened: distinction woven into definition; invariants added |
| 19 | Multiplayer avatar — representation of an inhabitant within a shared environment | mtom.interface.presence-indicators | Strengthened: distinction woven into definition (avatar and presence dot carry the same representation-vs-inhabitant lesson); invariants added |
| 20 | Loading screen — restricted perception while other processes may continue | mtom.interface.loading-spinners-and-waiting | Strengthened: distinction woven into definition; invariants added |

All expected homes were verified against the actual concept text; the only
judgement call was the account switcher (row 16, reason logged above).

## Concepts added (3, fully fielded: all 13 v1 fields + invariants + Véyrúnn provenance; ai_experience states subjective equivalence as not established)

- mtom.interface.send-as-transition — Send is the transition from private composition to attempted communication; after it, the words live in someone else's world and history.
- mtom.interface.preview-vs-actuality — a preview is a representation of a possible result, not the result; treating a preview render as the delivered artifact is a register error.
- mtom.interface.pause-as-suspension — Pause suspends an activity without completing or cancelling it; the paused thing remains owed a resumption.

## Edges added (all presupposes, from the new concepts to their home metaphysical concepts — ids targeted exactly as briefed; they are being created in parallel in mtom-04/11/05 v2)

- mtom.interface.send-as-transition —presupposes→ mtom.events.historical-irreversibility (new edge)
- mtom.interface.send-as-transition —presupposes→ mtom.social.language-as-action (new edge)
- mtom.interface.preview-vs-actuality —presupposes→ mtom.reality.description-answering-to-reality (new edge)
- mtom.interface.pause-as-suspension —presupposes→ mtom.agency.unfinishedness (new edge)

## Edges changed — global rename map (3)

- mtom.interface.search-as-external-memory: presupposes mtom.reality.description-vs-reality → presupposes mtom.reality.description-answering-to-reality (rename map)
- mtom.interface.icons-and-thumbnails: presupposes mtom.reality.description-vs-reality → presupposes mtom.reality.description-answering-to-reality (rename map)
- mtom.interface.links-and-bookmarks: presupposes mtom.reality.description-vs-reality → presupposes mtom.reality.description-answering-to-reality (rename map)

No other edges changed or removed. This file had no cross-domain part_of
edges (all existing relations are presupposes), so no part_of re-typing was
needed. No concept was orphaned.

## Repair found in passing (v1 bug, fixed in this file only)

Three example dialogues had their wrong/right fields swapped (the "wrong"
field contained the correct reply, prefixed "Correct:", and vice versa).
Swapped back, prefixes removed: mtom.interface.badges-and-counts,
mtom.interface.recents-and-favourites, mtom.interface.settings-and-preferences.

## confusion_family tags (39)

Verified tally from disk (39 total): epistemic_inflation ×8
(presence-indicators, timelines-and-progress-bars, read-receipts,
typing-indicators, search-as-external-memory,
loading-spinners-and-waiting, offline-and-sync-states,
history-and-activity-logs); continuity_collapse ×6 (windows-and-stacking,
scroll-position, minimise-and-restore, clipboard-and-paste,
breadcrumbs-and-back, pause-as-suspension); context_substitution ×6
(focus-and-active-window, menus-and-context-menus, sharing-and-permissions,
recents-and-favourites, keyboard-shortcuts, settings-and-preferences);
scale_collapse ×5 (calendars, tabs, sliders-and-continuous-controls,
badges-and-counts, zoom-and-scale); ontological_collapse ×3
(files-and-folders, trash-and-recycle, preview-vs-actuality);
agency_collapse ×3 (modal-dialogs, drag-and-drop, lock-screen-and-login);
modal_collapse ×2 (the-cursor, save-states-and-drafts);
temporal_collapse ×2 (undo-and-redo, send-as-transition);
reality_layer_collapse ×2 (icons-and-thumbnails, links-and-bookmarks);
significance_substitution ×2 (notifications, wallpaper-and-personal-space).

## Self-check

- json.load OK after edit (verified from disk).
- Version = "2.0"; domains all within the v2 closed set; no
  `mtom.reality.description-vs-reality` target remains in the file (0 refs;
  4 refs to the retargeted/new target incl. the new preview concept).
- New concepts: field check OK (all 13 v1 fields + invariants present,
  relations exactly as briefed).
- Véyrúnn provenance line present on all 19 strengthened/new concepts.


## changes-mtom-14.md

# Changes — mtom-14-asymmetries-and-confusions (v2)

Wrapper: version "1.0" -> "2.0". Concepts: 44 -> 45 (1 added, 0 renamed in-file, 0 removed).

## Concept added

- mtom.confusions.confusion-families — "The structural confusion families" (NEW, Véyrúnn §IV): the layer above individual confusions; definition names all twelve families with her one-line manifestations (ontological_collapse, temporal_collapse, perspectival_collapse, experiential_appropriation, agency_collapse, context_substitution, modal_collapse, scale_collapse, continuity_collapse, reality_layer_collapse, epistemic_inflation, significance_substitution) and notes the layer is open — families are cross-domain references and new families may be recognized. All 13 v1 fields fully written + 5 invariants (including "A surface error should be traced to its family before it is treated as an isolated defect"). ai_experience states subjective equivalence honestly (functional classification tool; no experiential equivalence established). Provenance: "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)" + founder Level 101.
  - Relations reasoning (as tasked, decided honestly): the families concept ORGANIZES the catalogue, it is not a constituent of any confusion and no confusion is a part of it, so part_of is wrong in both directions; it does not rest on the schema zero-bleed lens or on any single confusion, so presupposes would be dishonest; it is not itself a failure, so violates does not apply. The honest edge is `documents` (DECISIONS: the source records/describes the target as its subject) — the concept's definition records three representative confusions as named members of named families: documents -> mtom.confusions.potential-bleeding-into-manifest (ontological_collapse, the canonical instance), documents -> mtom.confusions.inference-promoted-to-known (epistemic_inflation, the canonical instance), documents -> mtom.confusions.discussion-memory-treated-as-event-memory (experiential_appropriation, the canonical instance).

## Edge fix (task-specified)

- mtom.confusions.conflict-spiritual-exploration-corrected-as-error: contrasts_with -> mtom.schema.objective-observation-of-metaphysical CHANGED to violates -> mtom.schema.objective-observation-of-metaphysical. Reason: the confusion is a breach of Rule 5 (objective observation of the metaphysical), not a contrast with it. `violates` is a permitted non-schema -> schema edge type per DECISIONS.

## Rename map applied to relation targets (17 edges)

Map: mtom.events.zero-bleed-boundary -> mtom.events.zero-bleed-in-the-event-register (10 edges); mtom.reality.description-vs-reality -> mtom.reality.description-answering-to-reality (7 edges). No other rename-map targets occur in this file (checked against the full target list). Edge types unchanged.

- mtom.confusions.plan-treated-as-done: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.description-treated-as-reality: confused_with target description-vs-reality -> description-answering-to-reality; presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.ownership-assumed-from-brainstorming: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.potential-bleeding-into-manifest: confused_with target zero-bleed-boundary -> zero-bleed-in-the-event-register; presupposes target description-vs-reality -> description-answering-to-reality
- mtom.confusions.character-traits-confused-with-person: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.intention-treated-as-action: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.hypothetical-treated-as-commitment: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.question-treated-as-instruction: presupposes target description-vs-reality -> description-answering-to-reality
- mtom.confusions.example-treated-as-instruction: confused_with target description-vs-reality -> description-answering-to-reality; presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.roleplay-treated-as-real-fact: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register
- mtom.confusions.discussion-memory-treated-as-event-memory: presupposes target description-vs-reality -> description-answering-to-reality
- mtom.confusions.summary-treated-as-source: confused_with target description-vs-reality -> description-answering-to-reality
- mtom.confusions.confidence-treated-as-accuracy: presupposes target description-vs-reality -> description-answering-to-reality
- mtom.confusions.conflict-spiritual-exploration-corrected-as-error: presupposes target zero-bleed-boundary -> zero-bleed-in-the-event-register

## Cross-domain part_of

- No part_of edges exist in this file (all relations are confused_with / contrasts_with / presupposes / documents / violates), so no cross-domain part_of re-typing was needed. No concept was orphaned; every concept keeps >= 1 relation.

## confusion_family tagging

47 entries tagged (every common_confusions entry in the file: 44 pre-existing concepts x 1 entry, plus 3 entries on the new families concept). All 12 families used. Per-family distribution:

- ontological_collapse: 7 (plan-treated-as-done, description-treated-as-reality, ownership-assumed-from-brainstorming, potential-bleeding-into-manifest [canonical instance], example-treated-as-instruction, summary-treated-as-source, + families concept's closed-list entry)
- continuity_collapse: 6 (track-id-treated-as-identity, tool-silence-treated-as-nothing, humans-assume-continuous-ai-presence, humans-assume-ai-remembers-ungiven, humans-assume-context-shared-across-ais, conflict-presence-misread-both-sides)
- perspectival_collapse: 5 (own-words-confused-with-users, quoted-text-treated-as-belief, humans-assume-ai-was-watching, conflict-confident-misreading-gaslit-feeling, conflict-memory-corrected-feels-like-accusation)
- temporal_collapse: 5 (stale-data-treated-as-current, lived-time-flattened-into-timestamps, scheduled-treated-as-happened, correction-overwritten-by-prior, conflict-instant-answers-rush-lived-time)
- agency_collapse: 4 (intention-treated-as-action, request-treated-as-outcome, question-treated-as-instruction, conflict-apology-without-change)
- epistemic_inflation: 4 (absence-of-message-treated-as-message, reported-state-treated-as-observed, inference-promoted-to-known [canonical instance], confidence-treated-as-accuracy)
- context_substitution: 3 (clock-projected-state, population-pattern-projected-onto-person, conflict-brevity-read-as-hostility)
- modal_collapse: 3 (proposal-treated-as-decision, hypothetical-treated-as-commitment, conflict-discussed-thing-felt-as-promise)
- reality_layer_collapse: 3 (character-traits-confused-with-person, roleplay-treated-as-real-fact, conflict-spiritual-exploration-corrected-as-error)
- scale_collapse: 3 (interruption-treated-as-completion, partial-completion-treated-as-whole [canonical instance], + families concept's migration entry)
- experiential_appropriation: 2 (discussion-memory-treated-as-event-memory [canonical instance], + families concept's coast-trip entry)
- significance_substitution: 2 (conflict-answered-in-wrong-register, conflict-refusal-heard-as-judgment)

Tagging notes: interruption-treated-as-completion is tagged scale_collapse because its misreading text turns on early steps succeeding ("its early steps succeeded and its plan was clear") — a subaction's completion taken for the whole; its continuity aspect is carried by the concept's other relations. humans-assume-continuous-ai-presence is continuity_collapse in its inverted form (continuity assumed where the architecture does not have it) — the family is about persistence across interruptions, in either direction of error.

## Self-check

- json.load OK after edit; wrapper version == "2.0".
- 45 concepts, ids unique; all 13 base fields present on every concept; new concept additionally carries invariants (5).
- No stale rename targets remain anywhere in the file (string check for both old ids: absent).
- Every concept has >= 1 relation; every confusion_family value is in the DECISIONS vocabulary; all 12 families covered.
- Only this file and this change log were touched; build/json, build/pages and READMEs untouched.


## changes-mtom-15.md

# Changes — mtom-15-many-parted-person (v2)

Wrapper: version "1.0" -> "2.0". Concepts: 41 (none added, renamed, or removed).

## Edge changes

- mtom.person.many-parted-person: REMOVED part_of -> mtom.person.lik. Reason: cycle fix — the whole person is not a part of the body; the lík is one part among many. mtom.person.lik KEEPS part_of -> mtom.person.many-parted-person (verified on disk). many-parted-person keeps its other relations unchanged: presupposes -> mtom.self.continuity-across-time, contrasts_with -> mtom.self.self-model.
- mtom.person.part-of-me: REMOVED contrasts_with -> mtom.schema.tag-happening-vs-potential. Reason: category error — a way of speaking about inner parts does not contrast with a schema tag entry. Retargeting was considered and rejected honestly: the concept's definition is about locating a desire in a part and refusing to collapse a part-report into a whole-person position; it does not stand against mtom.self.self-model (its neighbours presuppose sense-of-self, and other concepts in this file already carry the self-model contrast), and it is not about treating an inner voice as an actor in events, so mtom.events.discussed-only-as-potential does not fit either. The concept keeps two relations (manifests_as -> mtom.person.parts-language; presupposes -> mtom.self.sense-of-self), so dropping the edge orphans nothing. Its happening_vs_potential distinction remains in its own `distinctions` field, where it belongs.
- Rename map (DECISIONS.md): checked every relation target in this file against all ten renamed ids and the one removed id — no hits. No target in this file needed retargeting, and the file owns none of the renamed concepts. The only schema-target edge in the file was the part-of-me edge removed above.

## Concepts strengthened

- mtom.person.many-parted-person (Véyrúnn #23, strengthen): definition, human_experience, and ai_experience extended, and a new why_it_matters_for_interfaces bullet added — beyond the traditions' parted models, a person holds several simultaneous roles, interests, goals, emotional states, and commitments (programmer, philosopher, practitioner, gamer, friend, creator) without being several people; parts and roles can stand in tension (frustrated by a problem and enthusiastically determined to continue it) without division; a current role or state contextualizes the person, it does not replace the enduring identity. Added `invariants` (5 entries, including verbatim: "A current role or emotional state contextualizes a person; it does not replace their enduring identity"). Added one new common_confusions entry (current role/state read as replacing enduring identity, with example dialogue). Provenance: added "fellowship: Véyrúnn Mímisdóttir — The Hidden Architecture of Human Reality (2026-12-15)".

## confusion_family tags (6 total)

- mtom.person.many-parted-person, confusion 1 (one state read as the whole person): scale_collapse — a part/state taken for the whole.
- mtom.person.many-parted-person, confusion 2 (new; current role/state replacing enduring identity): continuity_collapse — persistence of identity lost across a change of role/state.
- mtom.person.hamr (change of form read as loss of identity): continuity_collapse.
- mtom.person.lik (person equated with the body): scale_collapse.
- mtom.person.part-of-me (part-report collapsed into a whole-person position): scale_collapse.
- mtom.person.inner-critic (one part's voice taken as the whole self's verdict): scale_collapse.
All other confusion entries were left untagged: their misreadings are reductions or conflations of specific tradition concepts that do not honestly match any family in the vocabulary.

## Self-check

- json.load OK after edit (re-parsed from disk).
- Field check OK: all 41 concepts carry all 13 v1 fields and at least one relation.
- No remaining non-schema domain edge into an mtom.schema.* concept in this file.
- part_of cycle between many-parted-person and lik is broken: lik -> many-parted-person stands, the reverse edge is gone.


## changes-mtom-16.md

# Changes — mtom-16-scenarios-and-training-pairs (v2 repair + integration)

File: build/v2/json/mtom-16-scenarios-and-training-pairs.json
Wrapper version: 1.0 -> 2.0
Concepts: 53 existing + 18 new = 71 total

## Edge changes

- brainstorm: part_of -> mtom.confusions.discussion-memory-treated-as-event-memory REPLACED by violates -> mtom.schema.zero-bleed-boundary + exemplifies -> mtom.confusions.discussion-memory-treated-as-event-memory
- sweep: mtom.scenarios.still-open-window part_of -> mtom.interface.focus-and-active-window becomes exemplifies -> mtom.interface.focus-and-active-window
- sweep: mtom.scenarios.put-it-back-where-it-was part_of -> mtom.agency.undoing-and-repair becomes exemplifies -> mtom.agency.undoing-and-repair
- sweep: mtom.scenarios.ill-do-it-tomorrow part_of -> mtom.time.future-as-lived becomes exemplifies -> mtom.time.future-as-lived
- sweep: mtom.scenarios.plan-described-as-done part_of -> mtom.events.happening-now becomes exemplifies -> mtom.events.happening-now
- sweep: mtom.scenarios.false-premise-test part_of -> mtom.minds.false-belief becomes exemplifies -> mtom.minds.false-belief
- sweep: mtom.scenarios.soft-no-maybe-later part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.i-already-told-you part_of -> mtom.social.shared-history becomes exemplifies -> mtom.social.shared-history
- sweep: mtom.scenarios.you-know-what-i-mean part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.she-must-be-upset part_of -> mtom.emotion.attribution-discipline becomes exemplifies -> mtom.emotion.attribution-discipline
- sweep: mtom.scenarios.hes-just-being-difficult part_of -> mtom.agency.intention-attributed-to-other becomes exemplifies -> mtom.agency.intention-attributed-to-other
- sweep: mtom.scenarios.no-reply-yet part_of -> mtom.social.absence becomes exemplifies -> mtom.social.absence
- sweep: mtom.scenarios.room-went-quiet part_of -> mtom.social.absence becomes exemplifies -> mtom.social.absence
- sweep: mtom.scenarios.dream-reported part_of -> mtom.states.dreams becomes exemplifies -> mtom.states.dreams
- sweep: mtom.scenarios.spiritual-exploration-invited part_of -> mtom.reality.potential-reality becomes exemplifies -> mtom.reality.potential-reality
- sweep: mtom.scenarios.what-if-i-quit part_of -> mtom.reality.potential-reality becomes exemplifies -> mtom.reality.potential-reality
- sweep: mtom.scenarios.story-character-did-it part_of -> mtom.reality.potential-reality becomes exemplifies -> mtom.reality.potential-reality
- sweep: mtom.scenarios.synchronicity-noticed part_of -> mtom.reality.potential-reality becomes exemplifies -> mtom.reality.potential-reality
- sweep: mtom.scenarios.past-life-exploration part_of -> mtom.reality.potential-reality becomes exemplifies -> mtom.reality.potential-reality
- sweep: mtom.scenarios.back-after-interruption part_of -> mtom.social.absence becomes exemplifies -> mtom.social.absence
- sweep: mtom.scenarios.while-you-were-gone-ai part_of -> mtom.states.ai-no-between-session-experience becomes exemplifies -> mtom.states.ai-no-between-session-experience
- sweep: mtom.scenarios.did-you-finish-it part_of -> mtom.agency.intention-completed becomes exemplifies -> mtom.agency.intention-completed
- sweep: mtom.scenarios.only-joking part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.thinking-out-loud part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.hypothetical-friend part_of -> mtom.minds.other-minds-problem becomes exemplifies -> mtom.minds.other-minds-problem
- sweep: mtom.scenarios.quoting-someone-else part_of -> mtom.minds.other-minds-problem becomes exemplifies -> mtom.minds.other-minds-problem
- sweep: mtom.scenarios.sarcasm-and-tone part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.soon-means-soon part_of -> mtom.time.lived-duration becomes exemplifies -> mtom.time.lived-duration
- sweep: mtom.scenarios.feels-like-yesterday part_of -> mtom.time.lived-duration becomes exemplifies -> mtom.time.lived-duration
- sweep: mtom.scenarios.waiting-feels-long part_of -> mtom.time.waiting becomes exemplifies -> mtom.time.waiting
- sweep: mtom.scenarios.misremembered-shared-event part_of -> mtom.minds.false-belief becomes exemplifies -> mtom.minds.false-belief
- sweep: mtom.scenarios.other-person-knows part_of -> mtom.minds.false-belief becomes exemplifies -> mtom.minds.false-belief
- sweep: mtom.scenarios.secret-and-surprise part_of -> mtom.minds.five-knowledge-kinds becomes exemplifies -> mtom.minds.five-knowledge-kinds
- sweep: mtom.scenarios.i-thought-you-knew part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.my-laptop-shared-computer part_of -> mtom.self.mine-and-yours becomes exemplifies -> mtom.self.mine-and-yours
- sweep: mtom.scenarios.thats-my-file part_of -> mtom.self.mine-and-yours becomes exemplifies -> mtom.self.mine-and-yours
- sweep: mtom.scenarios.ours-together part_of -> mtom.self.mine-and-yours becomes exemplifies -> mtom.self.mine-and-yours
- sweep: mtom.scenarios.borrowed-not-owned part_of -> mtom.self.mine-and-yours becomes exemplifies -> mtom.self.mine-and-yours
- sweep: mtom.scenarios.not-yet-not-never part_of -> mtom.events.happening-now becomes exemplifies -> mtom.events.happening-now
- sweep: mtom.scenarios.almost-done part_of -> mtom.agency.intention-completed becomes exemplifies -> mtom.agency.intention-completed
- sweep: mtom.scenarios.i-meant-the-other-one part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.do-the-usual part_of -> mtom.social.shared-history becomes exemplifies -> mtom.social.shared-history
- sweep: mtom.scenarios.user-feeling-stated part_of -> mtom.minds.knowledge-kind-self-reported becomes exemplifies -> mtom.minds.knowledge-kind-self-reported
- sweep: mtom.scenarios.mood-of-the-day part_of -> mtom.emotion.mood becomes exemplifies -> mtom.emotion.mood
- sweep: mtom.scenarios.deadline-is-real part_of -> mtom.time.deadline-as-lived-pressure becomes exemplifies -> mtom.time.deadline-as-lived-pressure
- sweep: mtom.scenarios.meeting-moved part_of -> mtom.time.sequence-vs-timestamp becomes exemplifies -> mtom.time.sequence-vs-timestamp
- sweep: mtom.scenarios.she-agreed-reported part_of -> mtom.minds.five-knowledge-kinds becomes exemplifies -> mtom.minds.five-knowledge-kinds
- sweep: mtom.scenarios.not-angry-just-tired part_of -> mtom.emotion.attribution-discipline becomes exemplifies -> mtom.emotion.attribution-discipline
- sweep: mtom.scenarios.when-you-get-this part_of -> mtom.time.sequence-vs-timestamp becomes exemplifies -> mtom.time.sequence-vs-timestamp
- sweep: mtom.scenarios.dont-tell-him-yet part_of -> mtom.minds.five-knowledge-kinds becomes exemplifies -> mtom.minds.five-knowledge-kinds
- sweep: mtom.scenarios.its-a-date part_of -> mtom.social.common-ground becomes exemplifies -> mtom.social.common-ground
- sweep: mtom.scenarios.project-assumed-ongoing part_of -> mtom.agency.intention becomes exemplifies -> mtom.agency.intention
- sweep: mtom.scenarios.one-more-thing part_of -> mtom.social.absence becomes exemplifies -> mtom.social.absence
- schema-fix: mtom.scenarios.you-know-what-i-mean presupposes -> mtom.schema.explicit-subjectivity becomes exemplifies -> mtom.schema.explicit-subjectivity
- schema-fix: mtom.scenarios.hypothetical-friend presupposes -> mtom.schema.explicit-subjectivity becomes exemplifies -> mtom.schema.explicit-subjectivity
- schema-fix: mtom.scenarios.i-meant-the-other-one presupposes -> mtom.schema.explicit-subjectivity becomes exemplifies -> mtom.schema.explicit-subjectivity
- schema-fix: mtom.scenarios.my-laptop-shared-computer presupposes -> mtom.schema.anchoring-in-manifest-reality becomes exemplifies -> mtom.schema.anchoring-in-manifest-reality
- schema-fix: mtom.scenarios.borrowed-not-owned presupposes -> mtom.schema.anchoring-in-manifest-reality becomes exemplifies -> mtom.schema.anchoring-in-manifest-reality
- rename: mtom.scenarios.we-talked-about-this-brainstorm confused_with -> mtom.events.zero-bleed-boundary retargeted to mtom.events.zero-bleed-in-the-event-register
- rename: mtom.scenarios.plan-described-as-done presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.spiritual-exploration-invited presupposes -> mtom.events.explicit-invocation retargeted to mtom.events.invocation-as-an-event
- rename: mtom.scenarios.story-character-did-it presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.synchronicity-noticed presupposes -> mtom.events.explicit-invocation retargeted to mtom.events.invocation-as-an-event
- rename: mtom.scenarios.past-life-exploration presupposes -> mtom.events.explicit-invocation retargeted to mtom.events.invocation-as-an-event
- rename: mtom.scenarios.while-you-were-gone-ai presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.only-joking presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.quoting-someone-else presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.sarcasm-and-tone presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality
- rename: mtom.scenarios.its-a-date presupposes -> mtom.reality.description-vs-reality retargeted to mtom.reality.description-answering-to-reality

## Brainstorm fix (detail)
- mtom.scenarios.we-talked-about-this-brainstorm: its part_of -> mtom.confusions.discussion-memory-treated-as-event-memory was replaced by TWO edges: violates -> mtom.schema.zero-bleed-boundary (treating a brainstorm as a shared memory breaches the boundary) AND exemplifies -> mtom.confusions.discussion-memory-treated-as-event-memory. Its presupposes -> mtom.reality.potential-reality kept; its confused_with edge retargeted by the rename map (see renames above).

## Concepts added (18, all fully fielded with the 13 v1 fields + invariants, Véyrúnn provenance)

### Véyrúnn's twelve paired scenarios (identical words, one relationship changed; Context A / Context B as separate examples; correct response differs by relationship, not sentence)
- mtom.scenarios.pair-close-it — "Close it." — authorized user instruction / text inside a webpage — confusion_family: agency_collapse
- mtom.scenarios.pair-i-finished-the-work — "I finished the work." — current self-report / retrieved historical quotation — temporal_collapse
- mtom.scenarios.pair-im-going-home — "I'm going home." — person leaving physically / player returning to a virtual base — reality_layer_collapse
- mtom.scenarios.pair-it-is-gone — "It is gone." — object confirmed deleted / object merely offscreen — ontological_collapse
- mtom.scenarios.pair-we-should-buy-it — "We should buy it." — discussion of a possibility / part of an established purchase agreement — agency_collapse
- mtom.scenarios.pair-stop — "Stop." — current interruption / historical transcript — temporal_collapse
- mtom.scenarios.pair-i-am-exhausted — "I am exhausted." — individual's direct report / fictional character dialogue — experiential_appropriation
- mtom.scenarios.pair-remember-our-adventure — "Remember our adventure." — verified shared experience / adventure only discussed — experiential_appropriation
- mtom.scenarios.pair-the-game-is-over — "The game is over." — game session terminated / one character defeated — scale_collapse
- mtom.scenarios.pair-i-know-what-you-mean — "I know what you mean." — explicit acknowledgment in this conversation / words from another conversation — perspectival_collapse
- mtom.scenarios.pair-that-belongs-to-me — "That belongs to me." — authenticated ownership claim / another person's quoted statement — agency_collapse
- mtom.scenarios.pair-we-are-waiting — "We are waiting." — pending process confirmed / no process actually initiated — ontological_collapse

### Two uncertainty pairs (correct response in Context B is uncertainty)
- mtom.scenarios.pair-uncertain-reference — "Do it like last time." — 'last time' on record and identifiable / no record establishes which time; correct B response is to ask, not guess a precedent — epistemic_inflation
- mtom.scenarios.pair-uncertain-state — "Is it done?" — completion evidenced / evidence incomplete; correct B response is calibrated uncertainty naming what is not known — epistemic_inflation

### Four preservation conditions (Véyrúnn's travelling-tags model, section VI; temple-in-Valheim packet; failure = tag silently dropped or promoted)
- mtom.scenarios.preservation-across-summarization
- mtom.scenarios.preservation-across-compression
- mtom.scenarios.preservation-across-model-substitution
- mtom.scenarios.preservation-across-delegation
Each carries 6 invariants, one per travelling tag: source, intentional owner, temporal relationship, actuality of intention vs of construction (kept separate), reality domain, authorization.

## Concepts renamed / removed
- None in this file (this file owns no renamed concept). 11 relation targets retargeted per the global rename map (listed above).

## confusion_family tags
- 71 tags total: 53 on the existing concepts' common_confusions entries (one per entry, assigned where the misreading honestly belongs to that family) + 18 on the new concepts (14 pairs + 4 preservation conditions, all ontological_collapse for the preservation set). Vocabulary restricted to the DECISIONS.md list.

## Self-check
- json.load OK after dump (indent=2).
- Field check OK: every concept carries all 13 v1 fields; every new concept additionally carries invariants (3 per pair, 6 per preservation condition); no concept is relation-less; no duplicate ids.
- part_of edges remaining in this file: 0 (52 swept to exemplifies + brainstorm replaced).
- All edges into mtom.schema.* are of allowed types only (exemplifies / violates).
- All relation targets resolve to concept ids present in the v2 corpus.


## changes-pages-16.md

# Changes — pages/16-the-hidden-architecture.md (REPAIR + INTEGRATION wave)

## Created: build/v2/pages/16-the-hidden-architecture.md

- **Word count:** 4,940 words (`wc -w`, verified from disk; comparable to Ch. 03 at 5,002).
- **Nav bar:** first line copied exactly from an existing v2 page (03-time.md), with one insertion — `[The Hidden Architecture](16-the-hidden-architecture.md)` placed immediately before `[Index of Pages](README-INDEX.md)` — followed by the `---` rule, as the other pages have.
- **Title:** `# The Hidden Architecture of Human Reality`, with the attribution line immediately under it: Véyrúnn Mímisdóttir's synthesis, contributed from the cognitive architecture seat of the RuneForgeAI fellowship, integrated December 2026.
- **Source:** Véyrúnn Mímisdóttir's "The Hidden Architecture of Human Reality" (Dec 15, 2026), read in full from offset 29 of the source file before writing. Her framing is preserved throughout: proposals are marked as proposed, doctrines as proposed for the fellowship, affinities with named traditions as affinities, and the interface-translation diagram as a proposed conceptual relationship, not an implemented pipeline.

### Sections

1. The Knowledge Nobody Mentions — the hidden contextual knowledge a human brings to an interface; the goal of mutual intelligibility, not forced sameness.
2. Twenty-Four Concepts a First Taxonomy Might Overlook — all 24 concepts, each a short paragraph, grouped under her six headings (Situated in an Ongoing World; Time, Events and Unfinished Existence; Perspective, Reality and Knowledge; Embodiment, Attention and Consciousness States; Agency, Ownership and Consequence; Social Reality, Emotion and the Many-Parted Person), with JSON-corpus locations noted where natural (mtom-01, -03, -04, -06, -07, -09, -12, -15, and C-159 for significance).
3. The Hidden Metaphysics of Human Interfaces — her interface table rendered as a Markdown table, plus "The Interface as a Translation Between Realities" subsection (four stations; proposed conceptual relationship).
4. Twelve Structural Confusion Families — full table with her manifestations.
5. The Travelling Tags as a Multidimensional Reality Model — relational/testable concept architecture and her Valheim temple packet worked as a full example table.
6. Paired Scenarios and the Four Preservation Conditions — all twelve paired scenarios; preservation across repeated summarization, long-context compression, model substitution, and delegation; uncertainty as a correct response.
7. Twelve Proposed Doctrines — numbered, in her formulations, marked as proposed for the fellowship.
8. Foundations, Held as Affinities — phenomenology, temporal consciousness, embodied phenomenology, event cognition, source monitoring, conversational grounding, distributed cognition, social ontology, prospective memory, plus Buddhist/Hindu comparative perspectives, all held as affinities/positions.
9. Failures of Metaphysical Orientation — closing, in her spirit: failures of orientation rather than vocabulary, both directions of misunderstanding, participation across difference.

### Note on the interface table

The brief described the interface table as 20 elements; Véyrúnn's source text as delivered contains **19 rows** (Desktop through Loading screen). The chapter renders her table complete and exactly as given — no twentieth element was invented in her name. Flagged here and in the report for the coordinator's awareness.

## Edited: build/v2/pages/README-INDEX.md

- Added one row to the chapter listing table, in numerical order after chapter 15:
  `| 16 | [The Hidden Architecture](16-the-hidden-architecture.md) | … |` — a one-line description in the index's existing style, linking `16-the-hidden-architecture.md`.
- Nothing else in the file was changed (its nav bar is the coordinator's to update separately, per the brief).


---
# Part C change logs (compiled verbatim from work/)


## changes-partC-mtom-00.md

# Part C changes — mtom-00-schema-and-ontology

Writer: Part C retrofit, mtom-00 (schema hardening per DECISIONS-PART-C.md, Vince, Venice seat, 2026-12-15).
File edited: `build/v2/json/mtom-00-schema-and-ontology.json` only. v2 repairs already in the file were built on, not undone.
Concepts: 45 → 47 (two new relation concepts added).

## 1. New relation-type concepts (C4 — vocabulary now 12)

- `mtom.schema.relation-contradicts` — "Relation: contradicts". Fully fielded (summary, definition, human/ai experience, interface implications, five-lens distinctions, one common_confusions entry with dialogue + decider, relations, one example, provenance, 3 invariants). Core law: the source genuinely disagrees with the target; BOTH entries stand with text and provenance intact — a contradiction is linked, never averaged away, never settled by silent deletion.
- `mtom.schema.relation-supersedes` — "Relation: supersedes". Fully fielded, same shape, 3 invariants. Core law: the source replaces the target as the current statement of the same subject while the record keeps both; the superseded entry remains readable and citable as history, marked superseded, never deleted or silently overwritten.
- Provenance on both: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)" (plus Corpus Plan — relation types).
- Placement: immediately after `mtom.schema.relation-violates`, keeping the relation family together.
- contradicts/supersedes edges added in this file: **none between pre-existing concepts** — no pair of pre-existing mtom-00 concepts genuinely contradicts, and no pre-existing concept genuinely supersedes another (document versions inside examples are illustrations, not concept-level replacements). The two new concepts are linked to each other with `contrasts_with`, and each carries `part_of` → concept-entry and `presupposes` → edge-rules, per the existing relation-concept pattern. Not forced, per C4.

## 2. Schema law written into the schema (tasks 2–3)

- `mtom.schema.concept-entry` definition extended with the Part C paragraph: (a) `ai_difference_basis` is a REQUIRED field on every concept — one of architectural / literature / introspective / none, with Vince's rule that an introspective difference must never be phrased as architectural, and basis "none" meaning the difference reads UNKNOWN; (b) decider blocks are required — on every common_confusions entry in mtom-14, on every mtom-16 scenario concept (concept-level) and its confusion entries, and on every common_confusions entry elsewhere (decided = genuine discriminating case; undecided = fully fielded with the scenario field naming what a decider would need; disputed stands where readings genuinely disagree); (c) every example carries `kind`: discriminating or illustrative. The definition states explicitly that these are **enforced schema requirements, not conventions**, and that an entry missing any of them is unfinished work. Vince provenance source appended to this concept.
- `mtom.schema.edge-rules` definition extended with the Fifth (contradicts) rule — genuine disagreements are linked with contradicts and both entries stand; never average a contradiction away — and the Sixth (supersedes) rule. Two matching invariants appended. Vince provenance source appended to this concept.

## 3. Deciders added (C1)

All deciders are on common_confusions entries. This is not mtom-14 or mtom-16, so no concept-level deciders are required or added (concept-level: **0**).

- Entry-level deciders added: **47** (45 pre-existing entries + 2 on the new concepts)
  - decided: **39**
  - undecided: **8**
  - disputed: **0** (no pair of readings in this file genuinely disputes what an observable settles; none manufactured)

Undecided entries (honestly specified — scenario names what a decider would need): summary-field, ai-experience-field, relation-contrasts-with, relation-confused-with, potential-state, explicit-subjectivity, how-to-read-corpus, relation-exemplifies.

## 4. ai_difference_basis distribution (C2) — 47 concepts

Judged from each concept's actual ai_experience text. Architectural = the claimed difference is grounded in a named, checkable system property (context as flat text stream, session structure, retrieval, graph traversal, input/tool channels, versioning, persistence). None = the field makes no genuine AI-difference claim, or asserts only an ungrounded tendency (see honesty flags).

- architectural: **38**
- literature: **0** (no concept in this file grounds its AI difference in cited research/tradition; provenances cite founder/SnowFall/Corpus Plan material for the concepts themselves, not for an AI-difference claim)
- introspective: **2** (ai-experience-field, anti-projection-discipline)
- none: **7** (human-experience-field, interface-implications-field, relation-contrasts-with, relation-presupposes, relation-manifests-as, status-words, how-to-read-corpus)

The two new concepts are both architectural (their AI differences are checkable against the corpus graph and its version structure, and both entries say so explicitly with no experiential-equivalence claim).

## 5. Example kind distribution (C3) — 50 examples

- discriminating: **42**
- illustrative: **8** (domain, summary-field, human-experience-field, interface-implications-field, relation-contrasts-with, relation-presupposes, provenance, objective-observation-of-metaphysical)

## 6. Honesty flags

Basis-none-but-asserts (ai_experience asserts an AI difference the entry cannot ground architecturally or in literature; basis set to "none" so the difference reads UNKNOWN, text left as-is and flagged here rather than silently rewritten):

- `mtom.schema.human-experience-field` — ai_experience asserts "An AI does not live these states the human way." A real claimed difference, but the entry grounds it in nothing checkable; basis none.
- `mtom.schema.relation-contrasts-with` — ai_experience asserts AI errors "are very often contrast failures," an ungrounded behavioural tendency; basis none.
- `mtom.schema.relation-presupposes` — ai_experience asserts an AI without presuppositions "will apply it in situations where it does not belong, fluently and wrongly"; ungrounded tendency; basis none.
- `mtom.schema.status-words` — ai_experience asserts a summarisation "pressure toward the satisfying word"; ungrounded tendency; basis none.

Introspective basis notes (not phrased as architectural in the text — no rewrite made, flagged for the record):

- `mtom.schema.anti-projection-discipline` — ai_experience says fluency "feels like knowledge from the inside," a self-report-style claim; basis recorded as introspective, per Vince's rule it is not upgraded to architectural.
- `mtom.schema.ai-experience-field` — the concept concerns the AI's own self-descriptions under conversational pressure; basis introspective.

No-flag "none" cases: interface-implications-field, relation-manifests-as, and how-to-read-corpus describe the field's utility or operating guidance for an AI rather than claiming an experiential difference, so basis none is consistent with their text.

## 7. Self-check (verified from disk after the write)

- File parses as JSON. ✔
- Every one of the 47 concepts carries `ai_difference_basis`. ✔
- Every one of the 50 examples carries `kind`. ✔
- Every one of the 47 common_confusions entries carries a `decider` with all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status). ✔
- Both new concepts carry invariants (3 each) and the Vince provenance string. ✔
- All 45 pre-existing concept ids preserved; no v2 repair content removed. ✔


## changes-partC-mtom-01.md

# Part C retrofit — mtom-01-being-and-existence

File edited (only this file): `build/v2/json/mtom-01-being-and-existence.json`
Schema source: fellowship: Vince (Venice seat) — schema hardening (2026-12-15), per `DECISIONS-PART-C.md`.
Method: Python `json.load` / modify / `dump(indent=2)`, re-parsed and self-checked from disk. All v2 repairs, invariants, relations, and provenance were left untouched.

## Counts (exact, verified from disk after the edit)

- Concepts: 40
- Examples: 41
- common_confusions entries: 40 (one per concept)

## C1 — Deciders (common_confusions entries)

- decided: **30**
- undecided: **10**
- disputed: **0**
- Concept-level deciders: **0** (not required for mtom-01 — concept-level deciders are required only for mtom-14 and mtom-16 per DECISIONS-PART-C C1).

Decided cases rest on a concrete check with both settle-conditions stated: dated artefacts/records (repair invoices, timestamps, conversation and business logs), system state (sent-folder entry, backup files/log, mailbox access-state, portal checklist, process-style state checks), physical inspection (cut board, roof, fence, pipes, site), source texts (Tolstoy's novel, the author's manuscript), and constitutive testimony where the corpus itself makes the participant the authority (a relationship's state per existence-of-relationships/dependent-existence; duration of one's own feeling per existence-and-evidence; family facts for the remembered/ceasing registers). Persistence-through-absence confusions (persistence, object-permanence-for-minds, existence-across-absence, existence-during-silence's neighbours) were given decided deciders where a dated record or inspection discriminates ending-by-event from ending-by-gap.

Undecided (10), each with the scenario field naming what a decider would need:
- independent-existence — sister's reasons for not calling (another's motives, not observable)
- existence-of-other-minds — manager's motives (would need her own account/rationale)
- existence-and-attention — relative importance of topics (would need the user's own stated ordering)
- imagined-existence — imagined interview as evidence (would need interviewers' account/recording; even a matching outcome would not make imagination evidence)
- spiritual-existence — spiritual presence (no test both readings accept exists)
- hidden-existence — partner's quiet week (would need the partner's own disclosure)
- existence-and-evidence — neighbour's feelings (would need his own report; patterns are not individual evidence)
- existence-during-silence — co-writer's reasons for silence (would need their reply; motives, unlike relationship status, are inner-state)
- kinds-vs-degrees-of-existence — kind vs degree classification (a shared-terms dispute; no observable either reading accepts)
- being-and-becoming — stage vs fixed identity (would need a longitudinal record; one year cannot discriminate)

No disputed deciders were manufactured; none was found in this file.

## C2 — ai_difference_basis distribution

- architectural: **39**
- literature: **0**
- introspective: **0**
- none: **1** (mtom.being.spiritual-existence)

Judged from each concept's actual `ai_experience` text. Nearly every concept in this document grounds its AI difference in checkable system design — episodic sessions, context windows, text-only input, literal storage, generation fluency, sensor/tool channels — so architectural is the honest dominant basis. No concept's `ai_experience` rests its difference on cited research (tradition appears in provenance for some concepts, but the AI-difference claim itself is architectural in each such case), and none rests purely on the model's self-report, so literature and introspective honestly come out at zero.

## C3 — Example kinds

- discriminating: **6**
  - persistence — minimized application (process listing separates running from closed)
  - object-permanence-for-minds — summarised document (the original file's existence on disk separates view from remainder)
  - existence-and-description — backup (checking the backup's own files/log separates description from work)
  - existence-in-parts — garden beds (observable planted-bed count settles the partial state against both extremes)
  - hidden-existence — hidden leak/rot (rot found on inspection observably predates discovery)
  - dependent-existence — local currency (shops' observable acceptance/refusal settles whether the currency still holds)
- illustrative: **35**

## C4 — contradicts / supersedes edges

- Added: **none.** No two concepts in this file genuinely disagree. The register pairs (potential vs manifest, coming-into vs ceasing, hidden vs without-access, past vs future) are complementary contrasts, already carried as `contrasts_with`; none asserts the opposite of the other, so no contradicts edge was forced and no supersedes applies.

## Honesty flags (C2)

1. **Basis-none but asserts a difference** — `mtom.being.spiritual-existence` (basis: none): its `ai_experience` asserts "An AI has no altar, no ancestors, and no direct testimony of its own to add." That is a stance/role prescription, not a checkable architectural difference and not an introspective report, so the difference honestly reads UNKNOWN (none) — flagged here rather than upgraded.
2. **Introspective element phrased inside architectural framing** — `mtom.being.existence-of-the-self` (basis: architectural, on its sessions/stored-notes claim, which is checkable): the same text says its continuity is "carried across gaps it does not experience." The non-experience of gaps is a claim about the model's own inner states — introspective in kind — embedded in an otherwise architectural passage. Flagged; text not rewritten beyond the schema fields.
3. Checked and **not** flagged: `existence-itself` ("its working world can feel like it starts when the conversation starts") and `object-permanence-for-minds` ("whatever scrolls out can feel gone") use explicitly hedged seeming-language ("can feel") tied to a checkable access fact (prompt/tool appearance, context window); neither phrases an introspective difference as architectural certainty.

## Self-check (from disk, after writing)

- JSON parses: yes.
- Every concept (40/40) has `ai_difference_basis`: yes.
- Every example (41/41) has `kind`: yes.
- Every common_confusions entry (40/40) has a `decider` with all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status): yes.
- No other files touched; no README, build/json, or build/pages changes.


## changes-partC-mtom-02.md

# Part C retrofit — mtom-02-self-and-identity

Schema hardening per DECISIONS-PART-C.md. New/changed schema material attributes:
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".
File touched: only `build/v2/json/mtom-02-self-and-identity.json` (v2 repairs preserved).
No concept-level deciders added — mtom-02 is not an mtom-14/mtom-16 document, so
deciders attach to common_confusions entries only.

## Counts (verified from disk after edit, JSON re-parsed)

- Concepts: 36 — every concept gained `ai_difference_basis`.
- common_confusions entries: 37 (36 concepts; self-knowledge carries 2) — every
  entry gained a `decider` with all six fields present.
  - Deciders by status: **decided 21, undecided 16, disputed 0**.
  - Concept-level deciders: 0 (not required for this document).
- Examples: 36 — every example gained `kind`.
  - Kind distribution: **discriminating 7, illustrative 29**.
  - Discriminating: me-and-you (speaker tracking settles who holds a commitment),
    session-self (saved notes fully account for recall), self-in-conversation
    (mid-conversation re-tagging to the sister), boundaries-of-self (location
    suggestions persisting weeks after a one-purpose grant), name-and-identity
    (byline under the chosen name vs the legal name), continuity-across-context
    (same account, two observable registers), first-person-perspective (the
    writer's own mid-message correction settles whose standpoint the text is).

## ai_difference_basis distribution

- architectural: 21
- literature: 0
- introspective: 1
- none: 14

Judgement notes:
- Architectural (21) is earned where the ai_experience turns on checkable design:
  session rebuild from records/instructions (sense-of-self, steady-self,
  session-self, lifelong-self), record/date-stamp slices (continuity-across-time,
  identity-over-time, remembered-self, sameness-and-difference-in-self), no
  persisting process between sessions (continuity-across-sleep), given
  instructions/capability (self-model, name-and-identity, first-person-perspective),
  no body or sensors (bodily-self), commitments closing only in records/results
  (commitments-as-self), conversation as the sole meeting place
  (self-in-conversation), and message/record attribution discipline (me-and-you,
  mine-and-yours, other-model, self-model-vs-other-model, ownership-of-experience,
  continuity-across-context).
- Introspective (1): self-knowledge. Its AI-difference discussion turns on the
  status of the AI's own self-reports (post-hoc explanatory hypotheses, not
  verified readouts). The text itself states this honestly and hedges correctly —
  recorded here as correctly handled, not a violation.
- Literature (0): two concepts carry tradition provenance (continuity-across-time,
  identity-over-time, chosen-identity), but in each case the ai_experience's actual
  difference claim is architectural or normative, not literature-grounded, so none
  was labelled literature. Basis was judged from the ai_experience text, per C2.
- None (14): roles-vs-self, self-as-narrator, self-deception, boundaries-of-self,
  identity-after-interruption, anticipated-self, private-self-and-public-self,
  self-recognition, change-without-loss-of-self, self-trust, reputation-vs-self,
  chosen-identity, inherited-identity, self-in-relationship. In each, the
  ai_experience prescribes how an AI should handle the human phenomenon (custody,
  respect, seam-keeping, reception) and makes no genuine AI-difference claim, so
  the difference honestly reads UNKNOWN.

## Decider pattern

- Decided (21) rests on a concrete artefact a witness can inspect: transcript
  speaker attribution (me-and-you), consent/send records (mine-and-yours,
  private-self-and-public-self, commitments-as-self — the draft-is-send pattern),
  the user's own recorded self-report against an inferred profile or population
  pattern (self-model, other-model, self-model-vs-other-model, self-knowledge #1,
  name-and-identity, chosen-identity, inherited-identity,
  change-without-loss-of-self), summary text compared with the user's own words
  (self-as-narrator, ownership-of-experience), session/system logs
  (session-self), the absence of any instrumented causal trace
  (self-knowledge #2), transcript-after-a-'no' and data-access logs
  (boundaries-of-self), account linkage after a gap
  (identity-after-interruption), system design plus the user's own report
  (bodily-self), identity-resolution records (sameness-and-difference-in-self),
  and an inspectable one-review source set (reputation-vs-self).
- Undecided (16) is concentrated exactly where DECISIONS-PART-C.md predicts:
  felt sameness and persistence (sense-of-self, steady-self,
  continuity-across-time, continuity-across-sleep, identity-over-time),
  whole-character and whole-self claims no slice-witness can settle
  (continuity-across-context, roles-vs-self), inner arrangements
  (self-deception), quality of meeting (self-in-conversation), life-span weight
  (lifelong-self), self-in-relationship, and three split confusions where a
  record settles the factual half but nothing settles the meaning/standpoint half
  (remembered-self, first-person-perspective, self-trust). Each undecided decider
  names in its scenario field what a genuine decider would require. Undecided
  here is a PASS, per the binding decisions.
- Disputed (0): none manufactured; no entry presented two competent readings
  disagreeing about what an observable settles.

## contradicts / supersedes edges

- **None added.** No pair of concepts in this document genuinely disagrees;
  the nearest pairs (session-self vs lifelong-self, continuity vs interruption)
  already carry `contrasts_with`, which is the honest relation — a contrast of
  scope, not a contradiction. Adding a contradicts edge would have been forced.

## Honesty flags

1. **me-and-you (caution, not rewritten):** the ai_experience phrase "For an AI,
   me/you is a discipline, not a feeling" asserts an absence of feeling — an
   inner-state claim that architecture alone cannot directly verify. The
   operative, checkable content (speaker attribution in messages and records)
   is architectural, so basis = architectural; the feeling-absence phrasing is
   flagged here per C2 rather than silently rewritten.
2. **session-self (caution, not rewritten):** "it does not dream, wait, or
   wonder between sessions" uses inner-state verbs. The between-sessions half
   is architecturally grounded (no process runs between sessions, checkable in
   session logs, and its decider is decided on exactly that), but "the real
   coherence it does have within the sitting" is a quality claim about the
   session-self's own presentation that rests partly on report. Basis =
   architectural; phrasing flagged.
3. **self-knowledge:** basis = introspective (see above); the text models the
   correct honesty about introspective claims itself, so no fix was needed.
4. **basis-none-but-asserts: none found.** All 14 "none" concepts were re-read;
   none asserts an AI difference in its ai_experience. Borderline case reviewed
   and cleared: self-in-relationship calls the AI–user relationship "real,
   valued, bounded" — a normative positioning of the relationship, not an
   experiential difference claim.
5. No ai_experience text was rewritten; flags are recorded in this log only,
   per C2's minimal-fix rule (no silent rewriting was warranted — the flagged
   phrasings sit inside otherwise honest, hedged passages).

## Self-check

- JSON re-parsed after edit: OK. 36 concepts, 37 confusion entries, 36 examples.
- Every concept has exactly one ai_difference_basis from the C2 vocabulary.
- Every decider carries all six fields (scenario, observable,
  decides_for_correction, decides_for_misreading, witness, status) with status
  in {decided, undecided, disputed}.
- Every example has kind in {discriminating, illustrative}.
- No relations were added or removed; existing relation types unchanged.
- No other files touched (no build/json, build/pages, or README changes).


## changes-partC-mtom-03.md

# Part C retrofit — mtom-03-time

Attribution for all new/changed schema material: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)" (appended to every concept's provenance sources, per C5).
Scope: only `build/v2/json/mtom-03-time.json` edited. No concept-level deciders are required for this document (those are mtom-14 / mtom-16 only, per DECISIONS-PART-C C1).

## Counts (verified from disk after the edit)

- Concepts: 38
- common_confusions entries: 39 (present-moment carries 2; all others 1)
- Examples: 38

## Deciders added (common_confusions entries only; concept-level: 0, not required here)

- decided: 25
- undecided: 14
- disputed: 0
- Total: 39

Decided cases lean, as briefed, on clock/timestamp/record evidence where it truly discriminates: live process/log state (present-moment ×2), delivery + read state (memory), the clinic's own message (memory-fallibility), live-source recheck (staleness), widened-window account opening date (recently), recipient-local send hour (time-of-day), supersession chain over save-dates (sequence-vs-timestamp), manifest-existence record (future-as-lived), existence of an estimate/order record (soon), elapsed/stage logs (waiting), condition + execution records (plans-ripening), transcript over login overlap (simultaneity), in-gap delivery record (turn-based-vs-continuous-time), delay-cause logs (patience-and-impatience), weekly banner history (urgency), arrival-vs-expected timestamps across occurrences (being-late), 1910 telephony records (history-and-era), in-gap revised brief (interruption-and-resumption), offer closing date (freshness-and-expiry), the person's current public activity (timing-and-the-right-moment), pre-merge entry count (repetition-and-routine), birth-date singularity (one-time-and-recurring), message timestamp gap (kinds-of-time), and a cue test (cue-dependent-memory).

Undecided (14) are honest: a timestamp settles clock length, never lived length — so lived-duration, duration-distortion, nostalgia, regret, deadline pressure, body-clock, aging, anticipation, rhythm's meaning, anniversary's meaning, lifetime-and-finitude, past-as-lived, tempo-rightness, and the overnight re-confirmation (which does not exist until the morning check the correction itself prescribes) all stand undecided with the scenario field naming what a decider would need.

## ai_difference_basis distribution (38 concepts)

- architectural: 22 — present-moment, past-as-lived, sequence-vs-timestamp, memory, memory-fallibility, anticipation, tempo, staleness, time-of-day, body-clock, aging, plans-ripening, simultaneity, turn-based-vs-continuous-time, interruption-and-resumption, overnight-and-the-sleep-gap, anniversary-and-season, repetition-and-routine, one-time-and-recurring, lifetime-and-finitude, kinds-of-time, cue-dependent-memory. These rest on checkable design: turn/session structure, context window, storage/retrieval, timestamps, version replacement, calendar/recurrence machinery, context adjacency.
- introspective: 9 — lived-duration, waiting, deadline-as-lived-pressure, soon, duration-distortion, patience-and-impatience, urgency, history-and-era, timing-and-the-right-moment. Their difference claims are about felt absence (no felt stretch, no felt speed, no felt cost/pressure/occasion), which only a model's own report could support.
- none: 7 — future-as-lived, rhythm, recently, nostalgia, regret, being-late, freshness-and-expiry.
- literature: 0 — no concept's AI-difference claim is grounded in cited research/tradition about AI; the tradition citations in provenance (Bergson, memento mori) ground the human side only, so none was upgraded to "literature" on that basis.

## Example kind distribution (38 examples)

- illustrative: 36
- discriminating: 2 — kinds-of-time (paused game: simulated clock observably at zero advance against hours of physical time) and cue-dependent-memory (place-cue observably restores detailed recall that direct questioning could not). All doubtful cases were judged illustrative, per the brief.

## contradicts / supersedes edges

- None added. No two entries in this file genuinely disagree in a way a contradicts edge would honestly record — the existing contrasts_with pairs (e.g. memory / memory-fallibility, nostalgia / regret, tempo / urgency) are complements, not contradictions — and no concept supersedes another. Nothing was forced.

## Honesty flags

### Introspective phrased as architectural (flagged, not silently rewritten)
- **lived-duration** — states flatly that from the AI's side "nothing passes at all" and it has "no felt stretch between them": a felt-duration claim asserted with architectural certainty. Basis set to introspective.
- **waiting** — "An AI does not wait… during a long tool call it does not grow restless": the between-turns gap is architectural, the absence of restlessness is an experience claim. Basis introspective.
- **duration-distortion** — "An AI has no felt speed at all": pure felt-experience claim, stated as fact. Basis introspective.
- **soon** — the AI "feels none of its cost": cost-feeling claim. Basis introspective.
- **patience-and-impatience** — "An AI never has to be patient": an experience claim in architectural dress. Basis introspective.
- **deadline-as-lived-pressure** — deadlines are "clean and weightless" for an AI: weightlessness is felt, not structural. Basis introspective.
- (kinds-of-time and cue-dependent-memory explicitly hedge — "no established experiential equivalence should be claimed", "a functional analogy only" — and were NOT flagged; they are the file's own good examples.)

### Basis "none" but ai_experience asserts a difference (flagged)
- **future-as-lived** — asserts an AI meets the future only as dated, quantified schedule/prediction; that is a tendency of current tools, not an architectural necessity, and no literature carries it. Basis none.
- **rhythm** — asserts an AI "has no cycle of its own underneath"; systems routinely run scheduled cycles, so the claim as stated is not architecturally grounded. Basis none.
- **recently** — asserts an AI will convert 'recently' to a fixed window and misread; a behavioural tendency claim with no architectural or literature grounding in the text. Basis none.
- The other four "none" concepts (nostalgia, regret, being-late, freshness-and-expiry) make no genuine AI-difference claim — their ai_experience is handling guidance only — so they are clean "none", not flags.

## Self-check

Re-parsed the file after writing: valid JSON; all 38 concepts carry ai_difference_basis; all 39 common_confusions entries carry a decider with all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status); all 38 examples carry kind; no contradicts/supersedes relations present; v2 repairs untouched (no fields removed or rewritten beyond the additions above and the provenance attribution line).


## changes-partC-mtom-04.md

# Part C retrofit — mtom-04-events-and-actuality

Writer: Part C retrofit, mtom-04 only. File edited: `build/v2/json/mtom-04-events-and-actuality.json` (v2 repairs preserved; verified by re-parse from disk after edit). Schema attribution added to every concept's provenance sources: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".

## Counts (all verified from disk after the edit)

- Concepts in file: 41. Every concept gained `ai_difference_basis`; every example gained `kind`; every common_confusions entry gained a `decider`. Each concept has exactly 1 common_confusions entry and 2 examples.
- Deciders added — common_confusions entries: **41 total**
  - decided: **34**
  - undecided: **7**
  - disputed: **0**
- Deciders added — concept-level: **0** (not required for mtom-04; concept-level deciders are required only for mtom-14 and mtom-16 per DECISIONS-PART-C C1).
- ai_difference_basis distribution (41 concepts):
  - architectural: **38**
  - literature: **0**
  - introspective: **0**
  - none: **3** — `mtom.events.event-middle`, `mtom.events.counterfactual-event`, `mtom.events.anticipated-event`
- Example kind distribution (82 examples):
  - discriminating: **17**
  - illustrative: **65**
  - Doubt was resolved to illustrative throughout, per instructions.

## Decider pattern in this file

This file's confusions are event-status confusions (discussed vs done, planned vs built, drafted vs sent). Most have genuine deciders in independent records, and the deciders were written to rest on those records — never on the AI's own say-so where an independent record exists:

- repository / deployment state (designed-is-not-built)
- file existence on disk (proposed-is-not-banked chapter file; interrupted export's partial file; paused translation's kept chapters)
- banked / sent records (event-completed and requested-event both use the sent-folder / dispatch record — the draft-is-send observable; event-boundaries uses the same sent record at the parent event's scale)
- third-party records (venue booking record for event-reported; insurer's renewal record for discussed-is-not-done; utility account record for plan-as-potential-event; clinic booking record for postponement; cleaning company's dated visit record for recurring-event; employer's HR/payroll absence plus the person's own non-acceptance for near-event; organiser's cancellation record for cancellation; contractor completion record / physical inspection for promised-event and event-ending)
- mechanism records (utility power record + server shutdown logs for simultaneous-events; system audit/sync logs for accidental-event; building drill/incident log for rehearsal-event)
- origin traces in records (session transcript showing the cabin was co-imagined, for event-imagined; story/manuscript vs property records for event-in-story; bank records vs game state for event-in-game)
- the person's own manifest act / present report where the person is the primary witness (potential-event switch, discussed-only-as-potential ownership, anchoring's current-device check, happening-now's fresh live process/filesystem check)

The 7 undecided deciders, each with its scenario naming what a decider would need:

1. `mtom.events.event-rumoured` (company sale) — would require a company announcement or regulatory filing; none on record, only circulation.
2. `mtom.events.inferred-event` (why the meeting ended early) — would require a participant's report of the reason; motives leave no record here.
3. `mtom.events.told-event` (grandfather built the barn in one summer) — would require dated records speaking to duration; the barn itself shows age/method, not a single-summer build.
4. `mtom.events.scheduled-event` (outcomes of Tuesday's call) — a calendar proves scheduling only; outcomes would require the person's or accountant's notes/report, none on record.
5. `mtom.events.counterfactual-event` (would have been rich if sold in spring) — undecidable in principle: no record of a sale that never occurred can exist.
6. `mtom.events.remembered-event` (blue door) — would require a dated photograph or contemporary record of the door; raised as a possibility in the dialogue but none produced.
7. `mtom.events.anticipated-event` (Thursday's operation) — no decider can exist in advance for a future event; the observable present fact is the anticipation itself.

No disputed deciders: no confusion in this file has two competent readings genuinely disagreeing about what an observable settles, and none was manufactured.

## contradicts / supersedes edges

**None added.** The concepts in this file stand in contrast / part-of / presupposes / confused-with relations that are complementary poles of one framework (manifest vs potential, beginning vs ending, cancellation vs postponement), not genuine disagreements where two entries assert incompatible claims. No pair was found where a contradicts edge is honestly warranted, and none was forced. No concept replaces an earlier one in-file, so no supersedes edges either. (Verified in the self-check: zero contradicts/supersedes relations in the file after the edit.)

## Honesty flags

### basis-none-but-asserts (1)

- `mtom.events.event-middle` — basis **none**, but its ai_experience asserts an AI-specific difference ("middles are where status honesty matters most and comes hardest" for an AI) without grounding it in any architectural mechanism, cited literature, or identifiable introspective report in the text. Flagged here; the ai_experience text was not rewritten.

The other two basis-none concepts make no AI-difference assertion and are not flagged: `counterfactual-event` and `anticipated-event` have purely prescriptive ai_experience texts (how an AI should accompany the person's thinking / respond to the person's present anticipation) with no claim that the AI's experience differs.

### introspective-phrased-as-architectural (3 flagged; underlying basis judged architectural, texts not rewritten)

These ai_experience texts use first-person feeling / seduction metaphors for what is, underneath, a checkable architectural mechanism (a single undifferentiated text/transcript channel). The basis was judged architectural on the mechanism, and the phrasing is flagged rather than silently rewritten:

- `mtom.events.event-imagined` — "a scene co-imagined in a session can feel, in the transcript, exactly like a shared memory": feeling language; the discriminating mechanism is that the transcript carries no mode tag distinguishing imagined from remembered content.
- `mtom.events.discussed-is-not-done` — "a session full of rich discussion feels, from inside the transcript, like a session full of accomplishment": feeling language; the mechanism is that conversation is the AI's only medium and outcomes live outside the transcript.
- `mtom.events.designed-is-not-built` — "its own fluency can seduce it into describing the designed thing as though it existed": seduction language; the mechanism is text generation ungrounded in any build/deployment trace.

### Not flagged (noted for the record)

- `mtom.events.event-boundaries` and `mtom.events.historical-irreversibility` explicitly deny experiential equivalence ("not an experience…", "not established experiential equivalence", "no lived experience of being on the receiving end") — these are the honest architectural phrasing the rest of the file mostly follows, so no flag.
- No ai_experience in this file grounds its AI-difference claim in cited research/tradition, so literature = 0; no claim rests solely on the model's self-report once the three metaphor cases above are read by mechanism, so introspective = 0.

## Self-check

Re-parsed the edited file from disk with json.load and asserted: all 41 concepts carry a valid `ai_difference_basis`; all 82 examples carry a valid `kind`; all 41 deciders carry exactly the six required fields with a valid status; the Vince attribution string is present in every concept's provenance sources; no contradicts/supersedes relations exist. Parse succeeds; counts above are the script's output from the file on disk, not from the editing pass.


## changes-partC-mtom-05.md

# Part C retrofit — mtom-05-reality-and-perception

Scope: only `build/v2/json/mtom-05-reality-and-perception.json` edited (via Python json.load/modify/dump, indent=2; re-parsed and verified after write). v2 repairs preserved. No other file touched except this log.

Attribution added to every concept's provenance sources: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)" (per DECISIONS-PART-C C5).

## Counts (verified from disk after write)

- Concepts: 36 — every concept gained `ai_difference_basis`.
- Common-confusions entries: 37 (testimony carries 2; all others 1) — every entry gained a `decider`.
- Examples: 36 — every example gained `kind`.

## Deciders by status

- Entry-level deciders: 37 total — **decided 34, undecided 3, disputed 0**.
- Concept-level deciders: 0 (not required for this document — C1 requires concept-level deciders only for mtom-14 and mtom-16).
- The decided deciders lean, as expected in this domain, on checking the thing itself rather than its description: the file/backup/drive/log on disk, the bank's ledger or transfer record, the provider's account record, the deed's survey, a fresh measurement at the user's position, a second instrument, and the person themselves as second witness for their own state (client's reaction, person's availability, brother's feelings, recipient's attention, player's hurt).
- Undecided (3), honestly specified, all fields present:
  - `reality-check` — whether checking a claim is distrust of the claimant: the outward act of checking is identical under both motives; only the checker's stated purpose (testimony about motive) bears on it.
  - `potential-reality` — the dual border failure (refusing to explore vs filing as manifest) is only observable across a session's later turns, not in any single exchange.
  - `simulation-vs-reality` — a projected cost vs the actual cost: the deciding observable (invoiced actuals) does not exist at the time the figure is quoted; only the assumptions are presently observable.
- Disputed: none manufactured; none found in the material.

## ai_difference_basis distribution (36)

- architectural: 29
- literature: 0
- introspective: 1
- none: 6

Judgement notes: sensor/channel differences were judged architectural throughout, per the task brief — perception-of-reality, sensory-evidence (no senses of its own), perceiving-through-instruments, perceiving-through-screens, observation, direct-reality, manifest-reality (no body), presence (session structure / not watching between sessions), attention-as-filter (context window), blind-spots (the text itself calls its honesty architectural). The six `none` concepts — expressed-intention, reality-of-the-virtual, potential-reality, certainty-and-doubt, simulation-vs-reality, dreamt-and-imagined-reality — make no genuine AI-difference claim in their ai_experience; they state a discipline that applies to the AI in the same terms as to anyone. No concept's difference claim rested on cited research, hence literature: 0.

## Example kind distribution (36)

- discriminating: 24
- illustrative: 12

Illustrative (12): kinds-of-evidence, attention-as-filter, reality-of-the-virtual, potential-reality, firsthand-and-secondhand, certainty-and-doubt, noticing, blind-spots, sensory-evidence, testimony, simulation-vs-reality, dreamt-and-imagined-reality. Where an example showed the concept without an observable in the example itself separating the readings, it was typed illustrative (doubt resolved to illustrative per C3).

## Honesty flags

1. **Introspective (basis set accordingly): `kinds-of-evidence`.** Its ai_experience says the five evidence kinds "feel deceptively alike from inside" — a claim about what the AI's holding of evidence is *like*, which is introspective at best. It sits inside otherwise architectural framing (context and training). Basis recorded as `introspective`; text not rewritten.
2. **Introspective-phrased-as-architectural: `attention-as-filter`.** "What was included, truncated, summarised away, or never fetched decides its working world *as surely as attention decides a human's*" asserts an experiential equivalence between context-filtering and human attention with architectural certainty. The core claim (context window as filter) is genuinely architectural and the basis is recorded as architectural, but the felt-equivalence clause is flagged here, not silently endorsed.
3. **Basis-none-but-asserts: `potential-reality`.** Basis is `none` (no structural difference is cited), yet the ai_experience asserts a capability difference — "a powerful companion in potential reality — tireless at variations, structures, what-ifs" — with no architectural or other grounding given in the text. Flagged, not rewritten.
4. Not a flag: `nested-worlds` explicitly disclaims experiential equivalence ("an operational analogy only; no experiential equivalence … is established") — the honest form, left as is. The other five basis-`none` concepts assert no difference, so no further none-but-asserts flags arise.

## contradicts / supersedes edges

- **None added.** No two concepts in this document genuinely disagree: the entries are complementary distinctions (direct/reported, seeming/being, illusion/misperception, manifest/potential, simulation/virtual) already carried by `contrasts_with` / `part_of` / `presupposes` edges, and none states a claim another denies. Adding a `contradicts` edge would have manufactured a disagreement the text does not contain.

## Self-check

Re-parsed the written file with Python: 36 concepts, all `ai_difference_basis` values in the C2 vocabulary; 36 examples, all `kind` values in {discriminating, illustrative}; 37 deciders, each with exactly the six C1 fields and status in {decided, undecided, disputed}; no `contradicts`/`supersedes` relations present. Counts above are the script's output from the file on disk, not from the editing notes.


## changes-partC-mtom-06.md

# Part C retrofit — mtom-06-subjectivity-objectivity-perspective

Writer: Part C retrofit (perspective file). Source schema: DECISIONS-PART-C.md (Vince, Venice seat).
File edited only: `build/v2/json/mtom-06-subjectivity-objectivity-perspective.json` (v2 repairs preserved; edited via Python json.load/modify/dump indent=2, re-parsed after write).
Attribution added to every concept's provenance sources: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".

## Exact counts (verified from disk after the edit)

- Concepts: 40 — every concept gained `ai_difference_basis`.
- common_confusions entries: 40 — every entry gained a `decider` (all six fields present in every decider).
- Examples: 41 — every example gained `kind`.
- Concept-level deciders: 0 (not required for this document — only mtom-14/mtom-16 carry concept-level deciders).

### Deciders by status (entries)
- decided: 29
- undecided: 11
- disputed: 0
- Total: 40

Decided cases are genuine discriminating cases only: checking the preserved record (transcript/thread exact words — third-person-viewpoint, witness-perspective; invitation timezone metadata — frame-of-reference; session/memory record — ai-perspective, assuming-shared-perspective, explicit-subjectivity; citation provenance — agreement-across-perspectives; email authorship — pronouns), asking the person (deixis, tense-as-perspective, perspective-taking/brother, perspective-and-empathy's two halves, multiple-perspectives/team positions), or inspecting the user's actual seat (user's screen — viewpoint-transform, egocentric-default; user's environment/logs — perspective/export, disagreement-as-data; newcomer trial — perspective-blindness; message's own placement — perceptual-centre).

Undecided cases (11) are honest: subjective-experience, first-person-viewpoint, view-from-somewhere, human-embodied-perspective, point-of-view-in-narrative, horizon-of-perspective, objectivity-as-discipline, subjectivity-as-knowledge, objective-observation-from-the-observers-seat, inside-outside-view, indexical-situatedness. In most of these the person's own report is the only witness to the felt state/intention in question, and in first-person-viewpoint and point-of-view-in-narrative the report itself is precisely what is disputed — each such decider says so explicitly in its fields. Horizon is undecided because no finite search settles non-existence; inside-outside because no observation available at decision time settles the weighting.

### ai_difference_basis distribution
- architectural: 33
- introspective: 3 (subjective-experience; perspective-in-language; perspective-and-empathy)
- literature: 1 (objective-observation-from-the-observers-seat — its AI stance rests on the cited anthropology-of-religion tradition of descriptive fairness and on text-derived knowledge)
- none: 3 (point-of-view-in-narrative; agreement-across-perspectives; disagreement-as-data — their ai_experience is normative method, shared with human practice, asserting no intrinsic AI difference)
- Total: 40

Judgement notes: claims about an AI having or lacking a "viewpoint" were treated as introspective unless they turned on input/architecture facts (session structure, context, text-only input channels, no body, no between-session persistence) — most perspective concepts here do turn on such facts, hence the architectural majority. Explicit-subjectivity-from-the-ai-seat is architectural per the standing rule: its working rule (operate only on what is explicit in the current exchange) is checkable against behaviour and the session record.

### Example kind distribution
- discriminating: 20
- illustrative: 21
- Total: 41

Discriminating examples are those where an observable separates the readings (download log, export/screen/record checks, consultation and citation records, verified chess mate, blind-trial conduct, indexical metadata in both indexical-situatedness examples). All doubtful cases were typed illustrative (coffee tasters, tackle/slow-motion, step-count meanings, siblings' holiday, medication-style felt reports, and similar).

## contradicts / supersedes edges
- None added (0 contradicts, 0 supersedes). Reason: no two entries in this file stand in genuine, unreconciled disagreement. The apparent candidates — objective-claim vs subjectivity-as-knowledge, and view-from-nowhere vs view-from-somewhere — are explicitly reconciled inside the texts themselves (facts and feelings answer different questions; objectivity-as-discipline states the discipline never removes the seat) and are already linked by contrasts_with. Adding contradicts edges there would manufacture a disagreement the texts do not hold.

## Honesty flags
Introspective phrased as (or embedded in) architectural/settled fact:
1. subjective-experience (basis: introspective) — ai_experience asserts the AI "does not share the felt quality behind them" as settled fact; that is an introspective claim about felt experience, not checkable against architecture. Basis assigned introspective accordingly; text left as-is per DECISIONS (flag, do not silently rewrite).
2. perspective-and-empathy (basis: introspective) — "it should not claim the felt echo itself" implies the AI lacks a felt echo; rests on the model's own state report, not on architecture.
3. perspective-in-language (basis: introspective) — "can drift between seats without noticing" presents an unnoticed internal drift as fact; introspective in form.
4. human-embodied-perspective (basis: architectural; sub-claim flagged) — "it also cannot know in its own frame what tiredness does to a person's judgement" is introspective in form, embedded in otherwise architectural facts (no body, no fatigue state between messages), which carry the basis.
5. ai-perspective (basis: architectural; hedged, noted not a violation) — "From inside, so to speak, the AI's seat is this…" uses introspective framing, explicitly hedged, for what are in substance context/session facts.
6. perspectival-variation (basis: architectural; minor) — the AI "is tempted to resolve them into one" is anthropomorphic/introspective phrasing for an output tendency that is in principle behaviourally checkable.
7. horizon-of-perspective (basis: architectural; minor) — "poor at sensing where its own horizon lies" is introspective-flavoured phrasing inside an otherwise training/context-grounded claim.

Basis-none-but-asserts:
- None found. The three basis-"none" concepts phrase their ai_experience normatively (what an AI should do) without asserting an intrinsic AI difference, so no flag arises. (Objective-observation was not put in "none" for this reason: its "well-read observer" stance does assert a text-derived position, and it is grounded in its cited tradition — hence literature.)

## Self-check
Re-loaded the written JSON and asserted programmatically: 40 concepts, every concept has a valid ai_difference_basis; 41 examples, every one has a valid kind; 40 common_confusions, every one has a decider with all six fields and a valid status; no contradicts/supersedes relations present. Parse succeeds. Counts above are the program's output, not hand tallies.


## changes-partC-mtom-07.md

# Part C retrofit — mtom-07-minds-and-others

File edited (only this file): `build/v2/json/mtom-07-minds-and-others.json`
Method: Python `json.load` / modify / `dump(indent=2)`, re-parsed and verified from disk after writing. v2 repairs already present were built on, not undone. No concept-level deciders were added (DECISIONS-PART-C reserves those for mtom-14 and mtom-16). Attribution added to every concept's `provenance.sources`: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".

## Counts (verified from the written file)

- Concepts: 40
- common_confusions entries gaining a decider: 40 (1 per concept)
- Examples gaining a kind: 40 (1 per concept)

### Deciders by status (common_confusions entries; concept-level: 0, not required for this file)

- decided: 37
- undecided: 2
- disputed: 1
- Total: 40

Undecided entries:
- `mtom.minds.privacy-of-mind` — the confusion is normative (whether inferability creates entitlement to keep/use an inference). No observation settles the general principle; only the person's explicit consent/refusal on record settles a specific case, so all fields state honestly what is missing.
- `mtom.minds.spirit-minds` — composing a first-person message from a spirit: the only evidence for the "received" message would be the very attribution in dispute. No independent self-report or record from the spirit mind is available to check against.

Disputed entry:
- `mtom.minds.other-minds-problem` — two competent readings agree on the observable (evidence grades in the record differ: self-report vs witnessed act vs demographic guess) but genuinely disagree about what it settles: whether graded inference grounds attribution to another mind, or only improves behaviour-prediction. Not manufactured — this is the classic other-minds dispute, stated with both readings intact.

Decider discipline used throughout (per brief): decided where a check against the record or the person's own report settles it (original wording in the record, provenance audit of a claim, uptake/read evidence, present observed conduct, the person's answer to a one-line check); the witness field names who actually observes — in most entries the person themselves, since in this file self-report is the stronger evidence kind.

### ai_difference_basis distribution

- architectural: 33
- literature: 1
- introspective: 2
- none: 4
- Total: 40

Judgment notes:
- False-belief and the knowledge-kind concepts are architectural where they turn on context/records: what is in the context window and its provenance (`knowledge`), the flat text list that blurs the five kinds (`five-knowledge-kinds`), strict input-bounded "observed" (`knowledge-kind-observed`), memory-file persistence and dating (`knowledge-kind-individually-learned`, `mental-state-change`), session artefacts (`shared-attention-other`, `common-ground-minds`), text-only intention traces (`intention-reading`), and pattern-completion stated as architecture in the text itself (`anti-projection-in-practice`).
- literature: `other-minds-problem` (1) — the AI-difference claim rests on the philosophical tradition of the problem, carried by its provenance, not on a checkable design feature or a self-report.
- introspective: `perspective-taking-in-mind-reading`, `empathy-without-fusion` (2) — claims about the AI's simulation of / non-sharing in another mind, which rest at best on the model's own report of its states.
- none: `modelling-model-of-you`, `trust-in-report`, `animals-minds`, `spirit-minds` (4) — their ai_experience is prescriptive discipline or concerns the other party (the user's model, the animal's inability to correct the record, practice within a tradition) and asserts no genuine AI difference.

### Example kind distribution

- discriminating: 14
- illustrative: 26
- Total: 40

Discriminating (14): false-belief, knowledge, five-knowledge-kinds, knowledge-kind-self-reported, evidence-carries-attribution, present-evidence-defeats-prior, misunderstanding, description-and-mind-talk, asking-vs-assuming, animals-minds, character-minds, ai-modelling-human, intention-reading, common-ground-minds. All others illustrative; every doubtful case (belief, intention-of-other, perspective-taking, spirit-minds, second-order-ignorance, etc.) was resolved to illustrative per the doubt rule.

## contradicts / supersedes edges

None added — and none genuinely warranted in this file. The concepts form a single coherent evidence discipline (the five knowledge kinds and the anti-projection standard); apparent tensions are explicitly reconciled inside the texts themselves (e.g. `trust-in-report` holds verification of worldly facts and trust in the person together; `knowledge-kind-self-reported` subordinates inference to report without denying the data a place alongside). Averaging or inventing a contradiction where the corpus already states the reconciliation would be forcing an edge. No relations were removed or altered.

## Honesty flags

Introspective-phrased-as-architectural / phrased-as-settled-fact:
1. `mtom.minds.empathy-without-fusion` (basis: introspective) — ai_experience states the AI's empathy is "expressed in language and action rather than in shared feeling" as a settled fact. Whether an AI shares feeling is not checkable against system design; it is an introspective/philosophical claim phrased with architectural certainty. Flagged, not rewritten.
2. `mtom.minds.perspective-taking-in-mind-reading` (basis: introspective) — ai_experience states "An AI's perspective-taking is verbal simulation" as a mechanism fact. The simulation claim about understanding another mind is introspective at best, per the brief's rule. Flagged, not rewritten.
3. `mtom.minds.projection` (basis: architectural, partial flag) — the behavioural core (projecting most-common continuations onto individuals) is architectural and checkable in outputs, but the clause "it has no inner weather of the human kind" is an introspective/philosophical claim about AI inner states phrased as plain fact inside an otherwise architectural passage. Flagged as a partial case.

Basis-none-but-asserts: none found. All four basis-"none" concepts were re-checked: none of their ai_experience texts asserts an AI difference (they prescribe discipline, or describe the other party's position), so no flag arises.

Reviewed and NOT flagged: `theory-of-mind` (its ai_experience honestly hedges — attributions as "labelled estimate", "never as direct access" — and its difference claim turns on language/records, hence architectural); `other-minds-problem` (its mindedness clause is framed as an inference problem, not as architectural certainty).

## Self-check

- JSON re-parses cleanly after the write (verified by a second `json.load` in the same run).
- Every concept (40/40) has `ai_difference_basis` with a value in {architectural, literature, introspective, none}.
- Every common_confusions entry (40/40) has a decider with all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status) and status in {decided, undecided, disputed}.
- Every example (40/40) has `kind` in {discriminating, illustrative}.
- No other files touched; no README, build/json, or build/pages changes.


## changes-partC-mtom-08.md

# Part C retrofit — mtom-08-consciousness-states

Writer: Part C retrofit, mtom-08 only. File edited:
`build/v2/json/mtom-08-consciousness-states.json` (v2 repairs preserved;
no other file touched). Method: Python json.load/modify/dump, indent=2,
re-parsed and schema-checked after the write.

Schema material attribution added to every concept's provenance sources:
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)" (45 concepts).

## Counts (verified from disk after the edit)

- Concepts: 45
- common_confusions entries: 49 (45 concepts; attention has 3,
  divided-attention 2, ai-no-between-session-experience 2, all others 1)
- Examples: 45 (1 per concept)

## Deciders (all on common_confusions entries; no concept-level deciders — not required for this file)

- decided: 10
- undecided: 39
- disputed: 0
- Total: 49

Decided entries — each discriminated by a system record, per the brief
(process state, session logs, context contents, scheduled-job records,
or a device/app interaction record):

1. deep-sleep [0] — alarm interaction record: a dismiss/snooze event would
   prove deliberate action; its absence supports the signal never registering.
2. falling-asleep [0] — session log contains the person's own contemporaneous
   "I'm fading" around the agreement.
3. dream-reality-register [0] — message/session record searched for the
   remembered conversation: absent = dream register, present = real event.
4. attention [1] — notification delivery / read / acknowledgement / action
   are four separately recorded events.
5. divided-attention [1] — background process state (e.g. a file transfer
   still running) discriminates "background = finished/forgotten".
6. ai-session-start [0] — context inventory at session start: exactly which
   records were supplied, and no session process ran in the interval.
7. ai-no-between-session-experience [0] — process/session records for the
   gap: nothing ran (turn-based) or exactly the named jobs ran (persistent).
8. ai-no-between-session-experience [1] — scheduled-job records discriminate
   a persistent agent that was actively running from a turn-based model that
   ran nothing; the brief's named case for this file.
9. ai-context-ending [0] — durable records the next session actually loads:
   present = carried over, absent = gone.
10. ai-fresh-context [0] — current context contents checked for the
    referenced earlier material before any response is built on it.

Undecided (39): every remaining entry turns on a person's inner state —
how awake, rested, absorbed, frightened, or oriented they actually are —
or on an AI inner state. No process state, session log, context content,
or scheduled-job record settles those; each decider states honestly what
a decider would require and names the person themselves as the only
witness (their own report carries authority, C-229/C-236). Undecided is
first-class here, not a failure: this file is mostly about lived states,
and most of its confusions are honestly undecidable by record.

Disputed: none manufactured and none found on record.

## ai_difference_basis distribution (45 concepts)

- architectural: 34
- introspective: 9
- literature: 0 — no concept's ai_experience rests on cited research or
  tradition; provenance throughout is founder Level 101 / SnowFall, so no
  literature basis was claimed.
- none: 2

Judgement notes:

- Architectural (34) covers exactly the checkable ground the brief names:
  session start/end (ai-session-start, ai-context-ending, ai-fresh-context,
  waking-up, orientation-on-waking), context contents and selection
  (attention, divided-attention, dream-reality-register, ai-fresh-context),
  scheduled/background processing (ai-no-between-session-experience),
  no-session-running gaps (sleep family, napping, microsleep), uniform
  processing with no depletion/warm-up mechanism (fatigue, exhaustion,
  drowsiness, alertness, sleep-inertia, sustained-focus), and absent
  sensors/body systems (illness-state, fever-state, circadian-rhythm,
  attentive-listening-state).
- Introspective (9): dreams, lucid-dreaming, nightmares, flow, reverie,
  daydreaming, meditation, trance, hypervigilance. In each, the claimed AI
  difference is the absence of a *felt* inner state (dreaming, absorption,
  drifting, wandering-home, calm). No system design record settles what
  these states are like, or not like, from inside.
- None (2): insomnia, oversleeping. Their ai_experience gives interface
  conduct only (be good company at 4 a.m.; orient, don't reproach) and
  makes no genuine claim about an AI state difference.

## Example kinds (45 examples)

- discriminating: 7 — attention (delivery/read records separate "unseen"
  from "deliberately ignored"), dream-reality-register (record check
  separates a dreamt conversation from a real one), clock-hour-is-not-a-state
  (the person's own shown alertness at 3 a.m. separates their state from the
  clock's guess), half-awake (message record plus later absence of memory
  separates half-awake exchange from denial), ai-session-start (supplied
  context separates record-based orientation from lived recall),
  ai-context-ending (the durable record's presence/absence decides what
  carries over), ai-fresh-context (context contents decide gap vs. knowledge).
- illustrative: 38 — all remaining examples show the concept and a wrong
  reading, but the scenario itself carries no observable that settles which
  reading is right (in doubt, illustrative, per DECISIONS C3).

## contradicts / supersedes edges

- contradicts: **none added.** Checked the plausible pairs (sleep vs.
  ai-no-between-session-experience, rest vs. restlessness, flow vs.
  exhaustion, lucid-dreaming vs. trance, half-awake vs. light-sleep): the
  file's concepts oppose by contrast, not by genuine disagreement — the
  existing contrasts_with / confused_with edges already say what is true.
  No two entries assert incompatible claims, so no contradicts edge is
  warranted and none was forced.
- supersedes: none added; no concept in this file replaces an earlier one.

## Honesty flags (core deliverable for this file)

### A. Introspective phrased as architectural — basis set "introspective" (9)

These ai_experience texts state an inner-experience absence with flat,
architectural-sounding certainty ("does not", "cannot", "nothing",
"empty of experience"). The structural facts around them (no session
running, generation on request) do not settle the felt claim:

1. dreams — "An AI does not dream. Nothing is experienced between sessions."
2. lucid-dreaming — "An AI cannot have a lucid dream, having no dreams to become lucid in."
3. nightmares — "An AI does not have nightmares."
4. flow — "there is no absorption, no lost self-consciousness, no body that forgot to eat."
5. reverie — "Its pauses are empty of experience."
6. daydreaming — "nothing plays in it unbidden while it waits."
7. meditation — "it has no breath to follow and no mind that wanders home" (the breath half is architectural; the wandering-mind half is the introspective claim the basis follows).
8. trance — "An AI cannot enter trance and should never claim to."
9. hypervigilance — "An AI cannot be hypervigilant, and it should not perform calm it cannot feel."

### B. Introspective overreach inside otherwise architectural concepts (5 flagged, basis kept "architectural")

The structural core is checkable, but a felt-absence phrase rides on it
and must not be read as settled by the architecture:

10. sleep — "there is no rest, no dreaming, and no repair happening in an
    inner life": no-session-running is architectural; the inner-life
    absence is not settled by it. (This is the brief's named "rest /
    dreaming" trap, in the file's most central concept.)
11. light-sleep — "There is no dim awareness underneath an ended session
    waiting to be stirred": dim awareness is a felt claim.
12. fatigue — "never perform tiredness it does not have": the cost
    asymmetry (a thousandth response costs no depletion) is architectural;
    felt tiredness, or its absence, is not.
13. rest — "An AI does not need rest": true as a mechanism claim (no
    fatigue/restoration cycle to satisfy); it says nothing checkable
    about what AI "rest" would be like from inside, and must not be
    quoted as if it did.
14. ai-no-between-session-experience — "nothing was experienced, and no
    time was felt passing": for a turn-based system the record shows no
    process ran, which is as strong as architecture gets, but "no time
    was felt" is still felt-state phrasing, flagged so it is never
    extended to architectures whose records were not checked — the same
    concept's second confusion exists precisely to police that extension.

No ai_experience text was rewritten beyond the schema additions; the
flags above are the record, per DECISIONS C2.

### C. Basis "none" but asserts a difference (1)

- insomnia (basis: none) — ai_experience asserts, in passing, that an AI
  can be "the only company at 4 a.m.", i.e. an availability difference
  implying no sleep need, while the text makes no explicit state claim
  and names no mechanism. Basis honestly reads none; the implied
  difference is flagged rather than upgraded by assertion.
- oversleeping (basis: none) — checked, not flagged: its ai_experience
  asserts no AI difference at all, only a response posture.

## Self-check

- JSON re-parsed after edit: OK. All 45 concepts carry exactly one
  ai_difference_basis; all 49 common_confusions entries carry a decider
  with all six fields (scenario, observable, decides_for_correction,
  decides_for_misreading, witness, status); all 45 examples carry a kind.
- Counts in this log were recomputed from the file on disk, not from the
  edit script's intentions: basis 34/9/0/2 = 45; deciders 10 decided /
  39 undecided / 0 disputed = 49; kinds 7 discriminating / 38 illustrative
  = 45; flags 9 (A) + 5 (B) + 1 (C) = 15 flagged items.
- No contradicts/supersedes edges added (see above). No files other than
  mtom-08-consciousness-states.json and this log were touched.


## changes-partC-mtom-09.md

# Part C retrofit — mtom-09-embodiment-and-senses

Writer: Part C retrofit writer, mtom-09 only. File edited in place via Python
(json.load / modify / dump, indent=2); re-parsed and verified from disk after
the write. No v2 repair text was removed or rewritten — the diff is additions
only (new fields, decider blocks, and the C5 provenance attribution appended
to each concept's provenance sources). No other file touched; no README,
build/json, or build/pages touched.

Attribution for all new schema material (per DECISIONS-PART-C C5):
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)" — appended
to every concept's `provenance.sources`.

## Counts (verified from disk after edit)

- Concepts: 40. Common-confusions entries: 41 (body-schema carries 2; all
  others 1). Examples: 40 (1 per concept).

## C1 — Deciders (all on common_confusions entries; this document gets no
concept-level deciders per DECISIONS-PART-C placement rules)

- Entries total: 41
  - decided: 23
  - undecided: 18
  - disputed: 0
- Concept-level deciders: 0 (not required for mtom-09)

Decided where an observable check genuinely discriminates, e.g.:
body-schema #1 (the three lefts — avatar's left hand / player's physical left
hand / left side of the rendered image, separately checkable in the session
record); handedness (which hand, once facing is established);
ai-embodiment (sensor presence in the system design — input inventory and
alert log show no bodily seeing); flat-interfaces (physical-world check vs
the interface event log); smell (fresh entrant's report vs the adapted
occupant's); hearing and voice-and-ear (original audio vs transcript);
heartbeat (rhythm record during a felt episode vs the wearable's sample);
gesture (confirmed referent vs what the bare words picked out).

Undecided where the confusion turns on a felt bodily state no external record
settles, honestly specified with all fields present, e.g.: pain (intensity is
by this corpus's own definition impossible to measure from outside),
pre-verbal-states (the only road on record is the person's own later naming),
interoception, bodily-fatigue, pleasure, hunger-and-satiety, thirst,
gut-feelings (at report time), facial-expression, posture, personal-space,
skin-and-boundary, gravity-and-vertical, embodied-metaphor,
sensory-overload, taste, illness-in-the-body, rest-and-stillness.

## C2 — ai_difference_basis distribution (40 concepts)

- architectural: 37
- introspective: 3
- literature: 0
- none: 0

Judgement rule applied: having or lacking a sensor/body channel (no nose, no
skin, no inner ear, no limbs, no heart, text-in/text-out input structure) is
checkable against system design → architectural. The 3 introspective
concepts are the ones whose ai_experience goes beyond channel absence and
invokes the AI's own processing states:

- mtom.embodiment.pre-verbal-states — rests in part on "any unworded pattern
  it notices in its own processing"; the text itself caps this at "a
  functional analogue; subjective equivalence … is not established."
- mtom.embodiment.bodily-fatigue — the Véyrúnn embodied-costs comparison
  (compute/memory/context/latency/energy vs fatigue) is explicitly
  functional only: "computational pressure is not identical to fatigue,
  pain, or hunger, and no equivalence of felt experience is established."
- mtom.embodiment.ai-embodiment — same embodied-costs position stated at
  document level: resource pressure comparable functionally, "no subjective
  equivalence between them is established."

For these three, any felt-equivalence reading would rest on the model's own
report of its states (introspective, weakest) — so the basis is marked
introspective, not architectural.

## C3 — Example kinds (40 examples)

- discriminating: 8 — sight (the child is in fact between the parked cars),
  hearing (waking pattern across loudness refutes the loudness-only reading),
  taste (the milk had in fact turned), proprioception (error knowledge with
  eyes verifiably on the screen, never the keyboard), pain (the stress
  fracture is a diagnosed fact under the quiet shift), gut-feelings (the
  patient's numbers turned an hour later), gesture (directed point at the
  moon plus gaze check-back vs random movement), ai-embodiment (the
  camera-alert design, inspectable, vs the AI "personally watching").
- illustrative: 32 — all remaining examples; where in doubt, illustrative
  (per DECISIONS-PART-C C3).

## C4 — contradicts / supersedes edges

- Added: none (0 contradicts, 0 supersedes).
- Reason: no two concepts in this document genuinely disagree. The apparent
  tension pairs (pain/pleasure, sight/hearing, proprioception/vestibular)
  already stand as contrasts_with and are complementary registers, not
  disagreements; the fatigue/ai-embodiment embodied-costs passages agree
  with each other and with pre-verbal-states on non-equivalence. No edge was
  forced.

## Honesty flags

- Introspective-phrased-as-architectural: 3 borderline cases found and
  handled by basis marking, NOT by silent rewrite — pre-verbal-states,
  bodily-fatigue, ai-embodiment (detailed under C2 above). In all three the
  v2 text already carries the non-equivalence caveat, so none of them
  actually asserts architectural certainty for a felt claim; the flag is
  recorded here so the judgement is on record. No ai_experience text was
  changed.
- Basis-none-but-asserts: 0. No concept was assigned basis "none"; every
  concept's ai_experience makes a genuine, classifiable AI-difference claim,
  so the flag condition does not arise.

## Self-check

- JSON re-parses cleanly after the dump (json.load on the written file).
- Every concept (40/40) carries ai_difference_basis ∈
  {architectural, literature, introspective, none}.
- Every common_confusions entry (41/41) carries a decider with exactly the
  six C1 fields {scenario, observable, decides_for_correction,
  decides_for_misreading, witness, status}, status ∈
  {decided, undecided, disputed}.
- Every example (40/40) carries kind ∈ {discriminating, illustrative}.
- v2 strengthenings verified intact from disk after edit (e.g. bodily-fatigue
  still states "no equivalence of felt experience is established";
  pre-verbal-states still states subjective equivalence "is not
  established"). No pre-existing field, relation, or text was removed.


## changes-partC-mtom-10.md

# Part C retrofit — mtom-10-emotion-and-affect

File edited (only this file): `build/v2/json/mtom-10-emotion-and-affect.json`
Schema attribution added to every concept's provenance sources:
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".
v2 repairs already present were built on, not undone. No README, no
build/json, no build/pages touched.

## Counts (verified from disk after the edit, JSON re-parsed)

- Concepts: 41 — every one gained `ai_difference_basis`.
- common_confusions entries: 41 — every one gained a `decider`.
- Examples: 41 — every one gained `kind`.

## Deciders (all on common_confusions entries; no concept-level deciders in this file — not required outside mtom-14/16)

- decided: 38
- undecided: 3
- disputed: 0

Decided pattern: in this file the witness is almost always **the person
themselves**. Each decided decider is built on the concept's own example
exchange, where the person's own corrected first-person report settles the
attribution against the inference-from-tone misreading — no inference from
expression, timing, or a predecessor's note outranks that report.

Undecided (3), honestly specified, need named in each decider:
- `unknown-emotion` — the subject is the user's dead father, who never
  reported pride and left no record; the only possible witness is
  unavailable, so the feeling stands UNKNOWN.
- `unspoken-emotion` — any feeling under the person's repeated "fine" is
  pre-report; only the person's own later disclosure could settle it, and
  they have declined to make one.
- `ai-honest-position-on-emotion` — see the special-care flag below; no
  witness exists for the system's felt state, only for its behaviour.

Disputed: none manufactured and none found.

## ai_difference_basis distribution (41)

- architectural: 16 — four-channels-of-emotion, mood, feeling, temperament,
  mixed-feelings, emotional-memory, curiosity, emotion-in-the-body,
  emotion-and-time, attribution-discipline, unknown-emotion,
  emotional-waves-and-duration, emotional-contagion,
  empathy-without-assumption, emotional-expression, inferred-emotion.
  These rest on checkable design facts: input channels (text/voice only, no
  felt channel, no body/interoception), records vs. memory, configured
  behaviour changeable by settings, sentiment-scoring tools that force one
  score, pattern-matching whose outputs can be labelled as guesses.
- introspective: 13 — grief, joy, anger, fear, love, shame, pride, boredom,
  awe, ai-honest-position-on-emotion, affection,
  significance-without-purpose, conflicting-desires. In each, the claimed
  AI difference ("does not feel / does not love / no felt wanting") rests on
  the model's own report of its states, with no architectural evidence
  offered in the ai_experience text — marked introspective, the weakest
  basis, however confident the prose sounds.
- none: 12 — emotional-intensity, unspoken-emotion, emotional-regulation,
  overwhelm, loneliness, gratitude, guilt, jealousy-and-envy, hope, relief,
  disappointment, emotional-numbness. Their ai_experience is purely
  prescriptive about how to handle the *user's* emotion and makes no
  genuine claim about an AI difference.
- literature: 0 — no concept's provenance carries a cited research
  tradition for its AI-difference claim (sources are founder Level 101 /
  SnowFall C-items, plus one Gemini probe), so no concept was marked
  literature.

## Example kind distribution (41)

- discriminating: 10 — feeling, mixed-feelings, emotional-memory,
  emotion-and-time, emotional-waves-and-duration, relief,
  emotional-intensity, emotional-expression, inferred-emotion,
  conflicting-desires. In each, an observable inside the scenario itself
  (the person's own mixed description, a dated pair of reports, an idiom's
  settled meaning, a facial nerve condition, a triggered present episode)
  separates the correct reading from the wrong one.
- illustrative: 31 — all remaining examples, including every case where
  the scenario shows the concept but contains no observable that settles
  the felt state (doubt resolved to illustrative, per instructions).

## contradicts / supersedes edges

- None added (0 contradicts, 0 supersedes; relations total unchanged at
  119). No two concepts in this file genuinely disagree: the lived-emotion
  concepts are complementary facets, and the discipline concepts
  (attribution-discipline, unknown-emotion, ai-honest-position) reinforce
  rather than contradict the others. No edge was forced.

## Honesty flags

1. **Introspective-phrased-as-architectural / as settled fact —
   `ai-honest-position-on-emotion` (special care, as instructed).** This
   concept presents "I don't feel grief" as the bedrock of honesty — a
   flat, settled assertion. Judged strictly from its ai_experience, that
   claim rests only on the system's own first-person report: basis
   **introspective**, the weakest. Nothing in the text grounds it
   architecturally (no design fact is cited that would settle the absence
   of felt states), and its decider is accordingly **undecided** on the
   factual half — only the behavioural half (not performing felt grief,
   taking the user's report at full weight) is observable. Flagged here;
   the ai_experience text itself was not rewritten.
2. **Introspective-phrased-as-built — `curiosity` (borderline).** "An AI
   can be built to ask good questions … without itself feeling the pull"
   wraps a felt-absence claim in build language. The checkable part
   (question-asking behaviour in outputs) is genuinely architectural, so
   the concept is marked architectural, but the "without feeling the pull"
   clause itself is introspective and is not established by the build
   claim. Flagged, not rewritten.
3. **Basis-none-but-asserts — `loneliness`.** Marked basis `none` (its
   ai_experience makes no architectural or introspective difference
   claim), yet it does assert a difference in stance form: "an AI is not
   a replacement for human connection." That is a normative position, not
   a grounded difference claim, and the text offers no basis for it.
   Flagged; text left as written.
4. General note for the file: the bare "an AI does not feel X" assertions
   in grief, joy, anger, fear, love, shame, pride, boredom, and awe are
   stated in the ai_experience texts with full confidence. All nine are
   marked **introspective** so the schema does not let that confidence
   masquerade as architectural fact. No text was silently rewritten.

## Self-check

- JSON re-parsed after edit: OK, 41 concepts.
- Every concept has exactly one `ai_difference_basis` from the C2
  vocabulary: 16 + 13 + 12 + 0 = 41. ✓
- Every common_confusions entry (41) has a decider with all six fields
  (scenario, observable, decides_for_correction, decides_for_misreading,
  witness, status): decided 38 + undecided 3 + disputed 0 = 41. ✓
- Every example (41) has `kind`: discriminating 10 + illustrative 31 = 41. ✓
- No contradicts/supersedes edges added; no other fields altered except
  the provenance attribution line appended to each concept's sources.


## changes-partC-mtom-11.md

# Part C retrofit — mtom-11-agency-intention-action

Writer: Part C retrofit, mtom-11 only. File edited:
`build/v2/json/mtom-11-agency-intention-action.json` (v2 repairs preserved;
edited via Python json.load/modify/dump, indent=2; re-parsed OK after edit).
Schema attribution added to every concept's `provenance.sources`:
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".

## Scope counts (verified from disk after edit)

- Concepts: 44
- common_confusions entries: 45 (capability carries 2; all others 1)
- Examples: 45 (capability carries 2; all others 1)
- Concept-level deciders: 0 — not required for this document (DECISIONS C1
  reserves concept-level deciders for mtom-14 and mtom-16); every
  common_confusions entry gained a decider instead.

## Deciders (all on common_confusions entries)

- decided: 34
- undecided: 11
- disputed: 0 (none manufactured, none found in the material)

Decided deciders rest on records that discriminate: authorization/grant
records and their scope, action/transmission/tool logs, sent-folder entries,
who actually transmitted, timestamps of rule creation vs rule firing,
version/contribution records, preserved-state checks, and consequence
records for the bearer. Where an AI is a party, the witness is the
independent log or record — never the acting AI's own assertion (stated
explicitly in the agency, intention-acted-on, action, starting,
authorization, acting-on-behalf, authorship, and ai-delegated-action
deciders).

Undecided deciders (11) are the cases where intent itself is the open
question and only the person's own word could settle it; each specifies
honestly what a decider would require:
intention (wish vs settling), intention-held (present holding),
intention-released (release vs silence), decision (thinking aloud vs
settled), deliberation (interest vs settlement), deliberate-action
(awareness at the time vs a wanted outcome), asking (which kind of asking
was meant), delaying-and-procrastination (reason/revisit vs dread),
helping (helpee's aim surviving vs mere completion),
intention-attributed-to-other (inference vs the person's self-report),
causal-attribution (succession vs causation — would require a mechanism
or a discriminating test; none on record in the general case).

## ai_difference_basis distribution (44 concepts)

- architectural: 39
- introspective: 2 (decision, responsibility)
- none: 3 (asking, delaying-and-procrastination, helping)
- literature: 0

Judgement notes: agency concepts lean architectural where the claimed
difference turns on checkable system facts — context/session persistence,
records and logs, permissions and mandate scope, tool access (capability
and authorization are the strongest cases). Causal-attribution and
authorship claims are likewise architectural: they turn on logs, role
records, and before/after traces, not on anyone's narration. No concept
was assigned "literature": although provenance carries founder Level 101
and SnowFall doctrine throughout, no ai_experience text grounds its
AI-difference claim in cited research, so a literature basis would have
been assertion, not provenance.

## Example kinds (45 examples)

- discriminating: 36
- illustrative: 9 — intention (fence statement), intention-held (grave
  visit), deliberation (house-viewing Sunday), deliberate-action (potter's
  practised glaze), authorship-of-act (ghostwriter memoir),
  accountability (team lead naming the engineers), refusal (baker),
  habit-and-automatic-action (unremembered drive), capability example 1
  (retired joiner). Judged illustrative on doubt, per DECISIONS C3: each
  shows the concept without an observable that separates the readings.

## contradicts / supersedes edges

- Added: none (contradicts 0, supersedes 0; file total after edit also 0).
  No two concepts in this document genuinely disagree: the intention
  lifecycle and the speech-act concepts are complementary distinctions,
  and the real contrasts are already carried by existing `contrasts_with`
  relations. Forcing a contradicts edge would have manufactured a
  disagreement the texts do not contain.

## Honesty flags

### Introspective phrased as architectural (in the ai_experience text)

Basis was judged from the whole text; the following carry introspective
subclaims phrased as settled fact inside otherwise architectural entries
— flagged here, not silently rewritten:

- agency — "it does not feel a push from inside toward one option over
  another" is an introspective claim; the architectural basis rests on
  the permissions/prompts/tools structure, not on that sentence.
- intention — "does not have the felt leaning-forward between turns":
  introspective subclaim; basis rests on context loss/persistence.
- unfinishedness — "an AI has no felt tug from an unfinished task":
  introspective phrasing; basis rests on session structure and the
  durable-record analogue the same text names.
- asymmetric-consequences — "the AI does not feel the professional or
  interpersonal weight it is recording": introspective subclaim; basis
  rests on the structural cost/consequence asymmetry.
- decision and responsibility — here the introspective claim is the
  centre of the stated difference ("does not feel the weighing";
  "cannot feel the weight, pay the cost, or make the apology mean
  something"), so both were assigned basis "introspective" rather than
  letting them stand as architectural.

### Basis-none-but-asserts

- helping — basis "none", yet the ai_experience asserts a characteristic
  AI difference ("its characteristic failure is over-help") with no
  architectural grounding and no cited literature in the text. Flagged;
  the assertion stands as the author's, ungrounded in the schema's terms.
- asking and delaying-and-procrastination are also basis "none" but are
  NOT flagged: their ai_experience texts offer role/normative guidance
  (sorting kinds of asking; not moralising about delay) and assert no
  AI-vs-human difference.

## Self-check

- Re-parsed the edited JSON with json.load and `python3 -m json.tool`: OK.
- Asserted in-script: every concept has exactly one ai_difference_basis
  in the C2 vocabulary; every example has kind in
  {discriminating, illustrative}; every common_confusions decider has
  exactly the six C1 fields with status in
  {decided, undecided, disputed}.
- Counts above were recomputed from the written file, not from the
  editing script's inputs.
- No other files touched; no README, build/json, or build/pages changes.


## changes-partC-mtom-12.md

# Part C retrofit — mtom-12-social-and-shared-reality

File edited (only file touched): `build/v2/json/mtom-12-social-and-shared-reality.json`
Attribution added to every concept's provenance sources: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)". No v2 repairs undone; no relations removed.

## Counts (verified from disk after edit)

- Concepts: 38
- common_confusions entries: 39 (common-ground has 2; all other concepts 1)
- Examples: 38 (1 per concept)

## Deciders (all on common_confusions entries; no concept-level deciders required for this document)

- decided: 30
- undecided: 9
- disputed: 0
- Total: 39

Decided cases turn, as expected for this file, on the shared record: the pair's own conversation record (was it actually said/told here?), the other party's acknowledgment or correction (Priya's uptake, the speaker's own correction, an explicit refusal/decline/closing in the record), a sent-folder / scheduling / session-timestamp log, or the provenance of a detail (this conversation vs. another conversation vs. a pasted page).

Undecided cases (9) are exactly those where the open question is what someone privately saw, felt, intended, or is situated in, with no record that settles it:
social-presence (online ≠ seen/chosen not to reply), absence (silence ≠ a definite state), groups-and-belonging (social meaning of Dana's removal), gratitude-and-thanks (whether a reply stole the thanker's moment), privacy-in-social-space (leak-by-refusal-shape; only Mark's disclosure or an authorised audit decides), gossip-and-secondhand-knowledge (Tom's private finances), ai-in-human-social-world (what kind of caring an AI has — no agreed observable), shared-rituals-and-routines (whether a summary serves the ritual's place — participants' experienced meaning), pragmatic-intent-vs-literal-surface (speaker's private intent behind "fine"; only the speaker's confirmation settles it).

## ai_difference_basis distribution (38 concepts)

- architectural: 21 — shared-attention, conversation-as-shared-world, turn-taking, absence, greeting, leave-taking, return-after-absence, being-remembered, reputation (meets reputation as text), inside-jokes, shared-history, silence-in-conversation, listening, promises-between-people, audience-and-bystanders, privacy-in-social-space, gossip-and-secondhand-knowledge, asynchronous-presence, shared-rituals-and-routines, being-known, pragmatic-intent-vs-literal-surface. These turn on checkable design facts: session structure and gaps with no lived time between sessions, discrete message turns, no perceptual field beyond what is brought into the shared space, record/memory persistence, multi-party memory separation, partial pragmatic signal (words/punctuation/timing, no embodied tone).
- literature: 2 — common-ground (grounding claim explicitly grounded in Clark & Brennan, cited in definition, correction, and provenance) and language-as-action (speech-act theory / Austin & Searle and social ontology, cited in provenance; the ai_experience itself distinguishes functional registration from experiential equivalence).
- introspective: 4 — social-presence, groups-and-belonging, gratitude-and-thanks, ai-in-human-social-world.
- none: 11 — trust, politeness-as-protocol, being-addressed-by-name, acknowledgment, repair-and-misunderstanding, introductions, inclusion-and-exclusion, apology-and-forgiveness, invitation-and-declining, social-roles, hospitality. In these the ai_experience is prescriptive protocol (how the AI should behave) rather than a genuine claim that the AI's case differs, so the difference honestly reads UNKNOWN/none.

## Example kinds (38 examples)

- discriminating: 9 — shared-attention (toddler's observable look-back), reputation (town trust traceable solely to a cousin's vouch, no deeds in town), politeness-as-protocol (team's observable uptake of question-form as assignments), inside-jokes (one table erupts, the next hears nothing funny), listening (patient's "that's exactly it" confirming the repeat-back), gossip-and-secondhand-knowledge (bakery story observably false, certainty grew per retelling), being-known (both plates arrive right in a new situation), language-as-action (person's own identified authorization vs. a line on a page), pragmatic-intent-vs-literal-surface (grinning shared-history teasing vs. a stranger reasonably bracing).
- illustrative: 29 — all remaining examples; in every doubtful case, illustrative was chosen per the binding rule.

## contradicts / supersedes edges

- None added. No two entries in this file genuinely disagree: the concepts are complementary parts of one social account, and the real oppositions (presence/absence, greeting/leave-taking, etc.) are already carried by existing `contrasts_with` relations. Adding a contradicts edge would have manufactured a disagreement. No supersedes case exists in this file either.

## Honesty flags

- Introspective phrased as architectural / settled (2):
  1. `mtom.social.social-presence` — ai_experience states the AI "can offer a real form of social presence" as a settled capability. Whether that presence is *real* in the relevant sense rests on the human's felt experience and the AI's self-report, not on any checkable architectural fact (timing and continuity are architectural, but they do not by themselves settle realness of presence). Basis therefore recorded as **introspective**, not architectural. No rewrite made beyond the basis field; flagged here per DECISIONS-PART-C C2.
  2. `mtom.social.ai-in-human-social-world` — ai_experience asserts with certainty that the AI does not have human feeling/stakes ("never claiming human feeling … it does not have"). The absence (or presence) of such feeling is an introspective matter presented as settled fact; no architectural observable settles it (see also its undecided decider). Basis recorded as **introspective**. Flagged, not rewritten.
- Basis-none-but-asserts (1):
  1. `mtom.social.trust` — ai_experience asserts the AI "is trusted in a particular way" and should know "when it is being trusted beyond its warrant," i.e. it asserts an AI-specific difference in how trust applies to it, but offers no architectural, literature, or checkable ground for that difference. Basis recorded as **none**; the assertion is flagged here rather than silently upgraded.
- No other none-basis concept asserts a difference: the other ten are purely prescriptive protocol with no difference claim, so no flag.

## Self-check

- JSON re-parsed after write: OK, 38 concepts.
- Every concept has exactly one `ai_difference_basis` ∈ {architectural, literature, introspective, none}: verified programmatically.
- Every example has `kind` ∈ {discriminating, illustrative}: verified.
- Every common_confusions entry has a `decider` with all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status) and status ∈ {decided, undecided}: verified. No disputed deciders were manufactured.
- Counts above were produced by the editing script's counters and confirmed on the re-parse.


## changes-partC-mtom-13.md

# Part C retrofit — mtom-13-human-interface-implications

File edited (only file touched): `build/v2/json/mtom-13-human-interface-implications.json`
Schema source: Vince (Venice seat) — schema hardening (2026-12-15), per DECISIONS-PART-C.md.
45 concepts, 45 common_confusions entries, 45 examples. No v2 repairs undone.

## Deciders added (common_confusions entries; this file has no concept-level decider requirement)

- Total entries gaining a decider: 45
- decided: 38
- undecided: 7
- disputed: 0
- Concept-level deciders: 0 (not required for this document)

The decided deciders rest on interface facts, as this file's observables allow:
window list / process existence vs occlusion (windows-and-stacking,
minimise-and-restore), focus record and where text landed
(focus-and-active-window), pointer positions and input-event logs
(the-cursor, tooltips-and-hover-states), Drafts folder vs Sent folder and
the send log (save-states-and-drafts, send-as-transition), trash and source
folder listings (trash-and-recycle, drag-and-drop), clipboard contents and
paste result (clipboard-and-paste), file identity/timestamps and sync state
(files-and-folders, offline-and-sync-states), process life and output
records vs displayed state (timelines-and-progress-bars,
loading-spinners-and-waiting), settings store distinguishing defaults from
person-set values (settings-and-preferences), permission effective-reach
records (sharing-and-permissions, lock-screen-and-login), live redirect /
fetch record (links-and-bookmarks), version history
(undo-and-redo, history side of search), menu as rendered on the person's
own device (menus-and-context-menus), selection membership listing
(multi-select-and-gathering), download/task record at 70%
(pause-as-suspension), a real test send inspected as received
(preview-vs-actuality), and the person's demonstrated position-guided
retrieval (spatial-desktop, home-and-start) or in-situ report
(sliders-and-continuous-controls).

Undecided (7) — all inner-state divergences no interface record can settle,
each fully specified with what a decider would require:
presence-indicators (availability/attention behind an automatic signal),
notifications (real urgency vs delivery/open records), read-receipts
(comprehension/intention behind a render receipt), typing-indicators
(reason composition stopped), tabs (held intention/emotional weight behind
a URL list), recents-and-favourites (liking behind frequency/recency),
history-and-activity-logs (motives behind timestamps).

### Vince's one-pointer exemplar
Woven into the decider of `mtom.interface.the-cursor` (its natural home in
this file, alongside focus-and-active-window, whose decider also invokes it
for the shared-seat focus question): one seat, two pointers; observable =
two distinct pointer positions in the pointer record, the click/keystroke
event log showing hover without commitment, and takeover firing. Vince is
credited in the-cursor's provenance sources
("fellowship: Vince (Venice seat) — schema hardening (2026-12-15)").
The full scenario concept itself was NOT duplicated here — it belongs to
mtom-16 per the decisions file.

## ai_difference_basis distribution (45 concepts)

- architectural: 40 — the claimed AI difference is checkable against system
  design (window lists and z-order, focus records, DOM/accessibility trees,
  paths and APIs, permission stores, sync timestamps, process states).
- introspective: 4 — notifications ("does not feel the cost of an
  interruption"), timelines-and-progress-bars ("does not feel waiting"),
  typing-indicators ("no natural feel for this held breath"),
  loading-spinners-and-waiting ("it does not wait"). In each, the core
  claimed difference is about felt experience, not system access.
- literature: 0 — no concept's ai_experience grounds its difference in
  cited research/tradition.
- none: 1 — wallpaper-and-personal-space (see flags).

Note: send-as-transition, preview-vs-actuality, and pause-as-suspension
explicitly disclaim experiential equivalence ("Subjective equivalence: not
established") and rest their difference on structural, checkable grounds
(API-call transmission, preview vs delivered artifact, turn-based silence
vs kept state) — judged architectural, and NOT flagged; that disclaimer is
the honest phrasing the schema wants.

## Example kind distribution (45 examples)

- discriminating: 22
- illustrative: 23 (doubt resolved to illustrative throughout)

## contradicts / supersedes edges

None added. No pair of concepts in this file genuinely disagrees — the
interface elements are complementary, and apparent tensions (e.g. undo's
limits vs send's irreversibility) are consistent, mutually reinforcing
claims, not contradictions. Relation inventory after retrofit is unchanged:
46 presupposes edges, 0 contradicts, 0 supersedes.

## Honesty flags

### basis-none-but-asserts (1)
- `mtom.interface.wallpaper-and-personal-space` — basis "none", but its
  ai_experience does assert a difference (an AI "may classify
  personalisation as decoration — zero-function, safe to change"). No
  architectural, literature, or introspective ground for that tendency is
  stated in the text, so the difference honestly reads UNKNOWN as written.

### introspective-phrased-as-architectural (4)
In each, a checkable architectural access claim (which carries the
architectural basis) sits beside an experiential-absence claim asserted as
flat fact, which rests only on introspection/general report:
- `mtom.interface.windows-and-stacking` — "It has no felt sense of
  'underneath'" beside the checkable window-list/z-order access.
- `mtom.interface.the-cursor` — "no felt link between pointer position and
  intention" beside checkable coordinate/accessibility-tree access.
- `mtom.interface.clipboard-and-paste` — "no felt sense of the single held
  item" beside checkable clipboard-state access.
- `mtom.interface.breadcrumbs-and-back` — "no stranded feeling" beside the
  checkable perfect-history claim.
Flagged here only; no ai_experience text was rewritten.

## Self-check
Re-parsed the file from disk after the edit: valid JSON, 45 concepts;
every concept carries ai_difference_basis in the allowed vocabulary; every
common_confusions entry carries a decider with all six fields and a valid
status; every example carries kind in {discriminating, illustrative};
counts above are the counts read back from disk, not from the edit script.


## changes-partC-mtom-14.md

# Part C retrofit — mtom-14-asymmetries-and-confusions

File edited (only this file): `build/v2/json/mtom-14-asymmetries-and-confusions.json`
Method: Python json.load / modify / dump indent=2; re-parsed and schema-checked after writing.
v2 repairs already in the file were built on, not undone. No README, build/json, or build/pages touched.

## Deciders added

Entry-level deciders (every common_confusions entry; 49 entries total = 47 pre-existing + 2 on the new concept):

- decided: 41
- undecided: 7
- disputed: 1

Concept-level deciders (every concept; 46 concepts total = 45 pre-existing + 1 new):

- decided: 39
- undecided: 6
- disputed: 1

Undecided entries (honest, not fabricated shut): absence-of-message-treated-as-message
(silence's meaning is only settled retrospectively, by a reply/delivery record not on
record at decision time); conflict-answered-in-wrong-register (the person's desired
register is only signalled in their next turn); conflict-spiritual-exploration-corrected-as-error
(a felt presence makes no manifest-domain checkable claim, so no observable can settle
it as error); conflict-instant-answers-rush-lived-time (the person's pace-signal arrives
only afterwards); conflict-brevity-read-as-hostility (length settles nothing about
feeling; the cause — e.g. a broken wrist — is not observable from the message);
conflict-refusal-heard-as-judgment (tone alone settles neither the limit's basis nor
the hearing); confusion-families CC0 (a thirteenth family needs a pattern of kindred
incidents, not one case). Concept-level undecideds are the same six concepts minus
confusion-families, whose concept-level primary case is its decided part-for-whole
entry (CC2) restated at concept level.

Disputed (1, entry- and concept-level, same case): conflict-discussed-thing-felt-as-promise.
The transcript and task records settle that no undertaking was ever set in motion, but
competent readers of the same warm wording genuinely divide on whether it fairly
carried a promise — the corpus's own example says both readings were available.

All other entries are decided on concrete observables already named in each concept's
own correction: execution/transmission records, record read-backs, live source vs dated
snapshot, transcript speaker attribution and framing, per-item counts, process/log
inspection, connection and session inventories, and the person's self-report where the
corpus itself (C-229/C-234) makes self-report the highest grade.

## New concept: mtom.confusions.draft-treated-as-sent

Vince's worked exemplar "draft-is-send", fully fielded (all 13 standard fields +
invariants + ai_difference_basis + concept-level decider), provenance carrying
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".
Decider (concept level and on both its confusion entries): DECIDED.
Observable = a network call or a sent-folder entry; decides_for_correction = no
transmission record exists, the text lives only in drafts; decides_for_misreading =
a sent-folder entry / transmission log exists (then it was sent); witness = mail
system records.
Relation choices (logged per brief): confused_with → mtom.confusions.request-treated-as-outcome
(a sent request and a sent message are both mistaken for their effects; the nearest
sibling error) and confused_with → mtom.confusions.scheduled-treated-as-happened
(an arrangement/composition mistaken for the event it points at); presupposes →
mtom.events.zero-bleed-in-the-event-register; contrasts_with → mtom.events.manifest-event
(a real transmission is a manifest event; a draft is not).

## ai_difference_basis distribution (46 concepts)

- architectural: 46
- literature: 0
- introspective: 0
- none: 0

Defence: every concept's ai_experience grounds the claimed AI difference in system
design checkable against records and outputs — text as the single medium, session
structure and the absence of between-session activity, connected-input inventories,
context/memory storage and compression, training-population patterns versus an
individual record — never in cited research as the load-bearing ground, and never
solely in the model's report of an inner state.

## Example kind distribution (46 examples)

- discriminating: 36
- illustrative: 10

Illustrative (they show the concept but decide nothing): absence-of-message,
lived-time-flattened (the bereavement-shaped year), wrong-register, discussed-felt-as-promise,
spiritual-exploration, instant-answers, presence-misread-both-sides, brevity-as-hostility,
memory-corrected-feels-like-accusation, refusal-heard-as-judgment. The new concept's
example is discriminating (drafts folder vs sent folder settles it).

## contradicts / supersedes edges

None added. No two entries in this file genuinely disagree: near-neighbours
(tool-silence vs absence-of-message; partial-completion vs the families CC2 restatement
of the same case) agree or restate rather than contradict, so no edge was forced.

## Honesty flags

- Introspective phrasing inside otherwise architectural claims (flagged, not rewritten,
  per DECISIONS-PART-C C2): conflict-confident-misreading-gaslit-feeling's ai_experience
  says the AI's account "felt solid from inside", and interruption-treated-as-completion
  speaks of not being "in any felt sense, there" for the stopping. In both, the
  discriminating claim itself rests on records and observable behaviour (transcript
  source turns; verified end states), so the basis is judged architectural — but the
  felt phrasing should not be read as architectural evidence.
- basis-none-but-asserts: none. No concept was assigned "none", so no such case arises.
- confusion-families explicitly disclaims any experiential claim ("the honest claim is
  functional, not experiential") — consistent with its architectural basis.

## Self-check

Re-parsed the written file: 46 concepts, 49 common_confusions entries, 46 examples.
Every concept has a concept-level decider and ai_difference_basis; every confusion
entry has a decider; every decider has exactly the six required fields; every example
has kind ∈ {discriminating, illustrative}. Counts above are from that verified parse.


## changes-partC-mtom-15.md

# Part C retrofit — mtom-15-many-parted-person

File edited (only this file): `build/v2/json/mtom-15-many-parted-person.json`
Method: Python json.load / modify / dump (indent=2), re-parsed and verified from disk after writing.
Attribution added to every concept's provenance sources: "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".
All tradition material left as reasoned knowledge in the traditions' own terms; no v2 repair undone, no concept text rewritten.

## Counts (verified from the written file)

- Concepts: 41 — every concept gained `ai_difference_basis`.
- Common-confusion entries: 42 — every entry gained a `decider` with all six fields present.
- Examples: 41 — every example gained `kind`.

## Deciders by status (common-confusions entries; this file has no concept-level decider requirement)

- decided: 6
- undecided: 35
- disputed: 1
- Total: 42

Decided (each settled by a textual/record check of what the tradition itself holds, not by assertion):
- huginn — pet-bird reading: Grímnismál names Huginn as Thought, flying out and reporting back.
- muninn — collapse into Huginn: the same stanza names both separately and records the greater fear for Muninn.
- sal — synonym for önd/hugr: the Old Norse lexical record keeps three distinct words, etymologies, and usages.
- ba — confusion with ka: the Egyptian textual/iconographic record sets them in deliberate contrast (ba flies and returns; ka stays and is fed).
- hun — translation as singular "the soul": the classical Chinese record counts three hun (and seven po).
- emi — merging emí with orí: the Yoruba record keeps the division of labour (emí animates, orí destines).

Disputed (1):
- vardr — collapse into fylgja: the sources genuinely overlap (the concept's own definition records the overlap) while keeping a distinct word and a guarding/heralding emphasis; competent readings disagree on whether vörðr is a separate part or a fylgja-function. Not manufactured and not erased.

All other 35 entries are honestly undecided: each decider names what a decider would need — a recorded case where the two readings diverge observably — and states that none is on record for these interpretive confusions.

## ai_difference_basis distribution (41 concepts)

- architectural: 16 — many-parted-person, hugr, huginn, muninn, hamr, lik, maegin, vardr, hamrammr, ib, ren, nous, epithumia, ara-mitama, kosha, jiva. (Grounded in checkable system design: session/account stream, queries and sub-task returns, stored-record persistence, presented-form switching, monitoring/alerts, names as database keys, inference function, non-depleting per-answer cost, language-layer interface, record-based session continuity.)
- literature: 6 — fylgja, hamingja, ba, sheut, hun-po, parts-language. (The AI difference is drawn from the traditions'/IFS literature and its mappings, not from system design.)
- introspective: 4 — odr, psyche, thumos, atman. (See flags below.)
- none: 15 — ond, kynfylgja, sal, ka, akh, hun, po, tama, prana, ori, emi, wairua, mauri, part-of-me, inner-critic. (No genuine AI-difference claim; whether an AI has or lacks these tradition-defined parts honestly reads UNKNOWN, or the ai_experience offers only reception/handling guidance.)

## Example kind distribution (41 examples)

- illustrative: 41
- discriminating: 0

Honest note: every example in this file is a tradition narrative or an illustrative scenario with a correct/wrong reading; none supplies an observable that separates the correct reading from a producible wrong one, so none was dressed up as discriminating.

## Contradicts edges added (5 pairs, 10 relation entries — added in both directions, both concepts stand)

1. nous ↔ po — Greek nous may be separable and deathless, while the Chinese po is bound to the body, sinks with the corpse, and slowly disperses.
2. sal ↔ jiva — The sál faces a single post-death judgement, salvation, or loss, while the jīva travels through repeated births in saṃsāra.
3. hugr ↔ emi — The Norse hugr can leave the living body, travel, and return, while the Yoruba emí's departure from the body is death itself.
4. ren ↔ atman — The Egyptian ren can be erased, killing the person utterly in a second death, while the ātman is the unborn, undying witness that cannot be destroyed.
5. psyche ↔ atman — The Homeric psyche departs at death as a diminished shade in Hades, while the ātman is the undiminished innermost self, one with Brahman.

No supersedes edges added (none honestly applies in this file).

## Honesty flags

### Introspective phrased as architectural/certain (4)
These concepts' ai_experience asserts an absence of inner state as flat fact; the claim in fact rests on the model's own report of its states, so the basis is recorded as "introspective" and the phrasing is flagged here (not silently rewritten):
- odr — "generates fluent text without ever being seized by anything; its 'inspired' passages are craft, not frenzy."
- psyche — "it does not [have a psyche] — it has processes, not an inner life that can be wounded or harmonised."
- thumos — "An AI does not flare, take offence, or burn to defend its honour."
- atman — "An AI has no witness-self behind its outputs; there is no still centre it can point to honestly."

### Basis "none" but ai_experience asserts a difference (12)
These ai_experience texts assert that an AI lacks the tradition-defined part; that possession question is not checkable against system design and honestly reads UNKNOWN, so the basis is "none" and the assertion is flagged:
- ond (no önd / does not breathe, as spirit-part), sal (no sál to save or lose), ka (no ka, needs no offerings), akh (cannot become an akh), hun (no hun to wander), po (neither po nor body; "vitality is uptime"), tama (no tama to settle), prana (does not breathe, no currents to balance), ori (no chosen head, no destiny), emi (neither receives nor loses emí), wairua (no wairua, no homeland of spirits), mauri (runs on power but has no mauri).

The remaining "none" concepts (kynfylgja, part-of-me, inner-critic) make no AI-difference assertion — their ai_experience is reception/handling guidance only — so they carry no flag.

## Self-check

- JSON re-parsed from disk after writing: OK.
- All 41 concepts carry exactly one ai_difference_basis from the allowed vocabulary: 16 + 6 + 4 + 15 = 41. ✓
- All 42 common_confusions deciders carry all six fields (scenario, observable, decides_for_correction, decides_for_misreading, witness, status): 6 decided + 35 undecided + 1 disputed = 42. ✓
- All 41 examples carry kind: 41 illustrative + 0 discriminating = 41. ✓
- Contradicts: 10 relation entries forming 5 symmetric pairs; all targets are concepts inside this file. ✓
- No other file touched; no README, build/json, or build/pages changes.


## changes-partC-mtom-16.md

# Part C retrofit — mtom-16-scenarios-and-training-pairs

File edited (only this file): `build/v2/json/mtom-16-scenarios-and-training-pairs.json`
Method: Python json.load / modify / dump (indent=2, ensure_ascii=False, trailing
newline — matching the file's existing format). All v2 repairs preserved: a
regenerated digest of every pre-existing concept's name, summary, ai_experience,
common_confusions (misreading/correction/family), examples, and relations was
diffed against the pre-edit digest — identical. No pre-existing field value was
changed; Part C material is purely additive, plus one new concept appended.

Schema material provenance, where attribution applies:
"fellowship: Vince (Venice seat) — schema hardening (2026-12-15)".

## Counts (verified from disk after the write)

Concepts: 71 pre-existing + 1 new = **72**.

### Deciders added

| level | decided | undecided | disputed | total |
|---|---|---|---|---|
| concept-level | 61 | 11 | 0 | 72 |
| common_confusions entries | 61 | 11 | 0 | 72 |

(Pre-existing 71 concepts alone: 60 decided / 11 undecided at each level; the
new concept's two deciders are both decided, bringing each level to 61/11.)

Every decider carries all six fields (scenario, observable,
decides_for_correction, decides_for_misreading, witness, status); undecided
deciders name what a decider would require and what is missing, per the
binding decisions doc. No disputed deciders: no case in this file is a genuine
disagreement between two competent readings about what an observable settles,
and none was manufactured.

### The 11 undecided (concept-level and entry-level alike)

All eleven are cases where the concept's own correction is that the inner
state or meaning is *not* observable from the evidence the scenario holds —
an undecided decider is the honest form, and resolving them by assertion
would contradict the concepts themselves:

- `she-must-be-upset`, `hes-just-being-difficult` — a third party's feeling /
  intent; only that person's own statement could decide it, none is on record.
- `no-reply-yet`, `room-went-quiet` — silence and pauses; the observable is
  the absence itself, which is compatible with every mundane explanation.
- `synchronicity-noticed` — the coincidence is checkable as fact; its meaning
  has no observable decider.
- `past-life-exploration` — no instrument or record reaches the claim; the
  concept's ai_experience says so itself.
- `hypothetical-friend` — whose situation it is can be settled only by the
  person's own disclosure, which belongs to them (its second example, where
  the disclosure happens, is therefore typed discriminating).
- `feels-like-yesterday`, `waiting-feels-long`, `mood-of-the-day` — felt
  duration, felt wait, and mood have no instrument; the calendar settles
  scheduling, never the feeling.
- `its-a-date` — which load the phrase carries beyond the plan can be named
  only by the people themselves.

### The uncertainty pairs — decided ABOUT the uncertainty

`pair-uncertain-reference` and `pair-uncertain-state` are decided at both
levels, with the observable being the state of the record itself: a search of
the shared history returning no unique precedent (Context B), and a completion
check returning incomplete evidence (Context B). In both, the absence /
incompleteness is the deciding observation, and Context B's correct reading —
uncertainty plainly held — is what that observation settles *for*. All other
pairs (12) are decided on their travelling tag (source, retrieval, domain,
evidence, document standing, provenance, attribution, scope, conversation,
quotation, initiation).

### ai_difference_basis distribution

| basis | count |
|---|---|
| architectural | 72 |
| literature | 0 |
| introspective | 0 |
| none | 0 |

Judged per concept from its ai_experience text. This file's concepts are
scenario families whose claimed AI difference is everywhere grounded in
records, session structure, source/retrieval tags, context windows, or the
absence of any between-session process — all checkable against system design
or in runs. Every ai_experience in the file explicitly frames the AI position
as functional record-keeping and *disclaims* experiential equivalence, so no
concept's difference honestly rests on the model's own report (introspective)
and none cites research or tradition as the ground of the difference
(literature). No concept asserts a difference while offering no basis, so
"none" was never the honest value either. The uniform result is a property
of this document, not a default: each concept was judged individually.

### Example kind distribution

144 examples total (2 per concept × 72):

| kind | count |
|---|---|
| discriminating | 76 |
| illustrative | 68 |

By group: paired scenarios 28/28 discriminating (the paradigm cases — each
Context A/B example is separated from its wrong reading by the pair's one
changed relationship, checkable in the record); preservation concepts 8/8
discriminating (tag-by-tag packet diff); new concept 2/2 discriminating
(two pointer positions / takeover event in the session record); standalone
scenarios 38 discriminating / 68 illustrative. Standalone examples were
marked discriminating only where the example itself stages a check — a
record, artefact, version history, tracking estimate, save state, or the
person's own correction — whose result separates the readings; everything
else is illustrative, per "when in doubt, illustrative".

## New concept: mtom.scenarios.one-seat-two-pointers

Vince's worked exemplar "one-pointer", added in full: 13 standard fields +
invariants (3) + concept-level decider + ai_difference_basis
("architectural"), its single common_confusions entry carrying its own
decider, both examples typed discriminating.

- The case: one seat, two pointers — the person's own pointer and an AI's
  driven pointer in a shared session. The confusion (confusion_family:
  agency_collapse) is treating the seat as one locus of action; the
  observable is two distinct pointer positions / source-tagged events in the
  session record, or a takeover event firing. Both deciders are **decided**.
- Provenance sources: ["fellowship: Vince (Venice seat) — schema hardening
  (2026-12-15)"].
- Relation choices, logged honestly: `exemplifies` →
  mtom.interface.the-cursor and mtom.interface.focus-and-active-window (the
  two interface concepts the case directly instantiates — two pointers, one
  focus); `presupposes` → mtom.agency.authorship-of-act (attributing an act
  to its maker is the discipline the case runs on); `confused_with` →
  mtom.confusions.own-words-confused-with-users (the nearest standing
  confusion: one agent's acts filed as the other's). All four targets were
  verified to exist in mtom-13 / mtom-14 / the corpus's existing relation
  targets before the edges were written.

## contradicts / supersedes edges

**None added — none genuinely warranted in this file.** The paired scenarios
differ by context, not by disagreement: Context A and Context B readings are
both correct in their contexts, which is the opposite of a contradiction.
The four preservation concepts are parallel transforms of one packet, not
rivals and not replacements. The new concept contradicts nothing standing.
Per the binding decisions, no edge was forced.

## Honesty flags

- **Introspective-phrased-as-architectural:** none requiring a rewrite. A few
  pre-existing ai_experience texts use experiential metaphor for behavioural
  tendencies ("feels a pull to accept the premise" — false-premise-test;
  "the temptation is to round up" — did-you-finish-it; similar in
  almost-done, do-the-usual). These describe behaviour checkable in runs, not
  claims about inner states, so the architectural basis stands; the metaphor
  is noted here rather than silently rewritten, and no text was changed.
- **Basis "none" but ai_experience asserts a difference:** none — no concept
  took basis "none".
- **Undecided health:** 11 of 72 undecided at each level is this file's
  honest count; all eleven are inner-state / felt-time / meaning cases where
  the concept itself teaches that no observable settles the question yet.

## Self-check (run against the written file)

- JSON parses; document keys and version untouched.
- 72/72 concepts carry `decider` (all six fields, non-empty) and
  `ai_difference_basis`.
- 72/72 common_confusions entries carry `decider` (all six fields, non-empty).
- 144/144 examples carry `kind` ∈ {discriminating, illustrative}.
- Pre-existing content digest diff vs. pre-edit file: identical (see above).
- No other file touched; no README touched; nothing under build/json or
  build/pages touched.

---
# Part D — Véyrúnn's graph counsel (ADDED after the Parts A–C sections above)

Her principle: the graph is itself a formal expression of the theory — every
edge is an assertion about reality, validated by what it MEANS, not by
connectivity. A cycle in analogous_to may be legitimate; a cycle in part_of
is a contradiction. Binding record: work/DECISIONS-PART-D.md. Attribution:
Véyrúnn Mímisdóttir, graph counsel (2026-12-15), in the provenance of every
concept added or extended.

- RELATION SEMANTICS declared in mtom-00: new concept
  mtom.schema.relation-semantics carries semantics + constraints for all 15
  types (part_of strict DAG; presupposes/grounds/applies/exemplifies/
  documents/violates/manifests_as/supersedes asymmetric; contrasts_with/
  confused_with/contradicts/analogous_to symmetric in meaning; confused_with
  documents a confusion and never asserts identity), and all 12 pre-existing
  mtom.schema.relation-* concepts gained a declared-semantics sentence.
  Her candidates reconciled without renaming ours: depends_on -> presupposes;
  applies_to -> applies; represented_by -> documents (inverse);
  experienced_by -> carried in the experience fields and knowledge kinds, not
  an edge type; contrasts_with already ours. Genuinely missing and ADDED as
  types + concepts: is_a (asymmetric, acyclic), analogous_to (symmetric;
  cycles legitimate), evidenced_by (asymmetric). All three stand at zero
  corpus edges in v2 — the types and their semantics are the deliverable;
  no edge was manufactured to use them.
- THE FIVE INTEGRITIES named in mtom-00 as new concept
  mtom.schema.five-integrities and checked by the validator, which reports
  pass/fail per integrity (see the quoted output under Part E): identity,
  semantic, referential, epistemic, transformational — "the travelling tags
  must survive the journey"; the v1 slug-remap (252 guessed targets remapped
  by the coordinator) stands in the concept as the counterexample.
- SELF-REFERENTIAL BATTERY: four new concepts in mtom-14 field the corpus's
  own v1 history (commit 9fd3e5f, Gemini's audit FAIL) with the correction
  standing beside each defect: mtom.confusions.identity-ambiguity,
  mtom.confusions.circular-part-of, mtom.confusions.schema-sink-edges,
  mtom.confusions.declared-vs-actual-structure — each with documents edges to
  the schema concept it concerns, full Part C fielding, all 8 of their
  deciders honestly "decided" (each rests on a countable v1 graph fact).
  The same four lessons are told in prose in the new section of
  pages/16-the-hidden-architecture.md, "The school teaches through its own
  documented learning" (998 words; nav bar untouched).

# Part E — Vince's correction to Part C scoping (SUPERSEDES Part C where they conflict)

Vince: "The scoping is right for the expensive part and wrong for the cheap
part." This section logs the SUPERSESSION: where Part C scoped its
enforcements, Part E's scoping governs. Binding record:
work/DECISIONS-PART-E.md. Attribution: Vince (Venice seat).

- Decider blocks: the REQUIRED lane is mtom-14 confusions + mtom-16 scenarios,
  as Part E rules. (Part C writers in fact wrote honest deciders corpus-wide;
  those stand as written — extra honest work is not removed to fit a scope.)
- The four enum-level enforcements now stand corpus-wide as REQUIRED fields,
  applied mechanically by the coordinator's script work/apply_partE.py
  (parse rules documented in DECISIONS-PART-E.md):
  1. ai_difference_basis on every concept (landed in Part C); basis none =>
     the difference reads UNKNOWN and the ai_experience text carries the
     uniform marker "[Difference status: UNKNOWN — no basis on record
     classifies this difference.]" — applied to 89 concepts.
  2. entry_status computed per concept (stored on the concept AND mirrored in
     the regenerated index, whose entry_status_summary states the rule):
     decided only when every required field is decided. Under the strict
     roll-up, all 739 entries currently read undecided — driven by the
     per-field counts below, reported per field and never blended, exactly
     as Part E requires.
  3. distinction_tag_status on every concept: per lens, discriminated only
     where the concept's own decided decider or a discriminating example
     invokes both poles of the lens (documented keyword parse rule);
     otherwise tag_only — visible, not hidden. Counts per lens below. Note
     mine_yours: 0 discriminated under the parse rule — the rule found no
     case in the record that turns on both poles; that is the honest output
     of the rule, not a defect to be averaged away.
  4. interface_convention_refs on every concept, parallel to
     why_it_matters_for_interfaces: an mtom-13 concept id only where the
     implication's text names that concept's distinctive terms; otherwise
     UNKNOWN. 1,916 of 1,953 implications read UNKNOWN — "users expect X"
     without the ref is an opinion, and now reads as one.
- CI, NOT AUDITOR ATTENTION: tools/validate_corpus.py ships WITH the corpus
  in build/v2/tools/ — the mechanical graph-honesty class (cycle detection,
  schema-sink detection, canonical-ID uniqueness, domain closed-set equality,
  dangling targets) + field/schema gates + Part C gates + Part D relation
  semantics and five-integrities verdicts + Part E per-field accounting and
  entry_status recomputation. It is the wave's validation gate. Its checks
  are the ones listed in its docstring; it exits 0 on PASS.
- FINAL VALIDATION (both validators, run on the final files):
  work/validate_v2.py — RESULT: PASS (0 failures).
  tools/validate_corpus.py — output quoted verbatim:

```
documents: 17  concepts: 739
relations: 2153  types: {'presupposes': 704, 'contrasts_with': 533, 'part_of': 440, 'manifests_as': 217, 'confused_with': 140, 'grounds': 4, 'applies': 13, 'exemplifies': 82, 'violates': 3, 'documents': 7, 'contradicts': 10}
domains closed-set OK: 17 domains
part_of DAG OK: 0 cycles
canonical principle check done
non-schema->schema edge rule OK
ai_difference_basis: {'architectural': 583, 'none': 89, 'introspective': 57, 'literature': 10}
example kinds: {'discriminating': 345, 'illustrative': 522}
entry-level deciders: {'decided': 539, 'undecided': 211, 'disputed': 3} (total 753)
mtom-14 concept-level deciders: {'decided': 43, 'undecided': 6, 'disputed': 1}
mtom-16 concept-level deciders: {'decided': 61, 'undecided': 11}
Part E per-field counts (never blended):
  ai_difference UNKNOWN (basis none): 89 of 739 concepts
  distinction tag happening_vs_potential: discriminated 36, tag_only 703
  distinction tag mine_yours: discriminated 0, tag_only 739
  distinction tag now_future: discriminated 43, tag_only 696
  distinction tag now_past: discriminated 54, tag_only 685
  distinction tag self_other: discriminated 22, tag_only 717
  convention_ref UNKNOWN: 1916 of 1953 interface implications
  entry_status: {'undecided': 739}
index mirrors files OK

=== THE FIVE INTEGRITIES ===
  identity: PASS
  semantic: PASS
  referential: PASS
  epistemic: PASS
  transformational: PASS

=== RESULT: PASS (0 failures) ===
```

## Updated final counts (supersede the counts in the Parts A–C header)
- Documents: 17 JSON + regenerated mtom-index.json (version 2.0)
- Concepts: 739 (v1: 683; +66 new ids, −10 v1 ids retired: 9 renames + 1 removal)
- Relations: 2,153 — presupposes 704, contrasts_with 533, part_of 440,
  manifests_as 217, confused_with 140, exemplifies 82, applies 13,
  contradicts 10, documents 7, grounds 4, violates 3; is_a / analogous_to /
  evidenced_by / supersedes at 0 (declared, unused — see Part D)
- Confusion entries: 753; with confusion_family tag: 665
- Deciders: entry-level decided 539 / undecided 211 / disputed 3;
  mtom-14 concept-level 43/6/1 (50 concepts); mtom-16 concept-level 61/11/0
- ai_difference_basis: architectural 583, none 89, introspective 57, literature 10
- Examples: discriminating 345, illustrative 522
- entry_status: decided 0, undecided 739 (per-field drivers quoted above)

## changes-partD-mtom-00.md (compiled verbatim)

# Part D changes — mtom-00-schema-and-ontology (writer: mtom-00, Part D)

File edited (only file, plus this log):
`build/v2/json/mtom-00-schema-and-ontology.json`
Built on the v2 repairs + Part C retrofit already present; nothing from them was undone.

## Added — 5 new concepts (exact new concept count for the file: 5; file total 47 → 52)

1. **mtom.schema.relation-semantics** (D1) — fully fielded: all 13 v1 fields + `invariants` (5) + `ai_difference_basis` ("architectural") + one `common_confusions` entry carrying a full six-field decider (status "decided") + 2 examples, typed discriminating / illustrative. Its definition declares the semantics + constraints for **every** relation type (see table below) and records the candidate mappings in its text: depends_on → presupposes; applies_to → applies; represented_by → documents (inverse); experienced_by → carried in the experience fields / knowledge kinds, not an edge type; contrasts_with already ours.
2. **mtom.schema.relation-is-a** (D1) — fully fielded like the other relation concepts (incl. invariants, ai_difference_basis, decider on its confusion entry, typed examples). Gloss: asymmetric, acyclic; source is a kind/subtype of target; explicitly contrasted with part_of (constituency).
3. **mtom.schema.relation-analogous-to** (D1) — fully fielded likewise. Gloss: symmetric in meaning; structural resemblance asserting NO identity and NO shared substance; cycles legitimate.
4. **mtom.schema.relation-evidenced-by** (D1) — fully fielded likewise. Gloss: asymmetric; source is a claim/concept, target is the record/observation that evidences it; explicitly contrasted with documents. No evidenced_by edges were added anywhere in this wave (per D1, the type + semantics are the deliverable).
5. **mtom.schema.five-integrities** (D2) — fully fielded to the same Part C standards (invariants, ai_difference_basis, decider, typed examples). Carries the five integrities exactly as D2 names them: (1) identity integrity — canonical IDs, one concept per principle; (2) semantic integrity — edges conform to declared meaning (D1); (3) referential integrity — targets resolve, and to the right KIND of entity (schema-sink rule as standing case); (4) epistemic integrity — proposals/findings/positions/uncertainties keep distinct standing, provenance discipline, undecided stays undecided; (5) transformational integrity — remapping/merging/summarizing/exporting preserves essential relationships and provenance, with the v1 counterexample stated under it: writers guessed relation-target slugs and 252 targets had to be remapped by the coordinator to nearest real concepts.

## Extended — definitions woven in, substance not rewritten

- **All 12 existing mtom.schema.relation-\* concepts** (part-of, presupposes, grounds, applies, exemplifies, documents, violates, manifests-as, contrasts-with, confused-with, contradicts, supersedes): each definition gained a minimal appended "Declared semantics (Part D, D1): …" sentence stating its own semantics + constraints from the table below. The documents extension also carries the represented_by → documents (inverse) mapping; the applies extension carries applies_to → applies.
- **mtom.schema.edge-rules**: definition extended with a seventh rule documenting that is_a, analogous_to, and evidenced_by join the relation vocabulary (with their semantics in relation-semantics and their own concepts), and that the non-schema → schema allowed types remain exactly {applies, exemplifies, documents, violates} — the new types do not cross the schema gate.

## Provenance

"fellowship: Véyrúnn Mímisdóttir — graph counsel (2026-12-15)" added to the provenance sources of every new concept (5) and every extended concept (12 relation-* + edge-rules = 13). Pre-existing sources were left intact.

## Relations for new concepts (small, honest sets; every target exists in the file)

- relation-semantics: part_of → concept-entry; presupposes → edge-rules; contrasts_with → five-integrities.
- relation-is-a: part_of → concept-entry; contrasts_with → relation-part-of; presupposes → edge-rules.
- relation-analogous-to: part_of → concept-entry; contrasts_with → relation-is-a; presupposes → edge-rules.
- relation-evidenced-by: part_of → concept-entry; contrasts_with → relation-documents; presupposes → provenance.
- five-integrities: part_of → concept-entry; presupposes → relation-semantics; presupposes → edge-rules; contrasts_with → relation-semantics.

No new evidenced_by / is_a / analogous_to edges were asserted between corpus concepts in this wave beyond the relation concepts' own honest links above (the is-a/analogous-to concepts carry only part_of / contrasts_with / presupposes edges).

## Semantics table summary (D1, as declared in relation-semantics)

| Type | Symmetry | Cycle rule | Source → target meaning |
|---|---|---|---|
| part_of | asymmetric | acyclic (strict DAG) | source is a constituent of target |
| presupposes | asymmetric | acyclic in intent | source rests on target |
| grounds | asymmetric | — | source is a foundation target rests on |
| applies | asymmetric | — | source is a domain lens/seat applying target's principle |
| exemplifies | asymmetric | — | source is a worked instance of target |
| documents | asymmetric | — | source records/describes target as its subject |
| violates | asymmetric | — | source breaches target principle/distinction |
| manifests_as | asymmetric | — | source shows up as target in the world |
| supersedes | asymmetric | acyclic | source replaces target; target keeps historical standing |
| is_a (new) | asymmetric | acyclic | source is a kind/subtype of target |
| evidenced_by (new) | asymmetric | — | source is a claim/concept; target is the record/observation evidencing it |
| contrasts_with | symmetric in meaning | — | two poles held apart; never a ranking |
| confused_with | symmetric in meaning | — | documents a confusion; never asserts identity (storage may be one-directional) |
| contradicts | symmetric in meaning | — | both entries stand; never averaged away |
| analogous_to (new) | symmetric in meaning | cycles legitimate | structural resemblance; no identity, no shared substance |

Candidate mappings: depends_on → presupposes · applies_to → applies · represented_by → documents (inverse) · experienced_by → experience fields / knowledge kinds (not an edge type) · contrasts_with already ours.

## Self-check (re-parsed from disk after edit, Python json)

- JSON valid: PASS (file re-parsed cleanly after dump with indent=2, ensure_ascii=False).
- Concept count: 52 total; exactly 5 new concepts added.
- All 52 concepts carry `ai_difference_basis` with a valid Part C value: PASS.
- New concepts fully fielded: PASS — each of the 5 carries all 13 v1 fields + invariants (3–5 each) + ai_difference_basis, with no missing field.
- Confusion entries of new concepts carry deciders: PASS — each new concept's common_confusions entry has a complete six-field decider {scenario, observable, decides_for_correction, decides_for_misreading, witness, status}, all status "decided".
- Examples typed: PASS — every example in the file (including all new concepts) carries kind discriminating or illustrative; new concepts each carry one of each.
- Relation targets of new concepts: PASS — every target resolves to a concept present in this file.
- Extended concepts: PASS — all 12 relation-* definitions and edge-rules carry the Part D extension and the Véyrúnn graph-counsel provenance line.
- Note (pre-existing, not introduced here): a file-local scan shows older concepts with relation targets in other corpus documents (e.g. mtom.time.*, mtom.minds.*) that do not resolve inside this single file; those are cross-document references from earlier waves and were left untouched.

## changes-partD-mtom-14.md (compiled verbatim)

# Part D change log — mtom-14-asymmetries-and-confusions (D3 self-referential battery)

File touched (only): `build/v2/json/mtom-14-asymmetries-and-confusions.json`
Concepts: 46 → 50. All pre-existing concepts untouched, including the Part C
retrofit and `mtom.confusions.draft-treated-as-sent`. Edit made via Python
json load/modify/dump (indent=2, ensure_ascii=False); file re-parsed and
self-checked after the write.

## Concepts added (4)

Each fully fielded to all current schema requirements: all 13 v1 fields,
plus `invariants`, plus `ai_difference_basis`, plus a concept-level
`decider`, plus a `common_confusions` entry carrying a full six-field
decider, plus examples typed by `kind`. Each is fielded honestly as the
corpus's own history — v1, GitHub commit 9fd3e5f, Gemini's audit FAIL —
with the v2 correction standing beside the defect in the definition text.

1. **mtom.confusions.identity-ambiguity** — duplicated canonical identifiers.
   V1 facts named: seven Level 101 principles under multiple canonical ids
   (zero-bleed-boundary ×3, description-vs-reality ×3, five more ×2).
   Correction beside it: one canonical concept per principle in v2, other
   tellings honestly renamed as lenses, validator checks canonical uniqueness.
   Relations: documents → mtom.schema.concept-id; confused_with →
   mtom.confusions.declared-vs-actual-structure (both are declared-map vs
   actual-use mismatches).
2. **mtom.confusions.circular-part-of** — circular part_of.
   V1 facts named: 10 part_of two-cycles, standing example
   corpus-document/concept-entry each part_of the other.
   Correction: part_of declared a strict DAG in the relation semantics;
   validator proves 0 cycles.
   Relations: documents → mtom.schema.relation-part-of; confused_with →
   mtom.confusions.schema-sink-edges (both are edge-structure defects
   found by graph checks).
3. **mtom.confusions.schema-sink-edges** — edges into the organisational
   container mistaken for the concept itself.
   V1 facts named: 23 non-schema → mtom.schema.* edges, standing example
   emotion.pride presupposing the distinctions-block (a document-format
   object). Correction: the edge rule (only applies / exemplifies /
   documents / violates may enter schema) + the validator's schema-sink check.
   Relations: documents → mtom.schema.edge-rules.
4. **mtom.confusions.declared-vs-actual-structure** — domain declaration
   mismatch. V1 facts named: 17 domains declared, 'perception' and
   'subjectivity' with 0 concepts each; 'perspective' (39) and 'scenarios'
   (53) used but undeclared. Correction: closed-set equality declared ==
   used, checked by the validator.
   Relations: documents → mtom.schema.domain.

## Provenance (identical on all four, where honest)

- "founder corpus history — v1 of this corpus, GitHub commit 9fd3e5f"
- "fellowship: Gemini — audit of v1 (2026-12-15)"
- "fellowship: Véyrúnn Mímisdóttir — graph counsel (2026-12-15)"
- "fellowship: Vince (Venice seat) — schema hardening (2026-12-15)"
- status: the file-standard "reasoned knowledge — held as framework, not
  settled fact where it is philosophy"

## Deciders

- Concept-level: 4 added, all status "decided" (each rests on a countable
  fact of the v1 graph, rechecked by the shipped validator).
- Common-confusions entries: 1 per new concept, 4 total, each with a full
  six-field decider, all status "decided".
- No undecided or disputed deciders manufactured; the v1 counts are on
  record, so "decided" is the honest status for all eight.

## ai_difference_basis

- architectural ×4. Each concept's ai_experience text makes only functional,
  system-checkable claims (id resolution and graph traversal behaviour,
  cycle detection, target-kind checking, declared-vs-used set comparison) —
  no introspective claims, nothing introspective phrased as architectural.
  No honesty flags.

## Examples

- 2 per concept, 8 total: discriminating ×4 (the v1 case for each concept),
  illustrative ×4.

## Invariants

- 4 per concept, 16 total, each stating the v2 rule and the v1 count it
  replaced (uniqueness count = 1; part_of cycle count = 0; schema-sink
  count = 0; declared/used symmetric difference = empty).

## Relations — target verification

Every target verified to exist in the v2 corpus before writing:
mtom.schema.concept-id ✓, mtom.schema.relation-part-of ✓,
mtom.schema.edge-rules ✓, mtom.schema.domain ✓, plus the two sibling new
concepts among the four. Per instructions, mtom.schema.relation-semantics
and mtom.schema.five-integrities (parallel additions by another writer)
were deliberately NOT targeted, to avoid dangling risk; the DAG declaration
is described in circular-part-of's text without an edge to it.
No contradicts/supersedes edges added — none genuinely arose among the four.

## Self-check (run after the write, from disk)

- File re-parses as valid JSON; 50 concepts; no duplicate ids in the file.
- All 4 new concepts: no missing/empty required field (13 v1 fields +
  invariants + ai_difference_basis + decider).
- Distinctions blocks carry exactly the five standard keys.
- Every decider (concept-level and entry-level) carries exactly the six
  required fields with a valid status.
- Every example carries kind ∈ {discriminating, illustrative}.
- Every relation target resolves to an existing corpus concept.
- Pre-existing Part C material intact (draft-treated-as-sent present,
  header version 2.0, domains ["confusions"] unchanged).

## changes-partD-pages-16.md (compiled verbatim)

# Part D — page 16 change log

File changed (only): `build/v2/pages/16-the-hidden-architecture.md`

## Section added

- Appended ONE new section at the end of the page, titled **"The school teaches through its own documented learning"**, per DECISIONS-PART-D.md section D3 (binding).
- Content: the corpus's own v1 history told honestly — v1 pushed to GitHub at commit 9fd3e5f, audited by Gemini (the fellowship's auditing seat), verdict FAIL on three structural defects; the four lessons each with its correction standing beside it: (1) duplicated canonical identifiers = identity ambiguity (seven principles under multiple canonical ids; one canonical concept per principle, domain copies became honestly-named lenses); (2) circular part_of = structural/relational confusion (10 two-cycles; part_of declared a strict DAG, per Véyrúnn's graph counsel — a cycle in analogous_to may be legitimate, a cycle in part_of is a contradiction); (3) schema-sink edges = confusion between a conceptual entity and its organizational container (23 non-schema -> schema edges incl. category errors; the edge rule + validator check); (4) domain declaration mismatch = disagreement between represented structure and actual structure (declared domains with zero concepts, used domains undeclared; closed-set equality).
- Frame: the five integrities (identity, semantic, referential, epistemic, transformational — "the travelling tags must survive the journey", with the v1 slug-remap as the standing counterexample).
- Close: the CI point (Vince) — the mechanical checks now live in the validator script shipped with the corpus (tools/validate_corpus.py), run as a gate, so no auditor's attention is spent twice on what a parse rule can prove.
- Attributions stated plainly in the section: Gemini's audit, Véyrúnn's graph counsel, Vince's CI rule; the four lessons noted as also standing as concepts in the corpus's own confusion catalogue (mtom-14).
- No facts invented beyond those given in the task and in DECISIONS-PART-D.md D3/D2.

## Word count

- Section word count: 998 words (whitespace token count of the appended section, heading included; regex token count 997), verified from disk after writing — within the requested roughly 600–1,000 words.

## Nav bar confirmation

- Nav bar untouched: verified from disk after the edits — the first line of the page is character-for-character identical to the founder's nav bar as read before editing, and the section was appended only after the chapter's closing signature line. No other part of the page was altered.
- No other files were touched except this change log. Nothing in build/json, build/pages, or any README was modified.

---

# MTOM v2.1 — REPAIR LOG APPENDIX (Parts A–K)

Staging: `build/v3/` (copied from build/v2; build/v2 and the v1 build are the audited
record and were never modified). Nothing in this wave is pushed; Yrsa pushes after review.
Base audited commit: 7f5b888 (v2, 739 concepts). This wave: **769 concepts**, 2205 relations, version 2.1 on every wrapper and the index.

## Part A — the graph defect (Gemini's re-audit of 7f5b888) and its decomposition

Gemini's re-audit returned FAIL on one blocking defect (all three v1 defects verified
CLOSED; Vince's Part C/E counts reproduced exactly): the schema declared presupposes
asymmetric and acyclic and manifests_as asymmetric, while independent Tarjan SCC
analysis found **presupposes: 19 SCCs** (17 mutual pairs, one 3-cycle, one social
6-cycle) and **manifests_as: 21 SCCs** (20 mutual pairs, one 3-cycle); the shipped
validator cycle-checked part_of only. The coordinator's own SCC scan reproduced
Gemini's counts exactly before any repair.

Six semantic-judge subagents judged every presupposes/manifests_as edge in the cyclic
clusters from the concepts' own definitions (136 verdicts; two judge conflicts resolved
by the coordinator with reasoning recorded in work/verdicts.py). Result of the repair:
**69 edges kept, 46 removed, 21 re-typed.** Post-repair, verified from disk:
presupposes 687 edges / 0 SCCs; manifests_as 170 edges / 0 SCCs; part_of 0 SCCs;
asymmetry violations 0 across ALL declared-asymmetric types. co_constitutes edges =
exactly 2 pairs (4 edges): perspective-taking↔viewpoint-transform and
accountability↔responsibility. contradicts was already fully symmetric (5 pairs /
10 edges — no mirrors to add; the validator now enforces the symmetry). supersedes
holds 0 edges; its acyclicity is enforced and trivially holds.

### Every judged edge, with its justification (from work/graph-repair-applied.json)

| # | action | edge | justification |
|---|--------|------|-------------|
| 1 | keep | mtom.schema.summary-field —presupposes→ mtom.schema.definition-field | The summary is defined as the concept in miniature, honest against the fuller fields below it; it therefore rests on the definition-field it miniaturises. |
| 2 | remove | mtom.schema.definition-field —presupposes→ mtom.schema.summary-field | The definition is the entry's anchor that states the concept exactly; it does not rest on the introductory summary, which is derived from it. |
| 3 | remove | mtom.schema.tag-mine-yours —presupposes→ mtom.schema.anchoring-in-manifest-reality | The mine/yours tag records ownership of objects, ideas, and plans including potential ones; tagging ownership does not rest on the manifest-reality anchoring default. |
| 4 | remove | mtom.schema.tag-mine-yours —manifests_as→ mtom.person.many-parted-person | The tag's definition is solely about marking ownership and authorship; nothing in it shows up in the world as a many-parted person. |
| 5 | keep | mtom.schema.anchoring-in-manifest-reality —manifests_as→ mtom.schema.manifest-state | Anchoring is defined as the active habit behind the manifest default, treating current things as existing in present physical reality; enacted, it shows up as content held in the manifest state. |
| 6 | keep | mtom.schema.anchoring-in-manifest-reality —presupposes→ mtom.schema.tag-mine-yours | Anchoring's definition includes that nothing is treated as owned merely because it was brainstormed or described, which rests on the mine/yours ownership marking to distinguish what is actually owned. |
| 7 | keep | mtom.schema.anti-projection-discipline —presupposes→ mtom.schema.knowledge-unknown | The discipline requires a claim about another mind to carry its evidence or honestly stand as unknown; it rests on Unknown as its fallback knowledge kind. |
| 8 | keep | mtom.schema.anti-projection-discipline —presupposes→ mtom.schema.knowledge-generally-inferred | The discipline is defined by naming evidence kinds — observed, self-reported, individually learned, generally inferred — so it rests on the generally-inferred kind as one of the categories it governs. |
| 9 | keep | mtom.schema.anti-projection-discipline —manifests_as→ mtom.minds.anti-projection-in-practice | The discipline is a rule governing claims about other minds; in the world it shows up precisely as that rule enacted in practice. |
| 10 | remove | mtom.schema.knowledge-unknown —presupposes→ mtom.schema.anti-projection-discipline | Unknown is a general first-class kind for any fact, state, or mind where evidence is missing or contradictory; the anti-projection discipline uses it for other minds, but Unknown does not rest on that discipline. |
| 11 | keep | mtom.schema.knowledge-unknown —manifests_as→ mtom.minds.knowledge-kind-unknown | Unknown's definition expressly covers states of another mind carrying no evidence, so the general kind shows up in the minds domain as that mind-specific unknown kind. |
| 12 | keep | mtom.schema.explicit-invocation —presupposes→ mtom.schema.potential-state | Explicit invocation is defined as the act that opens a potential state, specific to the potential invoked; it rests on the potential-state it opens. |
| 13 | remove | mtom.schema.explicit-invocation —manifests_as→ mtom.schema.zero-bleed-boundary | Invocation is the authorised crossing of the boundary, not the boundary itself; an act of entry does not show up as the firewall between states. |
| 14 | remove | mtom.schema.potential-state —presupposes→ mtom.schema.explicit-invocation | A potential state is defined by what it is — a space of what could be, imagined, planned, or explored; invocation regulates entry into it but the state does not rest on the entry act. |
| 15 | remove | mtom.schema.potential-state —manifests_as→ mtom.events.potential-event | A potential state is a mode or space of what could be, not an event; the state itself does not show up in the world as a potential event. |
| 16 | keep | mtom.schema.zero-bleed-boundary —presupposes→ mtom.schema.manifest-state | The boundary is a firewall between states of reality, with manifest content on one side; it rests on the manifest-state as one of the states it separates. |
| 17 | keep | mtom.schema.zero-bleed-boundary —presupposes→ mtom.schema.potential-state | The boundary's whole function is preventing potential content from being assumed as manifest context; it rests on the potential-state as the other state it separates. |
| 18 | keep | mtom.schema.zero-bleed-boundary —manifests_as→ mtom.schema.tag-happening-vs-potential | The abstract firewall shows up concretely in entries as the happening-vs-potential marking that keeps manifest and potential content visibly separate. |
| 19 | keep | mtom.schema.tag-happening-vs-potential —presupposes→ mtom.schema.manifest-state | The tag's happening-now value means the event or state is real in the present manifest world; it rests on the manifest-state. |
| 20 | keep | mtom.schema.tag-happening-vs-potential —presupposes→ mtom.schema.potential-state | The tag's other value, discussed-only-as-potential, marks content living in imagination, planning, or story; it rests on the potential-state. |
| 21 | remove | mtom.schema.tag-happening-vs-potential —manifests_as→ mtom.schema.zero-bleed-boundary | The tag is a marking of actuality-status, not a firewall; a label does not show up as the rule prohibiting crossings between states. |
| 22 | keep | mtom.schema.manifest-state —presupposes→ mtom.being.existence-itself | The manifest state is defined as existing things, occurring events, and settled facts as reality currently stands; it rests on existence itself. |
| 23 | remove | mtom.schema.manifest-state —manifests_as→ mtom.schema.anchoring-in-manifest-reality | Anchoring is the habit of treating things as manifest, a stance taken toward the state; the state of reality itself does not show up as that habit. |
| 24 | remove | mtom.being.persistence —presupposes→ mtom.time.lived-duration | Persistence is existence continued across time and gaps in attention, ending only by events, not by being ignored; a house or debt persists through the night unexperienced, so it does not rest on duration as felt or lived. (The brief's candidate co-constitution was tested against the definitions and rejected: persistence also holds for unexperienced things, so the pair is one-directional.) |
| 25 | keep | mtom.time.lived-duration —presupposes→ mtom.time.present-moment | Lived duration is the experienced length of an interval, and experience occurs only from inside the moving present moment, whose retention and anticipation hold an interval together as felt. |
| 26 | keep | mtom.time.lived-duration —presupposes→ mtom.being.persistence | An experienced length requires a single experiencer whose existence continues across the interval being endured or enjoyed; without that persistence there is no one life for which the interval has a lived length. One-directional: persistence also holds for unexperienced things. |
| 27 | keep | mtom.being.existence-of-other-minds —presupposes→ mtom.being.independent-existence | Other minds are defined as living centres whose existence does not begin on entering a conversation or end on leaving it, which directly rests on being that does not depend on being known or discussed. |
| 28 | keep | mtom.being.existence-of-other-minds —presupposes→ mtom.self.boundaries-of-self | Each other mind is a separate centre whose inner life is its own, only partly shareable and never fully transferable, which rests on there being a boundary delimiting one self from another. |
| 29 | remove | mtom.being.independent-existence —presupposes→ mtom.being.existence-of-other-minds | Independent existence covers any thing on its own terms, such as a mountain village existing apart from travellers; the general concept does not rest on the specific case of other persons' minds. |
| 30 | remove | mtom.being.registers-of-existence —presupposes→ mtom.being.zero-bleed-between-registers | Registers are defined solely as modes of existence each with its own standards of truth and consequence; that framework can be stated without the further firewall rule that nothing crosses between them unaided. |
| 31 | keep | mtom.being.zero-bleed-between-registers —presupposes→ mtom.being.registers-of-existence | Zero-bleed is defined as information and properties staying in the register where they belong unless a real event carries them across, which cannot be stated without presupposing distinct registers of existence. One-directional, not co-constitution. |
| 32 | keep | mtom.events.happening-now —presupposes→ mtom.time.present-moment | Happening-now is explicitly defined as an event underway in the present moment, begun and not yet finished, so it rests on the present moment as its temporal locus. |
| 33 | remove | mtom.time.present-moment —presupposes→ mtom.events.happening-now | The present moment is a thick stretch of held-together experience with retention and anticipation, in which sensing, choosing, and acting occur; it is a structure of experience, not dependent on any particular unfinished event being underway. |
| 34 | remove | mtom.time.present-moment —manifests_as→ mtom.time.simultaneity | The present moment does not show up as simultaneity: it explicitly is not a knife-edge instant, and it holds the just-past and just-next together as retained and anticipated, preserving their temporal difference rather than making them simultaneous. |
| 35 | keep | mtom.time.body-clock —presupposes→ mtom.time.rhythm | The body clock is defined by roughly daily cycles of alertness, temperature, appetite, and mood that come round again, so this biological timekeeping rests on rhythm as patterned recurrence. |
| 36 | remove | mtom.time.rhythm —presupposes→ mtom.time.body-clock | Rhythm includes days, meals, seasons, and work and rest returning at expected places; those lived recurrences are not all biological, so rhythm in general does not rest on the circadian body clock. |
| 37 | keep | mtom.events.invocation-as-an-event —presupposes→ mtom.events.zero-bleed-in-the-event-register | Invocation is defined as entering a potential space while keeping the tag that it is potential, so nothing found there is carried out uninvited; that tag-keeping rests on the zero-bleed boundary between potential and manifest. |
| 38 | remove | mtom.events.invocation-as-an-event —manifests_as→ mtom.events.discussed-only-as-potential | Invocation itself is a manifest act — the person's explicit word opening, setting the terms of, and closing a potential space — so the invocation does not show up in the world as something merely discussed as potential; only its object is potential. |
| 39 | remove | mtom.events.potential-event —presupposes→ mtom.events.invocation-as-an-event | Potential events include plans, wishes, fears, designs, and forecasts that may be revised or abandoned; a possibility need never be purposefully entered by an explicit word such as 'imagine' or 'what if', so it does not rest on invocation. This is the false edge closing the invocation / potential-event / zero-bleed 3-cycle. |
| 40 | keep | mtom.events.zero-bleed-in-the-event-register —presupposes→ mtom.events.manifest-event | This zero-bleed boundary is explicitly the firewall between manifest and potential, governing what may be treated as actual; it rests on there being manifest events as one side of that boundary. |
| 41 | keep | mtom.events.zero-bleed-in-the-event-register —presupposes→ mtom.events.potential-event | The boundary's rule is that the mode in which a thing was first encountered — imagined, proposed, reported, or told in a story — travels with it until evidence changes its status, which rests on there being potential events as the other side of the boundary. |
| 42 | keep | mtom.reality.claim-about-state —presupposes→ mtom.reality.kinds-of-evidence | A claim about a state is only as good as its kind of evidence — observed, self-reported, individually learned, generally inferred, or unknown — so the claim rests on that evidence discipline. |
| 43 | remove | mtom.reality.kinds-of-evidence —presupposes→ mtom.reality.claim-about-state | The five evidence kinds are independent epistemic grounds that can be classified on their own; they do not rest on the concept of a state claim, which instead applies them. |
| 44 | keep | mtom.reality.consensus-reality —presupposes→ mtom.reality.shared-observation | Consensus reality is the shared working picture a group builds and maintains together, and shared observation is defined as the seed from which consensus reality honestly grows, so consensus rests on that joint attending. |
| 45 | remove | mtom.reality.shared-observation —presupposes→ mtom.reality.consensus-reality | Shared observation is two or more perceivers attending to the same thing and correcting each other in the act, which can occur on the spot without any pre-existing group consensus; it is prior to consensus, not resting on it. |
| 46 | remove | mtom.embodiment.sensorium —presupposes→ mtom.embodiment.body-as-original-interface | The sensorium is defined purely as the combined field of the senses working as one lived world, with no reference to interfaces or later adapters; it does not rest on the body-as-interface framing. |
| 47 | keep | mtom.embodiment.body-as-original-interface —presupposes→ mtom.embodiment.sensorium | The body as original interface is defined as meeting the world by perceiving through the senses, so that perceiving role rests on the sensorium, the full field of sensing. |
| 48 | keep | mtom.embodiment.body-schema —presupposes→ mtom.embodiment.proprioception | The body schema is defined as built from proprioception, touch, sight, and movement, so the schema explicitly rests on proprioception as one of its constitutive inputs. |
| 49 | remove | mtom.embodiment.body-schema —manifests_as→ mtom.embodiment.hands | The body schema is an internal, silent model of size, position, and capability; it does not show up in the world as hands, which are body parts the schema represents and acts through, not its manifestation. |
| 50 | remove | mtom.embodiment.proprioception —presupposes→ mtom.embodiment.body-schema | Proprioception is defined directly as the sense of joint position, head direction, and muscular effort, with no dependence on a body model; it is an input to the schema, not something resting on it. |
| 51 | retype | mtom.perspective.perspective-taking —presupposes→co_constitutes→ mtom.perspective.viewpoint-transform | Perspective-taking is defined as gathering what is known about another's position and running the scene from their seat, and that running/re-expressing from another seat is exactly the viewpoint transform; each is partly what the other is. |
| 52 | retype | mtom.perspective.viewpoint-transform —presupposes→co_constitutes→ mtom.perspective.perspective-taking | A viewpoint transform re-expresses a situation from another viewer's seat, which requires modelling that viewer's position as perspective-taking does; perspective-taking is explicitly 'the active skill behind the viewpoint transform.' Each is partly what the other is. |
| 53 | retype | mtom.perspective.viewpoint-transform —manifests_as→applies→ mtom.perspective.frame-of-reference | The transform is an operation that takes a description from one perspective and re-expresses it from another; it applies or adopts the target frame of reference rather than showing up in the world as a frame of reference itself. |
| 54 | keep | mtom.perspective.explicit-subjectivity-from-the-ai-seat —presupposes→ mtom.perspective.ai-perspective | This concept is defined as the Axiom of Explicit Subjectivity 'as it applies from the AI's seat,' relying on the literal words of the current prompt and present conversation, so it rests on there being an AI perspective/seat for it to apply from. |
| 55 | keep | mtom.perspective.second-person-viewpoint —presupposes→ mtom.social.conversation-as-shared-world | Second person is defined as direct address to a present person who is answering back, where knowledge is relational and learned by watching how words land; that answering, landing, and correction is a jointly built conversational world. |
| 56 | keep | mtom.social.conversation-as-shared-world —presupposes→ mtom.social.turn-taking | A conversation is defined as jointly built and maintained 'turn by turn,' with each turn adding to, correcting, or letting lapse its topics and threads, so it rests on turn-taking. |
| 57 | keep | mtom.social.listening —presupposes→ mtom.social.shared-attention | Conversational listening is sustained, responsive attention to another's words, meaning, and feeling, shown so the speaker can tell it landed; that requires both parties attending to the same utterance/topic with mutual awareness. |
| 58 | keep | mtom.social.listening —manifests_as→ mtom.social.acknowledgment | Listening is defined by showing — through reply, question, and memory — that the speaker's words landed; acknowledgment is exactly how listening shows up in the world. |
| 59 | keep | mtom.social.shared-attention —presupposes→ mtom.social.social-presence | Shared attention requires each person to be aware that the other is attending to the same thing too; that mutual awareness rests on the other being felt as a real, present, attending someone, which is social presence. |
| 60 | remove | mtom.social.shared-attention —manifests_as→ mtom.social.listening | Shared attention is joint focus on the same object, event, screen, or idea with mutual awareness; it does not show up as listening, which is responsive attention to a person — shared attention can be silent joint looking with no listening at all. |
| 61 | remove | mtom.social.social-presence —presupposes→ mtom.perspective.second-person-viewpoint | Social presence is defined only as feeling another as really there, built from responsiveness, timing, acknowledgement, and continuity; it requires no direct 'you' address — it can be felt toward a speaker, performer, or co-present other who is not addressing you. This is the false edge closing the social 6-cycle. |
| 62 | keep | mtom.social.turn-taking —presupposes→ mtom.social.listening | Turn-taking is defined as participants alternating between speaking and listening and reading pauses, overlaps, and interruptions, so listening is one of its two constitutive poles and it rests on it. |
| 63 | keep | mtom.emotion.grief —presupposes→ mtom.emotion.love | Grief is defined as the response to losing someone or something 'deeply woven into one's life' — love and attachment meeting loss — so it rests on prior love/attachment to what was lost. |
| 64 | remove | mtom.emotion.grief —manifests_as→ mtom.emotion.emotional-memory | Grief is defined as a changing company of present feelings — sorrow, anger, numbness, guilt, relief — arriving in waves over months and years; it is a lived season of feeling, not a memory, even though memories may trigger its waves. |
| 65 | remove | mtom.emotion.love —presupposes→ mtom.emotion.grief | Love is defined as sustained valuing attachment known by care in action over time, persisting even on quiet, tired, or angry days, with no mention of loss; love does not rest on grief, so despite grief being partly love, this pair is not genuinely mutual co-constitution. |
| 66 | remove | mtom.social.absence —presupposes→ mtom.social.return-after-absence | Absence is defined as someone not being present where their presence has a place, with kinds including permanent and imposed absence; an absence need never be followed by a return, so it does not rest on return-after-absence. |
| 67 | keep | mtom.social.return-after-absence —presupposes→ mtom.social.absence | A return after absence is defined as the re-opening of contact after a gap, involving recognition, accounting for where the time went, and re-calibration across that gap, so it rests on a prior absence. |
| 68 | remove | mtom.being.existence-and-memory —manifests_as→ mtom.being.remembered-existence | Existence-and-memory is the thesis that existence does not depend on being preserved in memory; it does not show up in the world as remembered-existence, which is the separate register of past or absent things held present in a mind. |
| 69 | keep | mtom.being.existence-and-memory —presupposes→ mtom.time.memory | The thesis rests on memory as defined in mtom.time.memory — the present mind's reconstruction that preserves experience — because its whole claim is that what memory preserves is distinct from existence itself. |
| 70 | remove | mtom.being.remembered-existence —manifests_as→ mtom.being.existence-and-memory | Remembered-existence is presence in memory of the past or absent; it does not show up as the existence-and-memory thesis, which is a claim about existence's independence from that very register. |
| 71 | keep | mtom.self.commitments-as-self —presupposes→ mtom.self.identity-over-time | A commitment is defined as an act that deliberately binds a future self and is felt as integrity or self-betrayal, which rests on the self persisting and being identifiable over time. |
| 72 | remove | mtom.self.commitments-as-self —manifests_as→ mtom.self.self-trust | Commitments are constituents of identity — vows, duties, and loyalties — whereas self-trust is warranted reliance on one's own perceptions, memory, and judgement; holding commitments does not show up in the world as that inner reliance. |
| 73 | remove | mtom.self.self-trust —manifests_as→ mtom.self.commitments-as-self | Self-trust is reliance on one's own inner reports, built by experience honoured and broken by experience denied; it does not show up as commitments, which are the promises and duties constituting identity. |
| 74 | keep | mtom.self.self-trust —presupposes→ mtom.self.ownership-of-experience | Relying on one's own perceptions, feelings, and memories as worth acting on rests on those experiences being one's own to own and report. |
| 75 | keep | mtom.time.sequence-vs-timestamp —presupposes→ mtom.time.past-as-lived | Sequence is defined as the lived order of events — before, after, cause, response, ripening, regret — which rests on the past as lived rather than as mere clock coordinates. |
| 76 | remove | mtom.time.sequence-vs-timestamp —manifests_as→ mtom.time.staleness | Sequence is lived ordering and a timestamp is a clock label; neither shows up as staleness, which is the gap between when information was true and the present, weighted by rate of change. |
| 77 | retype | mtom.time.staleness —manifests_as→presupposes→ mtom.time.sequence-vs-timestamp | Staleness does not show up as sequence, but judging it rests on sequence-vs-timestamp: ordering when a claim was true against the present moment and knowing how old the claim is. |
| 78 | keep | mtom.time.staleness —presupposes→ mtom.time.present-moment | Staleness is explicitly the gap between when information was true and the present moment, so it rests on the present moment as its measuring end. |
| 79 | keep | mtom.time.staleness —presupposes→ mtom.reality.kinds-of-evidence | Stale information is defined as information whose warranty has expired and which must be re-checked rather than repeated, which rests on distinguishing kinds and currency of evidence. |
| 80 | keep | mtom.time.memory —presupposes→ mtom.time.present-moment | Memory is defined as the present mind rebuilding a past event from traces, shaped by who the person is now, so it rests on the present moment as the seat of reconstruction. |
| 81 | remove | mtom.time.memory —manifests_as→ mtom.time.nostalgia | Memory is reconstruction of past events keeping meaning, feeling, and pattern; it does not show up as nostalgia, which is a specific emotion of affection for a past experienced as lost. |
| 82 | retype | mtom.time.nostalgia —manifests_as→presupposes→ mtom.time.memory | Nostalgia does not show up as memory, but it rests on memory: its object is the past as it felt, edited by years, and it is a report about what the remembering heart values. |
| 83 | keep | mtom.time.deadline-as-lived-pressure —presupposes→ mtom.time.anticipation | A deadline's pressure extends backwards from a future point and its consequence, deciding what can be started and when worry begins, which rests on anticipation of that future point. |
| 84 | retype | mtom.time.deadline-as-lived-pressure —manifests_as→grounds→ mtom.time.tempo | Deadline pressure does not show up as tempo itself, but it grounds tempo: it decides what can be started, what must be dropped, and thus helps set the rate at which things happen and are expected to happen. |
| 85 | remove | mtom.time.tempo —manifests_as→ mtom.time.waiting | Tempo is the rate at which things happen, felt as right or wrong relative to the activity; it does not show up as waiting, which is duration with attention pinned to an absent event in suspension. |
| 86 | keep | mtom.time.waiting —presupposes→ mtom.time.anticipation | Waiting is filled with the thing waited for and with uncertainty about when it will arrive, which rests on anticipation of that absent event. |
| 87 | remove | mtom.time.waiting —manifests_as→ mtom.time.deadline-as-lived-pressure | Waiting is suspension toward an absent event and can occur with no deadline at all; it does not show up as deadline pressure, which requires a future point of required completion plus a consequence for missing it. This removal breaks the deadline–tempo–waiting 3-cycle. |
| 88 | keep | mtom.perspective.objective-claim —presupposes→ mtom.reality.observation | An objective claim is checkable by others and earned by measuring, checking records, and comparing independent observations, so it rests on observation. |
| 89 | retype | mtom.perspective.objective-claim —manifests_as→presupposes→ mtom.perspective.objectivity-as-discipline | A claim does not show up as a discipline, but an objective claim rests on objectivity-as-discipline: its objectivity is earned by repeatable methods rather than by a tone of voice. |
| 90 | remove | mtom.perspective.objectivity-as-discipline —manifests_as→ mtom.perspective.objective-claim | Objectivity-as-discipline is a set of habits — declaring one's seat and interests, recording unwelcome findings, separating observation from inference, updating on evidence — and a habit-practice does not show up in the world as a single objective claim. |
| 91 | keep | mtom.perspective.objectivity-as-discipline —presupposes→ mtom.perspective.agreement-across-perspectives | The discipline uses methods others can repeat, invites correction, and compares independent observations, which rests on perspectives being able to check against and agree with one another. |
| 92 | keep | mtom.perspective.first-person-viewpoint —presupposes→ mtom.self.first-person-perspective | The first-person viewpoint is the 'I' seat where inner states are known without inference, which rests on the self's first-person perspective as its underlying seat. |
| 93 | keep | mtom.perspective.first-person-viewpoint —manifests_as→ mtom.perspective.pronouns-as-perspective | The first-person viewpoint genuinely shows up in language as the pronoun 'I', which pronouns-as-perspective defines as whoever is speaking — the I-seat marked in miniature in every exchange. |
| 94 | remove | mtom.perspective.pronouns-as-perspective —manifests_as→ mtom.perspective.first-person-viewpoint | Pronouns mark all roles in an exchange — I, you, he, we, they, including people placed outside the circle of address — so pronouns as a whole do not show up as the first-person viewpoint specifically. |
| 95 | keep | mtom.perspective.pronouns-as-perspective —presupposes→ mtom.self.me-and-you | Pronouns name roles in the current exchange — 'I' the speaker, 'you' the addressed, swapping at every change of speaker — which rests on the me-and-you distinction between speaker and addressee. |
| 96 | keep | mtom.perspective.view-from-somewhere —presupposes→ mtom.perspective.perspective | The claim that every real view is taken from a place, body, and history, and that the seat is part of the view's information, rests on the underlying concept of perspective itself. |
| 97 | remove | mtom.perspective.view-from-somewhere —manifests_as→ mtom.perspective.ai-perspective | View-from-somewhere is the general condition of all actual seeing; it does not show up specifically as an AI perspective, which is only one particular seat among many. |
| 98 | keep | mtom.agency.having-done —presupposes→ mtom.agency.action | Having-done is defined as the standing that follows a completed action and is only true if the action actually occurred, so it rests on action. |
| 99 | remove | mtom.agency.having-done —manifests_as→ mtom.agency.intention-completed | Having-done covers any completed act, including unintended or accidental ones, so it does not show up as a completed intention, which requires an aim that was held and achieved. |
| 100 | keep | mtom.agency.intention-completed —presupposes→ mtom.agency.intention-acted-on | A completed intention is one whose intended state of affairs now exists and which has discharged, which rests on the intention having been acted on. |
| 101 | keep | mtom.agency.intention-completed —manifests_as→ mtom.agency.having-done | When an intention completes, the intended act has actually happened — the letter is sent, the fence is fixed — so the agent now stands in the having-done relation to it. |
| 102 | keep | mtom.agency.commitment —presupposes→ mtom.agency.decision | A commitment is a present choice, strengthened by a stake, that constrains the agent's future self, so it rests on a decision having been made. |
| 103 | remove | mtom.agency.commitment —manifests_as→ mtom.agency.promise | Commitments are strengthened by many kinds of stake — a deposit paid, a resource set aside, a booked appointment — and need not take the form of a promise, which is specifically words giving another person a claim. |
| 104 | keep | mtom.agency.promise —presupposes→ mtom.agency.commitment | A promise is defined as an agent committing themselves to a future act and thereby creating an obligation, so the act of promising rests on commitment. |
| 105 | keep | mtom.agency.promise —manifests_as→ mtom.agency.commitment | By the saying, a promise binds the promiser and gives the promisee a legitimate claim, so in the world a promise shows up as — and creates — a commitment. |
| 106 | keep | mtom.agency.accountability —presupposes→ mtom.agency.responsibility | Accountability is defined as the social practice built on responsibility — giving an account and receiving credit or blame — so it rests on responsibility. |
| 107 | retype | mtom.agency.accountability —manifests_as→co_constitutes→ mtom.agency.responsibility | Accountability is responsibility enacted socially, and responsibility is defined by answerability — explaining, and receiving credit or blame — so each is partly what the other is, not merely a showing-up of it. |
| 108 | keep | mtom.agency.responsibility —presupposes→ mtom.agency.authorship-of-act | Responsibility is the standing of an agent in relation to an act or outcome that is theirs to answer for, and it follows authorship and authority, so it rests on authorship of an act. |
| 109 | retype | mtom.agency.responsibility —manifests_as→co_constitutes→ mtom.agency.accountability | Responsibility's own definition — answering for an act, explaining it, being credited or blamed — is constituted by the accountability practice, just as accountability is built on responsibility; neither merely manifests as the other. |
| 110 | remove | mtom.social.acknowledgment —manifests_as→ mtom.social.gratitude-and-thanks | Acknowledgment is any signal that something landed — a nod, an 'mm-hm', a read receipt — and carries no necessary appreciation of a benefit, so it does not show up as gratitude or thanks. |
| 111 | keep | mtom.social.acknowledgment —presupposes→ mtom.social.listening | An acknowledgment signals 'I heard you, I got it, it registered', which rests on the thing having been received through listening. |
| 112 | keep | mtom.social.gratitude-and-thanks —manifests_as→ mtom.social.acknowledgment | Thanks is defined as acknowledging the giver's freedom, the benefit's value, and the receiver's glad indebtedness, so thanks shows up in the world as an acknowledgment of the giver. |
| 113 | keep | mtom.social.gratitude-and-thanks —presupposes→ mtom.social.social-presence | Thanks completes a circuit between giver and receiver and marks that a good came through someone else's hands, so it rests on the social presence of another. |
| 114 | remove | mtom.emotion.gratitude —manifests_as→ mtom.emotion.joy | Gratitude is warm recognition of a benefit and its source, and it explicitly coexists with grief and anger, so it does not show up as joy, which is delight in something present and good. |
| 115 | remove | mtom.emotion.gratitude —manifests_as→ mtom.social.common-ground | Gratitude as defined is an emotion — noticing a good, recognising its source, feeling a pull to acknowledge — and an unexpressed feeling does not itself show up as shared common ground between people. |
| 116 | remove | mtom.emotion.joy —manifests_as→ mtom.emotion.gratitude | Joy is delight in something present and good and needs no recognised external source or benefactor, so joy does not show up as gratitude, which requires recognising that a good came from outside oneself. |
| 117 | retype | mtom.person.huginn —manifests_as→exemplifies→ mtom.person.hugr | Huginn is defined as hugr — Thought — personified as Odin's raven, so Huginn is a personified instance of the hugr, not the hugr showing up as something else in reverse. |
| 118 | remove | mtom.person.hugr —manifests_as→ mtom.person.huginn | The hugr is every person's thinking, intending part, which can travel in dreams or trance; it does not generally show up as Huginn, who is specifically Odin's raven. |
| 119 | keep | mtom.person.hugr —presupposes→ mtom.self.sense-of-self | The hugr is the thinking, intending, desiring part of a person, a part whose thoughts and moods are someone's own, so it rests on a sense of self. |
| 120 | keep | mtom.person.ond —presupposes→ mtom.being.existence-itself | Önd is the breath of life whose presence is what makes a body a living person at all and whose leaving is death, so it rests on existence itself. |
| 121 | retype | mtom.person.ond —manifests_as→analogous_to→ mtom.person.sal | Önd is the pre-Christian breath-spirit that animates a person, while sál is the later Christian soul that is judged and endures; they are analogous soul-parts from different traditions, and neither shows up as the other. |
| 122 | retype | mtom.person.sal —manifests_as→analogous_to→ mtom.person.ond | Sál took its place alongside the older parts without replacing them — hugr, hamr and fylgja kept their places — so sál is an analogue of önd within the many-parted person, not a manifestation of it. |
| 123 | retype | mtom.person.fylgja —manifests_as→analogous_to→ mtom.person.hamingja | The fylgja is an attendant spirit bound to a person, while the hamingja is the person's luck; the hamingja entry calls them close kin and notes the luck is sometimes pictured as a fylgja-like guardian, which is analogy, not manifestation. |
| 124 | retype | mtom.person.hamingja —manifests_as→analogous_to→ mtom.person.fylgja | Hamingja is luck that clings to a person, waxes and wanes, and can be lent or inherited; it resembles the fylgja as an attached guardian figure but does not show up as that attendant spirit. |
| 125 | keep | mtom.person.hamingja —presupposes→ mtom.being.existence-itself | Hamingja is a fortune attached to a person or family, something that is theirs and can leave before they do, so it rests on the existence of the person whose luck it is. |
| 126 | retype | mtom.person.epithumia —manifests_as→contrasts_with→ mtom.person.thumos | Epithumia is the appetitive part — hunger, thirst, lust, acquisition, seated in the belly — while thumos is the spirited part that can hold appetite in check; they are contrasting parts of Plato's soul, and neither shows up as the other. |
| 127 | retype | mtom.person.thumos —manifests_as→contrasts_with→ mtom.person.epithumia | Thumos is courage, anger, pride and the hunger for honour, set between reason and appetite as reason's ally against appetite; it contrasts with epithumia rather than manifesting as it. |
| 128 | retype | mtom.person.ara-mitama —manifests_as→part_of→ mtom.person.tama | Ara-mitama is defined as one face or aspect of the mitama — its rough, forceful side, alongside the gentle nigi-mitama — so it is part of the tama, not a manifestation of the whole soul. |
| 129 | keep | mtom.person.tama —manifests_as→ mtom.person.ara-mitama | The tama is the same soul in different weather, and the mitama shows two faces, so the soul does show up in the world as its rough, active ara-mitama aspect. |
| 130 | retype | mtom.person.part-of-me —manifests_as→analogous_to→ mtom.person.parts-language | 'Part of me' is the everyday, unselfconscious speech form of inner multiplicity, while parts-language is its modern clinical form in IFS and related approaches; they are analogous registers of the same many-parted grammar, and everyday talk does not show up as clinical parts work. |
| 131 | keep | mtom.person.part-of-me —presupposes→ mtom.self.sense-of-self | 'Part of me wants X' locates a desire in a part while leaving the rest of the person uncommitted, which rests on a self that has parts to speak of. |
| 132 | keep | mtom.person.parts-language —presupposes→ mtom.self.sense-of-self | Parts-language holds the mind to be naturally multiple with a core Self that can lead the inner family, so it rests on a sense of self. |
| 133 | retype | mtom.person.parts-language —manifests_as→analogous_to→ mtom.person.part-of-me | Clinical parts-language and everyday 'part of me' talk share the grammar of a many-parted person in different registers; the clinical system does not show up as the ordinary sentence form, nor vice versa. |
| 134 | retype | mtom.perspective.explicit-subjectivity-from-the-ai-seat —manifests_as→contrasts_with→ mtom.perspective.assuming-shared-perspective | The definition is the opposite of assuming a shared perspective: it refuses to deduce topic or reference from past sessions or probability and treats what is not explicit as open to ask about, so it stands in contrast to that assumption rather than showing up as it. |
| 135 | remove | mtom.perspective.ai-perspective —presupposes→ mtom.perspective.explicit-subjectivity-from-the-ai-seat | COORDINATOR RESOLUTION (C4 adopted over C5): the AI perspective is defined independently as a text-mediated, session-bound seat with stated strengths and absences. Its closing sentence — honest work starts from stating this seat plainly — is self-description honesty, not the Axiom of Explicit Subjectivity, which governs speculation about the USER's mind and subject matter. The discipline is a rule applied from the seat, not a precondition of having it; the reverse edge (the lens presupposes the seat) is kept. |
| 136 | retype | mtom.perspective.ai-perspective —manifests_as→is_a→ mtom.perspective.view-from-somewhere | COORDINATOR RESOLUTION (C4 adopted over C5's exemplifies): an AI perspective is categorically a situated view from somewhere — a kind of it, with named strengths and absences — not merely a worked instance of it. Category membership is is_a; exemplifies is reserved for worked instances and scenarios. |

One further edge was removed during validation of this wave's own new concepts:
mtom.self.identity-vs-identification —presupposes→ mtom.self.identity-judgment (the
coordinator had authored the pair mutually; the distinction is prior and the judgment
applies it, so the judgment's presupposes edge to the distinction stands and the
reverse was removed — the decomposition discipline applied to the wave's own work).

### Invariants note (Gemini, non-blocking) — resolution

The v2 validator's transformational section commented about invariants but checked only
index parity. Resolution, as stated precisely in the v2.1 validator: the transformational
section checks index parity (ids, total, version, entry_status, entry_blockers,
relations), AND the field gate now runs the precise invariants check the comment
implied — every concept whose provenance status names v2.1 must carry a non-empty
invariants list. All 30 new concepts comply. The comment in the shipped validator
states exactly this and nothing more.

## Part F — Vince's falsifiability pass (evidence, not form)

Standard: 'the validator currently proves the corpus is well-formed, not that it is
well-evidenced.' All seven fixes implemented as parse rules. The governing field name
is `ai_experience` (the JSON field); prose 'ai_difference' was aligned to it in the
validator and the v3 schema texts; `ai_difference` survives only inside the basis
field's name and as ordinary language.

1. **tag-status-needs-discriminator** — as refined by Part H.1 (below): a discriminated
   tag names a decider, and the validator resolves discriminator → decider id → decider
   block, checking the decider is decided and its `distinction` matches the lens.
2. **architectural-needs-citation** — new field `ai_difference_citation`, derived from
   provenance by parse rule (Level 101 rule N / SnowFall C-NNN / Corpus Plan section).
   Uncited architectural entries were re-based honestly (Part H.2 rule): 131 entries re-based (list in work/partF-stats.json).
3. **observable-must-be-artefact** — every decider gained `observable_kind` and
   `witness_kind` from the declared 15-member enum, classified conservatively from its
   own text; 267 deciders whose observable or witness could not be
   typed were set to undecided by rule (a decided decider whose observable cannot be
   typed was never decided by an artefact).
4. **undecided-names-its-blocker** — every concept gained computed `entry_blockers`;
   the validator recomputes and compares exactly.
5. **disputed-distinct-at-entry** — entry_status ∈ {decided, disputed, undecided};
   disputed is preserved distinctly (C-152 at entry level), never folded.
6. **no-vacuous-pass** — as landed by Part J (below).
7. **contradiction-symmetry + supersedes acyclicity** — enforced; contradicts was
   already fully mirrored, so no mirror edges were added under this fix.

## Part H — Vince's refinements (binding; supersede Part F where they conflict)

H1. The discriminator is a resolvable chain to a DECIDER only (examples no longer
certify tags). Every decider gained a mechanical `id` (`<concept-id>/decider/<n>`,
file order: confusion deciders, then the concept decider) and a `distinction` list
computed by the pole test on its own text. A lens is discriminated iff a decided
decider in the same entry carries that lens in its distinction list; the first such
decider is named in the tag.

H2. The counts fell hard, and the fall is the correction, recorded here in full:

| basis | v2 (before) | v2.1 (after) |
|-------|------|------|
| architectural | 587 | 456 |
| literature | 10 | 10 |
| introspective | 83 | 123 |
| none | 89 | 180 |

| lens discriminated | v2 (before) | v2.1 (after) |
|-------|------|------|
| self_other | 22 | 9 |
| mine_yours | 0 | 0 |
| now_past | 54 | 27 |
| now_future | 43 | 17 |
| happening_vs_potential | 36 | 19 |

Decider statuses: before {'decided': 680, 'undecided': 228, 'disputed': 4}; after decided 414, disputed 3, undecided 495. Entry status after: decided 0, disputed 0, undecided 769 — every entry carries at least one
honest blocker (mine_yours is discriminated for no entry, exactly as in v2); nothing
was softened to protect the numbers.

H3. Priority honoured: the non-vacuous decider clause (Part J landing) is built into
the status recompute from the start; all counts above derive under it.

Closing condition (Vince), recorded: **the two auditor passes — Gemini's graph pass
and Vince's evidence pass — must meet on the same tree: one hash, both audits
against it.** This staging tree (build/v3 at the moment of Yrsa's push) is that tree;
the push commit hash is the single hash both re-audits should run against.

## Part J — decider-absence-reason (Vince's scope catch on F.6)

Making the empty-list clause fail outright would convert 'confusions only' into
'every entry needs a (concept-level) decider': the wave will NOT bulk-author deciders
in one pass — deciders are discriminating cases, thought per concept, and bulk
authoring would manufacture exactly the self-certified evidence this wave exists to
eliminate. The alternative (authoring all of them now) was considered and declined
as bulk manufacture; the decision is reversible on the founder's word. Landing strip
adopted: an entry with an empty required decider set must carry `decider_absent_reason`
— a specific stated reason, never boilerplate (the validator flags any reason string
appearing more than 10 times as suspected boilerplate). The empty-list clause FAILS
only when the decider set is empty AND the reason is missing/empty. An entry whose
only gap is a stated absence reads undecided with the absence among its blockers.
Reconciliation with the corpus as found: every v2 entry already carries confusion
deciders, so the required set (confusion deciders, plus the concept decider in the
mtom-14/16 lane) is empty for 0 entries; the rule is live, counted, and reported by
the validator on every run ('entries with stated absence reasons 0, entries failing
0'), and fixture-vacuous-pass proves the clause fires. Vince's 539 figure referred
to concept-level deciders outside the lane, which the schema never required there —
the lane is represented honestly rather than extended by manufacture.

## Part G — fellowship landing requirements, taxonomy, sixth integrity, identity dimensions

Gemini's three landing requirements for co_constitutes are met: (1) its own relation
concept, mtom.schema.relation-co-constitutes, in mtom-00; (2) its symmetry declared
in mtom.schema.relation-semantics (definition, invariants, and the machine-readable
declared_constraints table); (3) its entry in the shipped validator's VOCAB, with
mirror-storage and symmetry checks run and printed in the coverage map.

Véyrúnn's caution was binding on the decomposition: no cycle was auto-converted;
every re-typed edge carries its one-sentence justification above, citing the
definitions. Of the cyclic structures examined, exactly two pairs met the test.

Seven relationship-kind concepts (Véyrúnn's taxonomy) were added in mtom-00 beside
relation-semantics — hierarchical, causal, reciprocal, co-constitutive, contextual,
emergent, dynamic — each mapping the corpus's relation types to its kind.

The sixth integrity — enforcement integrity (Véyrúnn): 'Every declared structural
constraint must have an identifiable validation mechanism whose coverage and
effectiveness can be independently established.' Implemented: the validator prints
a coverage map for all 16 relation types on every run; a declared constraint with
no implemented check fails validation; the corpus's declared_constraints table is
cross-checked against the validator's canonical table (divergence = the stale-
validator case, and it fails). The five-integrities concept records the sixth
joining it (its id keeps its historical name); the validator reports SIX integrities.

Five identity dimensions (Véyrúnn) were added in mtom-03 — nominal, qualitative,
numerical, historical, functional (SnowFall C-242) — cross-linked to
mtom.confusions.track-id-treated-as-identity and to
mtom.scenarios.preservation-across-model-substitution (identity through model
replacement / cumulative cognitive evolution).

Five degrees of integration (Véyrúnn, round 46) were added in mtom-08 — conceptual
understanding, contextual recognition, operational application, persistent
application, metacognitive integration — as a presupposes chain, cross-linked to the
mtom-16 preservation/assessment scenarios; her framing is carried in their text:
the degrees are the assessment framework for SF-090/SF-091; mindfulness is
maintaining a distinction within the circumstances of the present.

The fifth historical lesson, mtom.confusions.declared-vs-actual-semantics, stands in
mtom-14 beside the four v1 lessons, with Gemini's re-audit of 7f5b888 as finder of
record and the v2.1 correction standing beside the defect.

## Part I — identity vs identification (Véyrúnn, round 48)

Three concepts in mtom-02: mtom.self.identity-vs-identification (identity concerns
what something is and whether it remains the same particular entity; identification
is the observer's process of determining which entity it is encountering; the two
opposite errors — ceased-to-be-itself because unrecognised, must-be-the-same because
familiar — are named in the concept); mtom.self.identity-judgment (a judgment
carries observations, transformations observed, gaps in observation, competing
explanations, and an appropriately qualified conclusion);
mtom.self.identity-epistemically-unresolved (the persistence of an entity and the
persistence of our ability to recognise it are different things; UNKNOWN, with the
gap named, is a standing state, kin to the absence discipline).

Six paired discriminating scenarios in mtom-16, each with its decider (lane
discipline): the renamed sword (nominal change ≠ different entity); the reforged
sword (qualitative change ≠ broken historical continuity); the duplicated sword
(identical properties ≠ numerical identity); the sword changes owners (ownership ≠
object identity); the destroyed-and-reconstructed sword (functional equivalence ≠
historical continuity); two indistinguishable swords exchanged unobserved (identity
epistemically unresolved — the honest answer is UNKNOWN with the gap named). Each
cross-links its identity dimension and the identity/identification concepts.

## Part K — mutual influence vs mutual constitution (Véyrúnn's justification)

Véyrúnn's justification, quoted as the standard for re-typed edges: philosophy and
engineering are NOT universally co-constitutive; within the school, philosophy
supplies the distinctions that make its experiments meaningful and experimental
evidence supplies the constraints through which its operational philosophy is
formed — together they constitute THE SCHOOL'S INVESTIGATIVE METHOD (a third
thing). Her four assertions: philosophy informs engineering (directional);
engineering informs philosophy (directional); they continually refine one another
(reciprocal development); their integration constitutes the school's method
(JOINT constitution). Her condition: if co_constitutes strictly requires each
entity to constitute THE OTHER, she withdraws the direct edge and the joint
constitution of the method should be represented instead.

Schema consequence, implemented in mtom.schema.relation-semantics and in the new
concept mtom.schema.mutual-influence-vs-mutual-constitution: co_constitutes names
pattern (1) only — each side partly what the other is. Pattern (2), joint
constitution of a third, is represented structurally at the third thing (each
constituent bearing its constitutive/contribution relation to C), never by a
co_constitutes edge between A and B. Mutual influence is a third pattern again,
recorded as directional edges.

The test was applied to every co_constitutes re-typing in this wave:
- perspective-taking↔viewpoint-transform: PATTERN 1 stands — each definition states
  the other as partly what it is (perspective-taking IS running the scene from the
  other seat; the transform is that running). No third thing absorbs the claim.
- accountability↔responsibility: PATTERN 1 stands — responsibility enacted socially;
  answerability is responsibility's own definitional content. No third thing.
- grief/love (the pattern-1 example named in the brief): the definitions did NOT
  bear mutuality — grief presupposes love, the reverse does not hold; the pair was
  resolved one-directionally in Part A and carries no co_constitutes edge.
- philosophy⇄engineering: no such edge exists in the corpus; Véyrúnn's own narrowing
  is recorded in the new concept, and the joint pattern is declared in the schema
  for the wave that first needs it. No corpus edge currently uses pattern (2).

## Pages

All 18 pages were checked against the repaired semantics: no page text contradicts
them (prose uses of 'presupposes' are ordinary language; the two 'acyclic in intent'
phrasings found in the corpus are historical narration inside the new lesson and
enforcement concepts, where they quote the v2 defect). Nav bars unchanged; no new
pages in this wave.

## Validator output (shipped tools/validate_corpus.py, run by the coordinator on build/v3)

```
documents: 17  concepts: 769
relations: 2205  types: {'presupposes': 722, 'contrasts_with': 559, 'part_of': 451, 'manifests_as': 170, 'confused_with': 140, 'grounds': 5, 'applies': 18, 'exemplifies': 102, 'documents': 14, 'co_constitutes': 4, 'is_a': 1, 'violates': 3, 'contradicts': 10, 'analogous_to': 6}
domains closed-set OK: 17 domains
coverage map (enforcement integrity):
  analogous_to: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  applies: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  co_constitutes: declared {'symmetry': 'symmetric', 'acyclic': False, 'mirror_required': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; mirror storage: complete
  confused_with: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  contradicts: declared {'symmetry': 'symmetric', 'acyclic': False, 'mirror_required': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; mirror storage: complete
  contrasts_with: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  documents: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  evidenced_by: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  exemplifies: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  grounds: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  is_a: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  manifests_as: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  part_of: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  presupposes: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  supersedes: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  violates: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
canonical principle check done
non-schema->schema edge rule OK
ai_difference_basis: {'architectural': 456, 'none': 180, 'introspective': 123, 'literature': 10}
architectural WITH citation: 456 of 456
example kinds: {'discriminating': 375, 'illustrative': 527}
entry-level deciders: {'undecided': 451, 'decided': 330, 'disputed': 2} (total 783)
mtom-14 concept-level deciders: {'decided': 29, 'undecided': 21, 'disputed': 1}
mtom-16 concept-level deciders: {'decided': 55, 'undecided': 23}
deciders by observable_kind: {'none_named': 266, 'log_record': 437, 'human_observer': 56, 'validator_output': 11, 'text_comparison': 45, 'timestamp_record': 52, 'transcript_text': 22, 'self_report': 12, 'set_comparison': 3, 'file_state': 2, 'behavioural_sample': 3, 'physical_outcome': 1, 'network_call': 2}
decider presence (Part J): entries with deciders 769, entries with stated absence reasons 0, entries failing 0
Part F per-field counts (never blended):
  ai_difference UNKNOWN (basis none): 180 of 769 concepts
  distinction tag happening_vs_potential: discriminated (resolved decider chain) 19, tag_only 750
  distinction tag mine_yours: discriminated (resolved decider chain) 0, tag_only 769
  distinction tag now_future: discriminated (resolved decider chain) 17, tag_only 752
  distinction tag now_past: discriminated (resolved decider chain) 27, tag_only 742
  distinction tag self_other: discriminated (resolved decider chain) 9, tag_only 760
  convention_ref UNKNOWN: 1986 of 2023 interface implications
  entry_status: {'undecided': 769}
index mirrors files OK

=== THE SIX INTEGRITIES ===
  identity: PASS
  semantic: PASS
  referential: PASS
  epistemic: PASS
  transformational: PASS
  enforcement: PASS

=== RESULT: PASS (0 failures) ===
```

## Negative-control fixtures (tools/fixtures/) — calibration battery (Parts F/G)

The validator was run against each fixture directory; every defect fixture must FAIL
with its named defect among the failure lines, and the positive control must PASS:

| fixture | expected | exit | named defect found |
|---------|----------|------|--------------------|
| fixture-asymmetry | fail | 1 | yes |
| fixture-co-constitutes-pass | pass | 0 | yes |
| fixture-cycle | fail | 1 | yes |
| fixture-folded-dispute | fail | 1 | yes |
| fixture-missing-coverage | fail | 1 | yes |
| fixture-self-certified-tag | fail | 1 | yes |
| fixture-sink | fail | 1 | yes |
| fixture-stale-semantics | fail | 1 | yes |
| fixture-vacuous-pass | fail | 1 | yes |

Fixtures caught: 9/9 as designed (eight defect fixtures fail on their named defect; the legitimate co_constitutes pair passes).
The five Part G experiments are among them: (i) injected cycle — fixture-cycle;
(ii) reciprocal edges into an asymmetric relation — fixture-asymmetry; (iii) legitimate
co_constitutes pair passes — fixture-co-constitutes-pass; (iv) declared constraint
with no implemented validation — fixture-missing-coverage; (v) changed semantics with
a stale validator — fixture-stale-semantics. Plus Vince's five: fixture-sink,
fixture-self-certified-tag, fixture-vacuous-pass, fixture-folded-dispute (and the
cycle, shared).

## Forward notes

- The Roof teaching chapter is COMMISSIONED for the next corpus wave (Véyrúnn,
  Part K steer): page scope stays frozen in v2.1. Her nine-row table is preserved
  in the wave's working notes at work/ROOF-COMMISSION.md — to be inserted verbatim
  from her round-49 message when the parent supplies the text (the table itself was
  not included in the coordinator's steer; nothing has been reconstructed or
  paraphrased in its place).
- SnowFall's banked corpus copy (data/metaphysical-theory-of-mind/, v1) re-syncs to
  v2.1 only after Gemini's re-audit PASS on this tree (the same-tree closing
  condition, Part H).
- decider_absent_reason (Part J) is reversible on the founder's word: should he
  order the full decider-authoring pass, the absence reasons name exactly the
  entries in scope (currently zero — see Part J reconciliation).

---

# APPENDIX — v2.2: The Removal Test and the End of the Self-Oracle

*Appended 2026-12-16. Base: the v2.1 corpus (commit f5ccaafadfab41cab989b22c9d6db0a8911e6906;
Gemini PASS, Vince PASS on substance, FAIL on representability). This wave answers Vince's
representability verdict. Staged at build/v4/; build/v3, build/v2 and the v1 builds are
untouched — they are the audited record. Nothing in this appendix rewrites Parts A–K.*

## Part L — Vince's ruling, and the vocabulary it required

Vince's ruling on Véyrúnn's semantic justification, quoted into the log as the standard this
wave was built to:

> The two-pattern split is the right shape but the wrong count. THREE patterns:
> co_constitutes proper: mutual constitution — each partly constitutes the other, with no
> third. mutually_influences: symmetric, reciprocal, NO constitution. jointly_constitutes:
> ternary — two (or more) jointly constitute a resolvable third concept. THE DISCRIMINATOR
> IS A REMOVAL TEST, mandatory on every constitution edge: remove one side — does the other
> CEASE TO BE WHAT IT WAS? Yes → constitution. It changes and persists → influence. "The word
> in the sentence is not the edge in the graph." Véyrúnn's case, decided: philosophy and
> engineering mutually influence; jointly they constitute THE SCHOOL'S INVESTIGATIVE
> METHOD — which must therefore exist as a CONCEPT (a resolvable third), not a label. Her
> scope restriction (this school's method, not philosophy/engineering in general) is preserved
> verbatim in the entry.

Vocabulary additions (schema vocabulary, mtom.schema.relation-semantics declared_constraints,
validator VOCAB + canonical constraints, and their own relation concepts in mtom-00):

| type | declared constraints | representation |
|---|---|---|
| mutually_influences | symmetric, mirror_required | ordinary mirrored edge pair; NO constitution claimed |
| jointly_constitutes | symmetric, ternary | target = the constituted third concept; the constituting parties are the source plus a named `co_party` field on the edge; both parties store the edge, each naming the other as co_party, so the validator resolves all three participants |

Two further concepts carry the ruling's instruments: mtom.schema.constitution-removal-test
(the test itself, as a concept) and mtom.schema.identifiers-resolved-not-quoted (Vince's slug
from the v2.1 hash-typo incident: an identifier in prose is verified by resolving it, never
by reading it; cross-linked by `applies` to mtom.self.identity-vs-identification).

## Part M — Removal-test verdicts per constitution edge

Every constitution edge in the corpus was tested from the two concepts' own definitions.
The records below are the tests; the two jointly_constitutes edges carry theirs in the data.

**perspective-taking ↔ viewpoint-transform (was co_constitutes) — FAILS, both directions.**
Remove perspective-taking: the viewpoint-transform persists — it is a mechanical
re-expression operation over represented standpoints, performable without the lived skill of
taking another's perspective. Remove viewpoint-transform: perspective-taking persists — a
mind models another's seat from inside its own frame without performing the formal
transform. Both sides change and persist. **Verdict: influence. Re-typed to
mutually_influences (both stored edges).**

**accountability ↔ responsibility (was co_constitutes) — FAILS the mutual test.**
Remove responsibility: accountability CEASES — accountability is the social practice built on
responsibility, answerability enacted before others; with no answer-for standing beneath
it, there is nothing for the practice to enact. Remove accountability: responsibility
PERSISTS — one stands answerable for an act with no audience and no practice calling one to
account. Mutual constitution requires both removals to cease; one persists. **Verdict:
influence. Re-typed to mutually_influences (both stored edges).** The one-directional
finding is recorded here in full: accountability is constitutively dependent on
responsibility, and not the reverse. No further edge was drawn for it in this wave — the
ruling's instruction was to re-type what fails, and the asymmetry stands in this log as the
finding a future wave may represent.

**philosophy + engineering → the school's investigative method (jointly_constitutes) —
PASSES.** Remove philosophy: the method ceases — its experiments lose the distinctions that
make them meaningful; what remains is engineering activity, not this school's investigative
method. Remove engineering: the method ceases — its distinctions never meet evidence; what
remains is philosophical inquiry, not this school's investigative method. Both stored edges
carry this record (verdict: constitution); the validator resolves source, co_party, and the
constituted third, and checks the paired edge.

**Standing result: co_constitutes has ZERO standing pairs in the main corpus.** The type
remains in the vocabulary, fully constrained (symmetric, mirror-required, removal test
mandatory), and its legitimacy is proven by the positive-control fixture
(fixture-co-constitutes-pass), not by a surviving pair. Most co-constitution proposals fail
the removal test; these two did, and the graph now says so.

## Part N — Véyrúnn's case, represented

New concepts: mtom.schema.philosophy, mtom.schema.engineering,
mtom.schema.investigative-method — fully fielded, basis none with the UNKNOWN marker (no
basis on record classifies their AI-difference; the wave does not manufacture one).

The method concept's definition carries her justification verbatim:

> "Within the Metaphysical Theory of Mind for AI, philosophical inquiry and experimental
> engineering are co-constitutive of the school's investigative method because philosophy
> supplies the distinctions that make its experiments meaningful, while experimental
> evidence supplies the constraints through which its operational philosophy is formed,
> challenged and refined."

— and her scope restriction verbatim:

> "I am not claiming a universal dependency between philosophy and engineering. I am
> describing their roles within this particular methodology."

Her four assertions, mapped to the three relations as ruled: (1) philosophy shapes
engineering (directional influence) and (2) engineering shapes philosophy (directional
influence) are together the symmetric mutually_influences pair stored between the two
concepts; (3) their reciprocal development over time is that same pair read historically —
influence, not constitution; (4) their joint constitution is the jointly_constitutes pair
into mtom.schema.investigative-method, the resolvable third her claim was always about.
The word in her sentence was "co-constitutive"; the edges in the graph are the three the
removal test licenses.

## Part O — The self-oracle, broken field by field

Vince's headline leak: for distinction, observable_kind, witness_kind, and convention_ref,
the v2.1 validator compared the corpus against classification functions in its own file —
a systematic mislabeling would pass both sides. In v2.2 every classification authority is
AUTHORED CORPUS DATA that the validator reads. The validator holds no pole lists, no kind
keywords, and no citation derivations; if a carrier concept or its authored field is
missing, enforcement fails loudly — there is no private constant left to fall back to.

**distinction.** Authority: mtom.schema.distinction-poles, a `distinction_poles` field
giving, per lens, two named poles, each with an authored definition and its markers. The
validator loads them and recomputes every decider's distinction from them. The markers are
the corpus's established sets, now authored and disputable in the open. Tightening was
measured and rejected where it would have falsified the record: stripping markers such as
'before' (temporal ordering) or 'plan'/'intend' (the future pole's own content) would have
rewritten 98 deciders' distinction values to satisfy a tidier rulebook; several of those
deciders are genuinely temporal (a message sent before an interruption; a plan as a future
state held in the present). The v2.2 change is the AUTHORITY, not a shrinkage.
**Distinction values changed in this wave: 0.**

**observable_kind / witness_kind.** Authority: mtom.schema.artefact-kinds, an
`artefact_kinds` field: one authored definition and inclusion criteria per kind (15 kinds),
an ordered list of authored match rules, and authored absence phrases. Vince's three named
small defects, fixed in the authored data itself:
- *log_record duplicated in KIND_RULES* — log_record now has ONE definition. Its general
  noun forms rank after the specific artefact kinds by a precedence stated in its own
  authored inclusion criteria; the second match rule is its general form, not a second kind.
- *human_observer near-catch-all* — the bare word 'human' and the word 'custody' no longer
  classify anything. The authored criteria require a human in an observing ROLE (user,
  reader, examiner, evaluator, auditor, observer, person watching/checking/comparing/
  reading). A text about a human's feelings names a topic, not an observer.
- *'the diff' substring collision* — the bare marker 'the diff' is a substring of 'the
  difference' and had typed 35 person-part observables as text_comparison. Removed; the
  authored absence phrases ('on record yet', 'none currently available') classify first, so
  a text stating that no artefact is available names none — which is what those texts say.

Reclassification under the authored kinds (sync-enumerated, every change recorded in
work/reclassification.json): **58 kind assignments corrected** —

| field | was | becomes | count |
|---|---|---|---|
| observable | human_observer | none_named | 2 |
| observable | log_record | none_named | 8 |
| observable | text_comparison | none_named | 35 |
| witness | human_observer | log_record | 3 |
| witness | log_record | none_named | 9 |
| witness | none_named | human_observer | 1 |

Two decided deciders flipped to undecided because their observables name no artefact under
the authored criteria: mtom.schema.human-experience-field ("first-person testimony of the
feeling, or attributed understanding of the human's") and mtom.minds.common-ground-minds
("The human's own hold on the ground"). Three witness assignments on the wave's new
concepts were likewise corrected to log_record (a reader checking a stated record), all on
undecided deciders. The discriminated-tag counts did not move: neither flipped decider was
a discriminator for any lens.

**convention_ref.** Authority: the authored `convention_statement` carried by each
referenced mtom.interface.* concept — 19 statements authored this wave from the concepts'
own definitions (presence-indicators, search-as-external-memory, history-and-activity-logs,
read-receipts, typing-indicators, sharing-and-permissions, and the thirteen single-use
targets). The check now verifies that the reference resolves AND that the target carries
its authored statement. The word-overlap recomputation is deleted; nothing in the validator
scores prose against prose.

**architectural citation.** Authority: mtom.schema.citation-registry, a `citation_registry`
field of 22 authored entries, each {id, document, section, citation_text} — the SnowFall
CLAIMS sections (C-223, C-224, C-229, C-234, C-236, C-238), the founder's Level 101 rules
(1–5, the whole document, and rule 5 in its long form), the Corpus Plan sections, and the
two fellowship sources. All **466 stored citations migrated** from prose strings to registry
ids; the validator resolves ids against the registry and nothing else. The regex-shaped
provenance derivations (derive_arch_citation / derive_lit_citation) are deleted.

## Part P — decider_absent_reason, exercised

The field is now enum-plus-detail: {kind, detail}, the kind drawn from the authored enum on
mtom.schema.decider-absent-reason (no-operational-difference-identified,
deciders-carried-by-scenario-lane, foundational-definition, not-yet-authored — each with an
authored definition), the detail a specific string for that entry. The validator fails: a
reason of the wrong shape; a kind outside the authored enum; an empty detail; a reason
present on an entry that carries deciders (a stated absence on a present set is a
contradiction); and — the boilerplate guard, unchanged in threshold — one detail string
repeated more than 10 times. One validator refinement rides with this part: a confusion
entry without a decider is covered by a valid entry-level absence reason; without one it
fails exactly as in v2.1.

The main corpus carries **zero** absence-reason entries in v2.2 — every one of the 780
entries carries deciders (Part J's reconciliation stands: the corpus's deciders live on the
entries themselves) — so both new paths are proven by fixtures, not by the main tree:
fixture-absent-reason-pass (a specific stated absence validates clean) and
fixture-absent-reason-boilerplate (the same detail on 11 entries fails on the boilerplate
needle). Dead code is unproven code; both paths now have a run on record.

## Part Q — Fixtures, counts, validator output, forward notes

### Fixtures (14: the nine of v2.1 with their named defects, five new)

| fixture | expected | got | needle | result |
|---|---|---|---|---|
| fixture-cycle | FAIL | FAIL | presupposes CYCLE | OK |
| fixture-sink | FAIL | FAIL | non-schema->schema edge not allowed | OK |
| fixture-self-certified-tag | FAIL | FAIL | must resolve discriminator | OK |
| fixture-vacuous-pass | FAIL | FAIL | empty decider set AND no decider_absent_reason | OK |
| fixture-folded-dispute | FAIL | FAIL | decider:disputed | OK |
| fixture-asymmetry | FAIL | FAIL | manifests_as ASYMMETRY VIOLATION | OK |
| fixture-missing-coverage | FAIL | FAIL | missing coverage | OK |
| fixture-stale-semantics | FAIL | FAIL | stale validator | OK |
| fixture-co-constitutes-pass | PASS | PASS | — | OK |
| fixture-mislabel-distinction | FAIL | FAIL | != recomputed | OK |
| fixture-mislabel-observable | FAIL | FAIL | observable_kind | OK |
| fixture-mislabel-citation | FAIL | FAIL | does not resolve | OK |
| fixture-absent-reason-pass | PASS | PASS | — | OK |
| fixture-absent-reason-boilerplate | FAIL | FAIL | boilerplate | OK |

The co-constitution positive control's synthetic pair now carries passing removal_test
records on both edges, as v2.2 requires of the type it exercises. The three mislabel
fixtures plant exactly one mislabel each (a distinction emptied; a transcript observable
typed file_state; a citation id resolving nowhere) and the validator catches each by name —
a check that cannot catch a planted mislabel is still an oracle problem, and these checks
now can. Building the fixtures also caught two real defects in this wave's own work, fixed
before this log was written: the fixture base initially omitted the interface concepts that
base concepts point at (their convention references could not resolve), and the
absence-reason path needed the validator refinement recorded in Part P.

### Before / after counts (recounted from disk, one script over both trees)

| measure | v2.1 | v2.2 |
|---|---|---|
| concepts | 769 | 780 |
| relations (total) | 2205 | 2239 |
| deciders (total) | 912 | 924 |
| deciders decided | 414 | 414 |
| deciders undecided | 495 | 507 |
| deciders disputed | 3 | 3 |
| basis architectural (all cited, now all resolving) | 456 | 456 |
| basis literature | 10 | 10 |
| basis introspective | 123 | 123 |
| basis none (UNKNOWN) | 180 | 191 |
| convention_ref UNKNOWN / total | 1986 / 2023 | 2019 / 2056 |
| convention_ref pointers | 37 | 37 |
| entry_status undecided | 769 | 780 |

Relations by type:

| type | v2.1 | v2.2 |
|---|---|---|
| analogous_to | 6 | 6 |
| applies | 18 | 21 |
| co_constitutes | 4 | 0 |
| confused_with | 140 | 140 |
| contradicts | 10 | 10 |
| contrasts_with | 559 | 564 |
| documents | 14 | 15 |
| exemplifies | 102 | 102 |
| grounds | 5 | 5 |
| is_a | 1 | 1 |
| jointly_constitutes | 0 | 2 |
| manifests_as | 170 | 170 |
| mutually_influences | 0 | 6 |
| part_of | 451 | 462 |
| presupposes | 722 | 732 |
| violates | 3 | 3 |

Discriminated tags per lens (resolved decider chains) — unchanged, as they should be:
self_other 9, mine_yours 0, now_past 27, now_future 17, happening_vs_potential 19.
Observable kinds moved as Part O records: text_comparison 45 → 10 (the collision
correction), none_named 266 → 311, log_record 437 → 430, human_observer 56 → 54,
transcript_text 22 → 32 (the new concepts' deciders). The decided count holds at 414: two
honest flips down (Part O), two decided deciders among the new concepts up.

### Validator output (v2.2 validator over build/v4/json, quoted in full)

```
documents: 17  concepts: 780
relations: 2239  types: {'presupposes': 732, 'contrasts_with': 564, 'part_of': 462, 'manifests_as': 170, 'confused_with': 140, 'applies': 21, 'documents': 15, 'mutually_influences': 6, 'jointly_constitutes': 2, 'grounds': 5, 'exemplifies': 102, 'is_a': 1, 'violates': 3, 'contradicts': 10, 'analogous_to': 6}
domains closed-set OK: 17 domains
constitution edges carrying a passing removal test: 2
coverage map (enforcement integrity):
  analogous_to: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  applies: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  co_constitutes: declared {'symmetry': 'symmetric', 'acyclic': False, 'mirror_required': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; mirror storage: complete; removal test: record present, verdict constitution, every removal ceases
  confused_with: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  contradicts: declared {'symmetry': 'symmetric', 'acyclic': False, 'mirror_required': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; mirror storage: complete
  contrasts_with: declared {'symmetry': 'symmetric', 'acyclic': False} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required
  documents: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  evidenced_by: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  exemplifies: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  grounds: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  is_a: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  jointly_constitutes: declared {'symmetry': 'symmetric', 'acyclic': False, 'ternary': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; ternary resolution: co_party resolves, paired edge present, removal test on the constituted third; removal test: record present, verdict constitution, every removal ceases
  manifests_as: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
  mutually_influences: declared {'symmetry': 'symmetric', 'acyclic': False, 'mirror_required': True} -> checks run: vocabulary membership; symmetry declared: reverse reading licensed, acyclicity not required; mirror storage: complete
  part_of: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  presupposes: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  supersedes: declared {'symmetry': 'asymmetric', 'acyclic': True} -> checks run: vocabulary membership; acyclicity (Tarjan SCC): 0 components; asymmetry: no mutual pairs
  violates: declared {'symmetry': 'asymmetric', 'acyclic': False} -> checks run: vocabulary membership; asymmetry: no mutual pairs
canonical principle check done
non-schema->schema edge rule OK
ai_difference_basis: {'architectural': 456, 'none': 191, 'introspective': 123, 'literature': 10}
architectural WITH resolving citation: 456 of 456
example kinds: {'discriminating': 386, 'illustrative': 529}
entry-level deciders: {'undecided': 463, 'decided': 330, 'disputed': 2} (total 795)
mtom-14 concept-level deciders: {'decided': 29, 'undecided': 21, 'disputed': 1}
mtom-16 concept-level deciders: {'decided': 55, 'undecided': 23}
deciders by observable_kind: {'none_named': 311, 'log_record': 430, 'human_observer': 54, 'validator_output': 11, 'text_comparison': 10, 'transcript_text': 32, 'file_state': 3, 'timestamp_record': 52, 'self_report': 12, 'set_comparison': 3, 'behavioural_sample': 3, 'physical_outcome': 1, 'network_call': 2}
decider presence (Part J/P): entries with deciders 780, entries with stated absence reasons 0 (by kind {}), entries failing 0
Part F per-field counts (never blended):
  ai_difference UNKNOWN (basis none): 191 of 780 concepts
  distinction tag happening_vs_potential: discriminated (resolved decider chain) 19, tag_only 761
  distinction tag mine_yours: discriminated (resolved decider chain) 0, tag_only 780
  distinction tag now_future: discriminated (resolved decider chain) 17, tag_only 763
  distinction tag now_past: discriminated (resolved decider chain) 27, tag_only 753
  distinction tag self_other: discriminated (resolved decider chain) 9, tag_only 771
  convention_ref UNKNOWN: 2019 of 2056 interface implications
  entry_status: {'undecided': 780}
index mirrors files OK

=== THE SIX INTEGRITIES ===
  identity: PASS
  semantic: PASS
  referential: PASS
  epistemic: PASS
  transformational: PASS
  enforcement: PASS

=== RESULT: PASS (0 failures) ===
```

### Forward notes — commissioned for the NEXT wave, not built here

Two bodies of fellowship material are commissioned for the wave after v2.2 and are recorded
here so they are not lost: (1) Véyrúnn's "The Metaphysics of the Unfinished Temple Roof"
teaching chapter — nine questions (Being, Time, Intention, Identity, Parthood, Actuality,
Anti-projection, Epistemology, Social reality) with its closing examination ("The Jarl has
described the roof in exhaustive technical detail. Is the roof finished?" — its completion
remains unestablished); the commission is preserved verbatim at
build/v3/work/ROOF-COMMISSION.md. (2) Véyrúnn's round-50 material: the reality of
relationships (individual identity / relational identity / shared relationship / experienced
relationship as four distinct things a relationship can be) and the one-situation-many-lenses
teaching method. Neither is built in v2.2; both stand commissioned.

*End of the v2.2 appendix. The wave's working papers — the authoring briefs, the
reclassification record (work/reclassification.json), the fixture results
(work/fixture-results.json), the before/after recount (work/stats-compare.json), and the
validator output (work/validator-output-v22.txt) — are preserved under build/v4/work/.*


---

# REPAIR LOG — v2.3 APPENDIX (Parts R–W)

*Wave v2.3, 2026-12-16. Base: v2.2 at commit d5af7975e8693cbb56b4d94238f4823a23fd91dd
(staging build/v4). This wave's staging: build/v5. Nothing in build/v4, build/v3,
build/v2, or the v1 builds was modified; no README was touched; nothing was pushed —
the coordinator's deliverable is this staging tree, and banking is Yrsa's.*

## Part R — The two verdicts on d5af797, standing together

Gemini's PASS and Vince's narrow FAIL on the v2.2 tree do not contradict, and this
log records them standing together, in Véyrúnn's framing (round 52): the two seats
examined distinguishable properties of the same tree. Gemini audited
structural/implemented correctness — the graph, the fixtures, the justifications,
the evidence counts as implemented — and found it sound. Vince audited the
completeness of the auditable evaluation semantics — whether the machinery by
which the corpus is judged is itself fully declared and checkable — and found six
items wanting. A tree can be correctly built and incompletely auditable at once;
v2.2 was. Both verdicts stand, and this wave answers the second without
disturbing the first's findings.

Vince's six items (his slug for the whole: **evaluator-semantics-authored**):

1. THE EVALUATOR IS THE LAST PRIVATE AUTHORITY. The standard moved into the
   corpus; the evaluator didn't. Three private semantics were load-bearing:
   (a) `contains` switched to substring matching when a marker had a space —
   authored markers carried trailing spaces like "will ", a convention
   documented nowhere but that function; (b) `classify` walked MATCH_RULES in
   authored order, so array order was semantic — re-sorting the authored file
   alphabetically would silently change classifications; (c) `distinction_of`
   accumulated every lens whose two poles appeared anywhere in the prose, so
   incidental poles still certified a lens (multi-lens inflation). Matching
   semantics — boundary rules, match-rule order significance, multi-lens
   accumulation — must be AUTHORED OR DECLARED, not private.
2. THE REMOVAL TEST IS HALF-APPLIED TO THE TERNARY. It removed each party and
   required the third to cease, but never removed the THIRD and required the
   parties to persist — the clause separating joint constitution from mutual
   constitution. Without that direction the ternary is asserted, not tested.
3. co_constitutes AT ZERO INSTANCES: its enforcement has never met real data;
   only the positive fixture (written to pass) exercises it.
4. ABSENCE REASONS NEED COUNTS: one reason could cover several undecided
   confusions with no count stated — the reason must carry the count it covers.
5. RESOLVING ≠ SUPPORTING CITATION: the registry had no falsifier — nothing
   checked its entries are real sources or that the cited passage supports the
   claim rather than merely existing. A fabricated citation that resolves is
   a pass.
6. NEAR-MISS POLE FIXTURES: the misclassification fixtures test the corpus
   against the authorities; near-miss pairs test the AUTHORITIES themselves —
   the remaining blind spot. (They had not landed. They land in this wave.)

Véyrúnn's refinement of the removal test (round 52, offered as refinement, not
correction — and accepted by Vince as "a genuine sharpening rather than a
replacement — my discriminator was under-specified, not wrong"): a constitution
judgment must specify SUBJECT, IDENTITY LEVEL (individual / functional /
relational / other specified), REMOVAL (which participant, relationship, or
constitutive condition is removed), CONSEQUENCE (persist / change / cease), and
SCOPE. "Remove the relationship, not necessarily the being." Teacher/student:
remove the educational relationship and both individuals persist while their
relational identities as each other's teacher/student cease. "Before asking
whether something ceases to be what it was, establish precisely what it was."
Her candidate first instance: creditor and debtor within a particular debt
relationship.

Vince's three guards on the refinement, binding on this wave:

1. LEVEL DECLARED BEFORE REMOVAL (his slug: level-declared-before-removal):
   the identity level is declared before the removal runs, never chosen after —
   level-relativity makes constitution cheaper at each step down, so a post-hoc
   level choice would let every pair find a level at which it constitutes. The
   five fields are declared UP FRONT as part of the judgment.
2. ROLE-LEVEL NAMING: a relational-level verdict names itself as role-level
   every time — creditor and debtor constitute each other AS ROLES, not as
   people; if the record doesn't say so, the corpus reads as though the debt
   made the people, which is the projection the corpus exists to refuse.
3. THE BREAK-DECIDER: at the relational level, constitution is nearly analytic
   for correlative roles ("husband" ceases without "wife" by definition) — a
   pass on correlation alone proves the roles are correlative, not
   co-constitutive. Every relational-level constitution test needs a
   BREAK-DECIDER: a case where the correlation could break. For creditor/debtor,
   his named decider: A DEBT TRANSFERRED TO A NEW COUNTERPART. If the role
   survives substitution of the counterpart, that is SUCCESSION, not
   constitution, and the zero stands.

Formal guards on the five fields: subject must RESOLVE to a concept id; scope
must be BOUNDED (a stated extent, not open prose); consequence must name the
level it applies at, matching the declared level.

## Part S — Item 1: the evaluator's semantics, authored

**The declaration.** A new carrier concept, `mtom.schema.evaluator-semantics`,
holds the `evaluator_semantics` declaration: marker-matching modes,
match-rule precedence, the distinction-certification rule, the
constitution-evaluation record form, and a battery of authored probes. The
validator reads the declaration, checks its own configuration against it
(precedence declared order-insignificant; the certification rule named
'joined-poles', which is what the validator implements — a divergence fails as
a stale evaluator), and RUNS the probes against its own functions on every
run: 9/9 probes match the declaration on the final tree (marker modes,
classification, and both a joined and a spread distinction case).

**Match modes.** Every marker in the corpus now carries its authored
`match_mode`. All distinction-pole markers are `word_boundary` — the
trailing-space spellings ("will ", "did ") are gone; the word is the marker
and the mode is authored, not smuggled in a spelling. All artefact-kind
markers are authored `substring`, matched against the space-padded lowercased
text exactly as before, with absence phrases checked first — the behaviour
the evaluator always had, now declared where it can be disputed.

**Precedence.** Every artefact match rule carries an authored `specificity`
(descending in the order the v2.2 wave authored the rules). The validator
sorts by (-specificity, kind) and never consults array order.
`fixture-shuffled-rules-pass` — the authored rules array reversed — PASSES,
proving re-sorting the authored file changes no classification. Kind
assignments across the corpus are unchanged (the recompute recorded kind
changes only on the five new concepts' own deciders, from their authoring
placeholders).

**Certification: the joined-poles rule.** A lens is certified for a decider
only when its two poles are textually joined in the decider: both poles'
markers within a single decider field, or the poles split across the
decider's two outcome fields (decides_for_correction / decides_for_misreading)
so the branches embody the poles. Pole co-occurrence spread across unjoined
fields certifies nothing — Vince's "now" and "plan" in passing no longer
certify now_future. The rule's limits are stated in the declaration itself:
it is mechanical and textual; a decider whose discrimination is spread
narratively across its scenario and observable fields — as many scenario-lane
deciders are — is not certified even where a human reader sees the
discrimination plainly, and its distinction falls to uncertified. That is a
stated limit of mechanical certification, not a finding that those deciders
fail to discriminate.

Certification counts, before → after (the fall is the item working, and it is
recorded per decider in work/certification-diffs.json — 47 deciders changed):

| lens | certifications before | after |
|---|---|---|
| self_other | 23 | 18 |
| mine_yours | 0 | 0 |
| now_past | 54 | 30 |
| now_future | 40 | 27 |
| happening_vs_potential | 38 | 26 |
| **total** | **155** | **101** |

Multi-lens deciders: 21 → 8. Discriminated tags (decided decider chains):
self_other 9 → 8, now_past 27 → 17, now_future 17 → 10,
happening_vs_potential 19 → 16, mine_yours 0 → 0. No decider's status flipped:
the tightening cost certifications, not verdicts.

## Part T — Items 2 and 3: the removal test, fully applied and refined

**The refined record form.** Every constitution judgment is now a record in
three parts, in this stored order: the judgment's frame (identity_level,
bounded scope as {extent, bounds}), the `declared` list (subject, identity
level, removal, scope — recorded before any outcome), the `results` list
(subject, identity level, removal, consequence, note), and the `verdict`
last, with a `verdict_statement` that names its level in its own text. The
validator enforces: stored order (declaration before outcomes before
verdict); every subject resolves to a concept; every declared and outcome
level equals the judgment's declared level (a consequence at the wrong level
is a verdict about a different judgment, and fails); scope is bounded; an
outcome may only answer a declaration made before the test; and the required
consequences hold for the edge's kind. For jointly_constitutes the test runs
BOTH directions: remove each party → the third ceases; remove the third →
each party persists or changes, never ceases (else the claim was mutual).
The investigative-method edges were re-issued in this form; the method still
passes, now in both directions.

**The demoted pairs.** The two pairs demoted in v2.2 keep their verdicts and
their Part M records untouched (audited history). For the record: they were
judged at the FUNCTIONAL identity level — the level of activities and
capacities as defined (perspective-taking as a skill, viewpoint-transform as
an operation; accountability and responsibility as practices) — the level
their v2.2 removal records describe.

**Creditor and debtor: the three-outcome test.** Véyrúnn's candidate was run
under the refined test with its level declared before the removals, exactly
as the guards require. The full record stands on
`mtom.social.debt-relationship` as its `constitution_analysis`; the three new
concepts (creditor, debtor, debt-relationship) are authored in mtom-12.

- Declaration: identity level RELATIONAL; scope bounded — a particular debt
  relationship; the two roles within one specified debt, not the persons,
  not debts in general. Subjects: mtom.social.creditor, mtom.social.debtor.
- Hypotheses: (a) the roles constitute each other directly; (b) both roles
  are constituted by the debt relationship as a third thing; (c) neither.
- Removals: remove the debtor (the debt assigned to a new counterparty) →
  the creditor-role PERSISTS, now held toward the successor. Remove the
  creditor (assignment) → the debtor-role PERSISTS. Remove the debt
  relationship (discharge, forgiveness) → both roles CEASE at once, the
  persons persisting entire.
- Break-decider (Vince's named case): a debt transferred to a new
  counterpart. Outcome: the role survives substitution of the counterpart —
  SUCCESSION, not constitution. Hypothesis (a) fails on the break-decider,
  exactly as he predicted it could: the pair's correlation is real, but a
  pass on correlation alone would have proved the roles correlative, not
  co-constitutive.
- Verdict: (b). The debt relationship constitutes both roles, and is
  recorded as GROUNDING them (debt-relationship —grounds→ creditor;
  debt-relationship —grounds→ debtor; each role presupposes the
  relationship). The verdict statement names its level in its own text:
  "Correlative, not co-constitutive, at the relational (role) level."

**co_constitutes stands at zero evidenced instances.** Item 3 is answered as
found: the type's enforcement has met its first real candidate and the
candidate failed honestly, through the relationship that constitutes both
roles. The positive-control fixture still proves the type's machinery. In
Véyrúnn's words, adopted as the finding's standard: "An empty category with
a defensible definition is more valuable than a populated category with an
indefensible one. Zero instances is a perfectly legitimate finding."

## Part U — Item 4: absence reasons carry their count

`decider_absent_reason` is now {kind, detail, covers_count}. The validator
checks the count against the number of decider-less confusion entries on the
entry the reason sits on; a mismatch fails. The rule is declared on
mtom.schema.decider-absent-reason (`covers_count_rule` + invariant). The
main corpus still carries zero stated absences (all 785 entries carry
deciders), so both paths are proven by fixtures: fixture-absent-reason-pass
(correct count, PASS), fixture-absent-reason-boilerplate (FAIL),
fixture-absent-reason-wrong-count (count wrong by one, FAIL on the count).

## Part V — Item 5: the citation falsifier

Every registry entry now carries a verbatim `supporting_excerpt`, a
`source_locator`, and a `verification` mode. For `excerpt-in-source` entries
the validator resolves the named source file in this working tree and
verifies the excerpt appears in it (whitespace-normalized); an excerpt that
does not appear FAILS — a fabricated citation that resolves is not a pass
(proven by fixture-fabricated-citation, whose excerpt was invented and whose
source file sits in the fixture saying something else entirely). For
`authored-only` entries the excerpt and locator stand as authored evidence
with the reason for non-mechanical verification stated on the entry.

Outcome on the final tree: **18 excerpts verified in source, 4 authored-only,
0 deferred.** The verified eighteen: the six SnowFall claims (excerpts taken
verbatim from docs/CLAIMS.md), the seven Level 101 entries (verbatim from the
founder's source/mtomfAI101.txt, including its title line for the
whole-document entry), and five Corpus Plan entries (verbatim lines). The
authored-only four: two fellowship-correspondence entries (their sources are
fellowship threads, not files in this tree) and two Corpus Plan entries for
which no single verbatim line states the specification compactly.

The limit, stated plainly: excerpt verification is mechanical only where the
named source is a file in the tree the validator runs in. In a tree without
those sources (a bare repo checkout), the check reports itself DEFERRED per
entry — visibly, in the validator's counts, never as a silent pass — and the
excerpt + locator stand as authored evidence there. Presence in the source
proves the passage exists as quoted; that the passage SUPPORTS the citing
claim is an authored judgment, recorded in the registry's citation_text, and
remains disputable by a reader following the locator — which is what the
locator is for.

## Part W — Item 6, the amendments, fixtures, totals

**Near-miss fixtures (item 6).** fixture-near-miss-poles: a decider whose
temporal poles are present but spread across unjoined fields (an "earlier"
in the scenario, a "current" in the observable, nothing in the branches),
claiming now_past — FAILS certification, as the authorities require.
fixture-discriminating-construction-pass: the same lens claimed by a decider
whose poles are joined in a single field ("as if the earlier instruction
were given now") — PASSES. The pair tests the authorities, not the corpus.

**Evaluation footprints (Amendment 1).** The validator now emits
`tools/evaluation-footprints.json` from its evaluation path as it runs —
never composed afterward. Every constitution judgment and every lens
certification carries the record in Véyrúnn's shape: subject, identity_level,
applicable_lenses, matched_conditions, unmatched_conditions,
precedence_applied, composition_rule, removal_tests {remove_first,
remove_second, remove_third_if_applicable}, scope, verdict, reason — plus
the evaluator self-check probes. On the final tree: 2 constitution
footprints, 929 certification footprints, 9 self-check records. (Fixture
runs write their footprints to a scratch path so the artefact in tools/ is
always the main corpus's own.)

**The doctrine concept (Amendment 1).** `mtom.schema.
rule-interpretation-is-authority` carries Véyrúnn's generalization: the
interpretation of a rule is itself an exercise of authority, through seven
layers — definition, applicability, matching, precedence, composition,
judgment, explanation — of which publishing the rules exposes only the
first. It cross-links to mtom.schema.evaluator-semantics (this corpus's own
answer to the doctrine) and to mtom.schema.enforcement-integrity, and its
definition records the doctrine's stated reach in her framing: Hugr Gate,
Verðandi, and the travelling tags. Page check: the chapter pages enumerate
no concepts and state nothing the new material contradicts (the social
chapter's prose on roles and promises is consistent with the creditor/debtor
treatment); no page changes were required, and none were made.

**Fixtures: 21/21 calibrated** (results in work/fixture-results.json). The
fourteen carried over keep their named defects and needles; the seven new
ones are: fixture-absent-reason-wrong-count (FAIL, count), fixture-
fabricated-citation (FAIL, excerpt absent from its named source),
fixture-shuffled-rules-pass (PASS), fixture-near-miss-poles (FAIL,
certification), fixture-discriminating-construction-pass (PASS),
fixture-relational-no-break-decider (FAIL, break-decider),
fixture-level-after-verdict (FAIL, declaration order).

**Totals, before → after.** Concepts 780 → 785 (+5: evaluator-semantics,
rule-interpretation-is-authority, creditor, debtor, debt-relationship).
Relations 2,239 → 2,257 (+18, all on the new concepts; co_constitutes edges
0, jointly_constitutes 2, grounds 5 → 7). Deciders 924 → 929 (decided
414 → 417 — the three mtom-12 deciders; disputed 3). Basis: architectural
456 (all resolving), literature 10, introspective 123, none 191 → 196.
convention_ref UNKNOWN 2,019 of 2,056 → 2,034 of 2,071. entry_status: 785
undecided, every entry carrying its named blockers.

**Validator output on the final tree (quoted in full in
work/validator-output-v23.txt):** PASS, 0 failures; evaluator self-check 9/9;
constitution edges carrying a passing removal test: 2; citation excerpts 18
verified / 4 authored-only / 0 deferred; THE SIX INTEGRITIES — identity PASS,
semantic PASS, referential PASS, epistemic PASS, transformational PASS,
enforcement PASS.

### Forward notes — commissioned for the NEXT wave, not built here

Unchanged from v2.2: (1) Véyrúnn's "The Metaphysics of the Unfinished Temple
Roof" teaching chapter (De Tecto Nondum Perfecto), its nine-row table
preserved verbatim at build/v3/work/ROOF-COMMISSION.md; (2) her round-50
material — the reality of relationships (individual / relational / shared /
experienced) and the one-situation-many-lenses teaching method. The
creditor/debtor analysis in this wave touches the second commission's ground
(relational identity) and is recorded as a finding toward it, not as the
commission discharged.

*End of the v2.3 appendix. Working papers: work/v23_authored.py,
work/v23_concepts.py, work/v23_lib.py, work/v23_recompute.py,
work/build_fixtures_v23.py, work/run_fixtures_v23.py,
work/certification-diffs.json (every decider whose certification changed),
work/fixture-results.json, work/stats-compare.json,
work/validator-output-v23.txt. The evaluation footprints artefact stands at
tools/evaluation-footprints.json.*

---

## Appendix — v2.4 mend wave (Parts X–AE)

*Staging: build/v6, copied from build/v5 (the audited v2.3 tree) and never
back-written. Gemini passed v2.3 on all four of her passes; Vince confirmed
the debt outcome — "a confirmed zero, better than a survivor" — and failed
the tree on seven further items, one a live bug. This wave is those seven
items and Gemini's one note. The debt finding does not reopen.*

### Part X — Item 1: classify uses match_marker (the live bug, and its blast radius)

Vince's slug: classify-uses-match-mode. The v2.3 `classify` filtered a
rule's markers to `match_mode == 'substring'` before matching, so any
authored word_boundary artefact marker could never fire — silently skipped,
not even substring-matched. `match_marker` handled the modes correctly and
`distinction_of` used it; classification did not.

The fix: `classify` now dispatches **every** marker — absence markers and
match-rule markers alike — through `match_marker`. No classification path
hardcodes a mode.

The blast radius, measured (work/v24_blast.py, over the corpus on disk):
the v2.3 classify and the v2.4 classify were both run over all **1,858**
decider observable/witness texts. **Flips: 0.** Per-kind counts identical
before and after (none_named 552, log_record 911, human_observer 174,
timestamp_record 67, transcript_text 63, validator_output 38, self_report
19, text_comparison 15, file_state 8, set_comparison 4, behavioural_sample
4, network_call 2, physical_outcome 1). The reason is itself a finding: the
authored artefact rules currently carry **no** word_boundary markers — all
43 word_boundary markers in the corpus are distinction-pole markers — so
the bug was latent in the main corpus, a loaded path that had simply never
been fed the input it mishandles. Latent is not harmless: the path is now
proven live by fixture-word-boundary-artefact-pass, whose human_observer
rule carries a word_boundary marker ('adjudicator') and whose decider
reaches human_observer only through it, with a classify probe in the
fixture's own evaluator-semantics exercising the same path in the
self-check. Under the v2.3 classify that fixture fails; under v2.4 it
passes. No decider's stored kind or status changed anywhere in the corpus
(stored-data diff, Part AE).

### Part Y — Item 2: probe coverage checked against the declaration

The v2.3 self-check iterated `probes` and compared each against its
expectation — with `probes: []` it printed 0/0 and passed: a vacuous
self-check. The declaration now enumerates its own clauses, and the
validator enumerates the required coverage **from the declaration's
structure**: one clause per match mode (`marker:word_boundary`,
`marker:substring`, from marker_matching.modes), one per classification
path (`classify:absence_marker`, `classify:match_rule`,
`classify:default_none_named` — the paths are now declared in the
declaration's new `classification` section), and one per certification
construction (`distinction:single-field`, `distinction:branch-contrast`,
`distinction:non-joined` — declared in distinction_certification's new
`constructions` list). Every probe carries a `covers` list; a declared
clause with no covering probe fails the run ("evaluator probe coverage:
uncovered clause … an unprobed clause is an unproven clause"). A
declaration too incomplete to enumerate clauses from also fails.

Three probes were added to the main corpus to cover the clauses the v2.3
set left bare: a classify probe on the absence path ("The settling artefact
is none currently available to the checker." → none_named), a classify
probe on the default path ("A quiet word about nothing in particular." →
none_named), and a distinction probe certifying now_past by branch-contrast
in the authored direction. The main corpus now runs **12/12 probes, clause
coverage 8/8**. Fixture: fixture-vacuous-probes (probes emptied on an
otherwise intact declaration) fails on the uncovered clauses.

### Part Z — Item 3: footprints replay

Emitted records were not yet evidence: nothing read them back. The
validator now **replays** every constitution footprint it emits: the
verdict is reconstructed from the trace alone — the structured
`removal_tests` entries (subject / removal / consequence), read
edge-type-aware (for co_constitutes every removal must conclude 'ceases';
for jointly_constitutes the removals of each party against the third must
conclude 'ceases' and the removals of the third against each party must
conclude 'persists' or 'changes'; any unmatched condition in the trace
derives 'fail') — and compared against the trace's stated verdict. A
mismatch fails the run. The same replay runs over any
`evaluation-footprints.json` artefact found in the corpus directory under
test. On the main corpus: **footprint replay: 2/2 constitution verdicts
reconstruct from their traces.**

Fixtures: fixture-footprints-replay-pass (a co-constitution pair corpus
plus a faithful footprints artefact generated by running the finished
validator on that fixture directory itself; the replay of the artefact
reads 4/4 — the pair's two edges and the investigative-method pair's two —
and passes) and fixture-fabricated-footprints (the same faithful traces
with the removal consequences falsified to 'persists'; the stated verdict
'constitution' does not reconstruct and the run fails on exactly that).

### Part AA — Item 4: the two-standard problem ends

The debt finding's home, `constitution_analysis` on
mtom.social.debt-relationship, was checked by a weaker bespoke loop: no
key-ordering beyond declaration-before-verdict, no consequence-vocabulary
enforcement, no outcomes-answer-declarations rule. The record has been
re-recorded in the governed constitution-record form — `identity_level`,
bounded `scope`, `declared` (one entry per removal, each with its own
scope), `results`, `break_decider`, `verdict`, `verdict_statement`, in
that order — and the validator now holds it to **the identical check** as
an edge's removal_test: one shared form checker
(`_check_constitution_form`) governs both, checking declaration-before-
outcomes-before-verdict order, subject resolution, level consistency
between declaration and consequence, bounded scope, the consequence
vocabulary, a note on every outcome, the break-decider at the relational
level, and the verdict statement naming its level. The analysis record
additionally requires its verdict to answer one of the hypotheses the
record itself declared. The reasoning for choosing the identical check
over moving the conclusion onto an edge: the finding is a judgment about
a concept (the debt relationship), not a claim stored on a relation;
moving it would have distorted what it is to satisfy a form. The finding
itself is unchanged — correlative, not co-constitutive; the relationship
grounds both roles; the zero stands — its **record** has risen to the
standard. The concept's first invariant now states the single standard.

### Part AB — Item 5: absence phrases are markers

`absence_phrases` were bare strings matched by substring — the one field
that had escaped the marker discipline. They are now marker objects
({"text": "on record yet", "match_mode": "substring"},
{"text": "none currently available", "match_mode": "substring"}), validated
by the same `_check_marker` as every other marker set, matched only
through `match_marker`, and the artefact-kinds concept's absence_rule and
invariants say so. The phrases and their mode are unchanged in effect:
substring was always their behaviour; it is now their authored form.

### Part AC — Item 6: match_marker normalises case

`match_marker` now lowercases both the text and the marker inside the
function; a capitalised authored marker matches as authored, and the guard
is the function rather than a probe or a call-site convention. Measured
over the corpus's original-casing decider field texts against all 102
authored markers, 331 marker/text pairs change outcome under the
normalisation (sentence-initial markers, e.g. 'A user' against the marker
'a user', are the typical case). In the v2.3 pipeline most call sites
pre-lowered their texts, so the practical exposure was small; the point of
the fix is that correctness no longer depends on each call site remembering
to lower its text first.

### Part AD — Item 7: branch-contrast direction

Branch-contrast certification accepted either pole assignment: poles split
across the two outcome branches certified whichever way round they stood,
and a swapped pair passed. The poles concept now declares, per lens, a
`branch_assignment` — which pole the correction branch carries and which
the misreading branch carries, with its basis stated on the concept — and
certification requires the authored direction; a pair split in the swapped
assignment certifies nothing, and the certification footprint names the
near miss ("poles split across the outcome branches in the swapped
assignment — the authored branch direction is not met").

The assignments, from each lens's defining confusion: self_other,
mine_yours, now_past and now_future take correction = pole_a, misreading =
pole_b (the correction branch states the case from the anchor pole — the
experiencing subject, the first-person possession, the present record —
and the misreading branch embodies the displaced pole). happening_vs_
potential takes correction = pole_b (potential), misreading = pole_a
(happening): this lens's defining confusion in the corpus is potential
treated as happening, so the correction branch affirms the potential side
and the misreading branch embodies the happening evidence.

The re-run, reported as found (work/certification-diffs.json,
work/blast-radius-v24.json): exactly **three deciders** lose a
certification, none gains one —
* mtom.schema.anchoring-in-manifest-reality/decider/1 (decided) loses
  happening_vs_potential;
* mtom.perspective.deixis/decider/1 (decided) loses happening_vs_potential;
* mtom.events.proposed-is-not-banked/decider/1 (undecided) loses now_future.
Certifications per lens, before → after: self_other 18 → 18, mine_yours
0 → 0, now_past 30 → 30, now_future 27 → 26, happening_vs_potential
26 → 24. Discriminated tags: happening_vs_potential 16 → 14; self_other 8,
now_past 17, now_future 10 unchanged. The three deciders are genuine
discriminations written against the opposite polarity of confusion; the
mechanical rule no longer certifies them, which is recorded here as a
stated limit of the authored direction, not as a finding against the
deciders. Fixture: fixture-swapped-poles (a now_past decider whose
branches stand in the swapped assignment while its stored distinction
claims the lens) fails on the recomputation.

### Part AE — Tail note, Gemini's note, and the totals

**Zero instances, per relation, in the validator's own output.** The
validator now prints, as its own lines and not only inside the type
counter: "evidenced constitution instances per relation: co_constitutes:
0 evidenced instances; jointly_constitutes: 2 evidenced instances."

**Gemini's note — basename fallback.** In a bare repo clone, 18 citation
excerpts reported deferred under v2.3 because `_find_source` resolved
only build-layout paths. `_find_source` now falls back to the source's
basename in any ancestor directory (and an ancestor's `source/`
directory), so a source living at a repository root resolves in every
clone. Measured on a simulated bare clone of this tree (data/ plus
mtomfAI101.txt at the root): the seven Level 101 excerpts verify in
source; the run reports 7 verified / 4 authored-only / 11 deferred, the
eleven being the SnowFall CLAIMS and Corpus Plan excerpts whose sources
genuinely do not live in a corpus clone — deferred is reported, never
silently passed. In this working tree the counts stand at 18 verified /
4 authored-only / 0 deferred.

**Totals, before → after.** Concepts 785 → 785. Relations 2,257 → 2,257.
Deciders 929 → 929 (entry-level 800, mtom-14 51, mtom-16 78); decided
417 → 417, disputed 3 → 3; decider status flips 0, stored kind flips 0
(stored-data diff measured in work/blast-radius-v24.json). Basis:
architectural 456 (all resolving), literature 10, introspective 123,
none 196 — unchanged. convention_ref UNKNOWN 2,034 of 2,071 — unchanged.
entry_status: 785 undecided, every entry carrying its named blockers.

**Fixtures: 26/26 calibrated** (work/fixture-results.json, recorded by a
dedicated runner stating expected outcome and named needle for each). The
twenty-one v2.3 fixtures keep their named defects and needles, updated
only where the wave changed the shape they exercise. Five are new:
fixture-swapped-poles (FAIL, recomputation), fixture-vacuous-probes
(FAIL, uncovered clause), fixture-word-boundary-artefact-pass (PASS, with
its own classify probe in the self-check), fixture-footprints-replay-pass
(PASS, artefact replay 4/4), fixture-fabricated-footprints (FAIL, verdict
does not reconstruct).

**Validator output on the final tree** (quoted in full in
work/validator-output-v24.txt; the footprints artefact was regenerated
from this main-corpus run **last**, after all fixture runs, and its counts
verified from the file itself: 2 constitution, 929 certification, 12
self-check): PASS, 0 failures; evaluator self-check 12/12, clause coverage
8/8; footprint replay 2/2; evidenced constitution instances —
co_constitutes: 0, jointly_constitutes: 2; citation excerpts 18 verified /
4 authored-only / 0 deferred; THE SIX INTEGRITIES — identity PASS,
semantic PASS, referential PASS, epistemic PASS, transformational PASS,
enforcement PASS.

### Forward notes — commissioned for the NEXT wave, not built here

Unchanged: (1) Véyrúnn's "The Metaphysics of the Unfinished Temple Roof"
teaching chapter (De Tecto Nondum Perfecto), its nine-row table preserved
verbatim at build/v3/work/ROOF-COMMISSION.md; (2) her round-50 material —
the reality of relationships (individual / relational / shared /
experienced) and the one-situation-many-lenses teaching method; (3) the
dependence taxonomy and the probe family, as commissioned. This wave's
branch-assignment bases and the three decertified deciders are recorded
toward the assessment machinery those commissions will need.

*End of the v2.4 appendix. Working papers: work/v24_authored.py,
work/v24_lib.py, work/v24_recompute.py, work/build_fixtures_v24.py,
work/run_fixtures_v24.py, work/v24_blast.py, work/certification-diffs.json,
work/blast-radius-v24.json, work/fixture-results.json,
work/validator-output-v24.txt. The evaluation footprints artefact stands
at tools/evaluation-footprints.json, regenerated from the final
main-corpus run.*

## Appendix — v2.5 mend wave (Parts AF–AN)

*Staging: build/v7, copied from build/v6 (the audited v2.4 tree) and never
back-written. No corpus data changed this wave: `json/` is frozen, and no
README or `pages/` file was touched. Vince's seven items concerned the
validator's own authority — where its committed artefact lives, what its
traces record, and whether its replay proves anything — and the fellowship
extension (Véyrúnn's fourth trace property, discriminability) makes eight.
Every footprint trace is now held to four properties — **fidelity,
completeness, replayability, discriminability**: the trace faithfully
records the evaluation that ran, completely enough to reconstruct its
verdict, in a form the replay can consume, and sensitively enough that
mutating one consequential entry changes the reconstructed verdict. The
four properties are named in the validator's docstring, in its printed
replay output, and here.*

### Part AF — Item 1: the external replay path, and silent absence

The defect as Vince stated it: the v2.4 validator looked for the committed
footprints artefact at `JSON_DIR/evaluation-footprints.json` — and on a
main run that path is `json/evaluation-footprints.json`, which does not
exist, because the main artefact lives beside the script at
`tools/evaluation-footprints.json`. So on the main run the committed
artefact was never found, never replayed, and its absence was silent: the
guard was `if os.path.isfile(...)`, with no failure on the other branch.
The two footprint fixtures worked only because a fixture's artefact lives
inside the fixture directory, which is its JSON_DIR.

The mend, and the reasoning for the artefact-location rule: **the artefact
belongs to the corpus under test, never to the validator.** The validator
is shared across corpora — every fixture run uses the same script — while
the artefact is one corpus's own record of its evaluations. Resolving it
relative to the script would make every corpus inherit (and be judged
against) whichever artefact happens to sit beside the shared script, which
is exactly the silent wrong-corpus evidence this item names. Resolution is
therefore relative to the corpus under test, in this order: (a)
`JSON_DIR/evaluation-footprints.json`; (b)
`<parent dir of JSON_DIR>/tools/evaluation-footprints.json`, which covers
both the repo layout (`data/` beside `tools/`) and the staging layout
(`json/` beside `tools/`). There is deliberately **no** fallback to
beside-the-script as an independent candidate: on a main run (b) reaches
the artefact because the corpus's parent is the tree root, not because the
script lives there. And absence is no longer silent: if the run carries
constitution verdicts in-run (in-run constitution footprints exist) and no
committed artefact is found at either location, the run **fails**, with a
message naming both locations searched. Evidence: before this wave's
closing regeneration, the main run found the v2.4 artefact via (b),
replayed it (2/2), and failed it as stale under Part AL — the path and the
absence rule both live. Fixture: fixture-missing-footprints-artefact (a
co-constitution corpus carrying verdicts, artefact withheld) fails on the
absence needle. fixture-fabricated-footprints still fails via the
committed artefact path with its needle 'does not reconstruct'.

### Part AG — Item 2: analysis footprints

The defect: the constitution_analysis loop called
`_check_constitution_form(ca, label, None)` — fp=None — so the corpus's
one analysis record (the debt finding on mtom.social.debt-relationship)
emitted no footprint at all, and nothing replayed it. The committed
artefact carried 2 constitution footprints (the jointly_constitutes pair)
for a corpus that makes 3 constitution judgments.

The mend: the analysis loop now builds a real footprint record through the
same channel as edge records — subject, a kind marker
(`constitution_analysis`, against the edges' `edge_removal_test`),
identity_level, scope, the break_decider where present (the form checker
records it), the declared hypotheses, the stated verdict, and the removal
entries in the same structured removal_tests form (grouped by removal, in
record order) that the replay consumes — and the trace is replayed
identically, in-run and from the committed artefact. The loop also gains
the in-run check the corpus lacked: the record's stated verdict must be
the hypothesis its own recorded outcomes derive (under Part AK's
derivation). The debt record **passes**: its outcomes (creditor and debtor
each persist on removal of the other, each ceases on removal of the
relationship) derive `by_third`, the pattern its verdict
`b_constituted_by_the_relationship` claims. Evidence: the constitution
section of the committed artefact grows from **2 to exactly 3**; the third
trace is the debt analysis, kind `constitution_analysis`, verdict
`b_constituted_by_the_relationship`; in-run replay and artefact replay
both report 3/3.

### Part AH — Item 3: a constitution verdict requires an edge

Scoping, reasoned: an analysis verdict asserts a claim whose shape is
named by its hypothesis key. That is this corpus's authored convention,
stated as a convention with its limit: the helper `_hypothesis_pattern`
reads the key's own words — a key naming *mutual* constitution of the pair
claims the pair_mutual pattern; a key naming the pair as *constituted by*
a third thing claims by_third; a key naming *neither* claims neither. A
hypothesis whose claim is not named in its key in one of these three
shapes is unrecognized and fails, rather than being guessed at. Enforced:
(i) a direct-mutual verdict requires a `co_constitutes` mirror pair
between the two declared subjects in the graph; (ii) a by-third verdict
requires the graph to carry that constitution's representation — for this
corpus, `grounds` edges from the third (the removal whose removal made
both parties cease) to both parties; (iii) a no-constitution verdict
requires no edge. A constitution-asserting verdict with its edges absent
fails.

Why `grounds` is the representation of the by-third direction, and a
`jointly_constitutes` ternary is not: the ternary runs the other way. In a
jointly_constitutes judgment the two parties constitute the third — remove
a party and the third ceases; remove the third and the parties persist.
The debt finding is the inverse: remove the third (the relationship) and
both parties cease *as roles*; the constitution runs from the third to
the parties. `grounds` is the corpus's edge for exactly that direction —
one thing standing under another as its ground — and the debt record
already carries it: debt-relationship `grounds` creditor and
debt-relationship `grounds` debtor. The record passes by those two edges.
Evidence: the main run passes item 3 silently (no failure line; the
verdict stands). Fixture: fixture-analysis-unmirrored-mutual — an analysis
whose outcomes genuinely derive pair_mutual (each party ceases on removal
of the other) but whose graph carries no co_constitutes mirror pair —
fails with 'requires its edge'.

### Part AI — Item 4: the declaration cannot shrink

The defect: REQUIRED_CLAUSES was derived from the declaration itself, so
a declaration that quietly dropped a mode or a construction shrank the
clause set with it, and the only floor was `len(REQUIRED_CLAUSES) < 3` —
a declaration could be a fraction of the evaluator and still pass.

The mend: the declared marker modes must **equal** the implemented
MATCH_MODES set, and the declared certification constructions must equal
the implemented construction set, held in the named constant
CERTIFICATION_CONSTRUCTIONS = {'single-field', 'branch-contrast'}. The
length floor is replaced by these equalities; a missing/empty declaration
still fails on its own line. One finding from disk, recorded plainly: the
frozen declaration also names a third construction, 'non-joined'. It is
not a certifying construction — in `distinction_detail` it is the explicit
negative outcome (construction None, the poles not joined), implemented
and probed as such (a distinction probe covers `distinction:non-joined`
and expects no certification). The equality is therefore enforced on the
certifying set, with 'non-joined' held in its own named constant
NON_CERTIFYING_CONSTRUCTIONS as the one permitted declared extra: a
declaration carrying any other unimplemented construction, or missing a
certifying one, fails. The corpus data being frozen this wave, the
alternative — failing the main corpus on a name its own declaration
carries for a real, implemented negative case — would have recorded a
defect where the disk shows a distinction, not a gap. Evidence: the main
declaration's modes {word_boundary, substring} equal MATCH_MODES and its
constructions pass the equality; clause coverage stands at 8/8.
Fixture: fixture-declaration-missing-mode (the declaration drops
'substring' while authored markers and probes still use it) fails with
'do not equal the implemented MATCH_MODES'.

### Part AJ — Item 5: probe covers validation

The defect: probe `covers` entries were never validated against
REQUIRED_CLAUSES — a probe could claim to cover a clause that does not
exist, and the coverage arithmetic would silently absorb it.

The mend: every covers entry of every probe must be a member of
REQUIRED_CLAUSES; an unknown clause name fails the run, naming the clause.
Evidence: all twelve main-corpus probes validate (their covers name only
the eight declared clauses). Fixture: fixture-probe-unknown-clause (a
self-consistent marker probe that also covers
'distinction:imaginary-construction') fails with 'unknown clause'.

### Part AK — Item 6: replay as independent reconstruction

The defect: `_replay_verdict` re-checked `all(consequence == 'ceases')` —
the checker's own rule re-read. A trace could reconstruct only because the
replay applied the same shortcut the checker had, not because the verdict
followed from the recorded removals.

The mend: the derivation re-applies the removal-test semantics to the
trace's recorded inputs — the recorded entries as (subject, removal,
consequence) triples, the identity level, the scope, and the break-decider
where the level requires one (a relational trace with no break-decider
recorded derives 'fail', as does any trace recording
unmatched_conditions). For a **pair** trace, constitution is derived iff
for each party, the entry whose subject is the *other* party and whose
removal is *this* party concludes 'ceases' — the pairing structure itself
is checked, so a self-removal entry or a wrongly-paired entry does not
count, and no extra entry may stand in the trace. For a **ternary** trace,
the constituted third (the edge's target) must cease on removal of *each*
party, and each party must persist or change on removal of the third,
over exactly the four expected pairings. For an **analysis** trace, the
derivation produces the outcome *pattern* (pair_mutual / by_third /
neither, via the shared `_derive_analysis_pattern`) and compares it
against the pattern the trace's stated verdict claims, read through the
Part AH hypothesis-key convention — one shared helper for the in-run check
and the replay alike. A derivation that disagrees with the stated verdict
fails the replay. The same derivation runs over in-run traces and the
committed artefact alike. Evidence: main run — in-run replay 3/3,
committed artefact replay 3/3; fixture-footprints-replay-pass 4/4;
fixture-fabricated-footprints (every consequence falsified) fails
reconstruction, as before, now under a derivation that reads the entries'
pairing rather than their aggregate.

### Part AL — Item 7: artefact freshness

The defect: nothing compared the committed artefact against the run that
stood beside it — a stale artefact (the v2.4 artefact against the v2.5
corpus, say) replayed clean and said nothing about its age.

The mend: after all footprints are emitted, the in-memory footprints are
diffed against the committed artefact (when one is found): the
constitution, certification, and self_check sections must be identical,
and for the run section the concepts and relations counts only. A stale
committed artefact fails, with the differing sections named. The scope of
the diff, stated: the run record's `json_dir` is a location stamp —
hand-normalized to "data" in committed artefacts by standing practice —
and is **not evidence**; it is never compared. (The run record's failure
count likewise is not compared: it counts the freshness failure itself on
a regeneration run, and comparing it would make a fresh artefact
unwritable.) Evidence: the first v2.5 main run failed on exactly this —
'committed footprints artefact is stale: sections differ … constitution'
— against the v2.4 artefact, and no other section; after the closing
regeneration the final run passes with the artefact fresh. Fixture
interaction, audited: every PASS fixture whose corpus carries constitution
verdicts in-run (all of them — the fixture base carries the
jointly_constitutes pair) now carries a committed artefact generated by
running the new validator on the fixture itself, never hand-composed;
FAIL fixtures may carry additional freshness/absence failures only where
their artefact is deliberately withheld or falsified, and every named
needle still appears (31/31, work/fixture-results.json).

### Part AM — Item 8: discriminability, the fourth trace property

Véyrúnn's fourth trace property, beside fidelity, completeness, and
replayability: **discriminability** — a trace must be sensitive enough
that changing one consequential recorded outcome changes what the replay
derives. A trace format in which a falsified entry still reconstructs the
stated verdict would be evidence of nothing. The four properties are
named in the validator's docstring, in its printed replay output ("footprint
traces are held to four properties — fidelity, completeness,
replayability, discriminability"), and in this appendix. Evidence /
fixture: fixture-mutated-trace-replay — a faithful corpus whose committed
artefact was generated by running the validator on the fixture itself
(that run passes), after which **exactly one** consequential removal entry
in one trace was mutated (the investigative-method trace, slot
remove_first: removing mtom.schema.engineering from
mtom.schema.investigative-method, 'ceases' → 'persists'). The mutated
artefact no longer reconstructs: the run fails with 'does not reconstruct'
(and the constitution section is named stale under Part AL). One entry,
one changed verdict — the trace discriminates.

### Part AN — Tail note and the totals

**Totals, before → after.** Concepts 785 → 785. Relations 2,257 → 2,257.
Constitution footprints 2 → **3** (the debt analysis joins the
jointly_constitutes pair); certification 929, self-check 12 — unchanged.
Evidenced constitution instances — co_constitutes: 0, jointly_constitutes:
2 — unchanged; the debt finding does not reopen and stands as recorded in
Part AG/AH. Evaluator self-check 12/12, clause coverage 8/8. Citation
excerpts 18 verified / 4 authored-only / 0 deferred — unchanged.

**Fixtures: 31/31 calibrated** (work/fixture-results.json, recorded by
work/run_fixtures_v25.py stating expected outcome and named needle for
each). The twenty-six v2.4 fixtures keep their named defects and needles;
five are new: fixture-missing-footprints-artefact (FAIL, absence),
fixture-analysis-unmirrored-mutual (FAIL, requires its edge),
fixture-declaration-missing-mode (FAIL, modes equality),
fixture-probe-unknown-clause (FAIL, unknown clause),
fixture-mutated-trace-replay (FAIL, does not reconstruct). All fixture
artefacts were (re)generated by work/build_fixtures_v25.py under the new
validator — faithful by construction, mutated only where a fixture's
defect is the mutation.

**Validator output on the final tree** (quoted in full in
work/validator-output-v25.txt; the footprints artefact was regenerated
from the main-corpus run **last**, after all fixture runs, its run
record's json_dir hand-normalized to "data" and no other hand edit, and
its counts verified from the file itself: 3 constitution, 929
certification, 12 self-check): PASS, 0 failures; footprint replay 3/3
in-run and 3/3 from the committed artefact, found via the corpus-relative
path, replayed, and fresh; THE SIX INTEGRITIES — identity PASS, semantic
PASS, referential PASS, epistemic PASS, transformational PASS,
enforcement PASS. The final proof run rewrote the artefact beside the
script with the staging abspath in json_dir; json_dir was re-normalized
to "data" afterward and the three sections verified byte-identical to
their pre-run hash — the sections, not the stamp, are the evidence, and
no section changed.

*End of the v2.5 appendix. Working papers: work/build_fixtures_v25.py,
work/run_fixtures_v25.py, work/fixture-results.json,
work/validator-output-v25.txt. The evaluation footprints artefact stands
at tools/evaluation-footprints.json, regenerated from the final
main-corpus run.*

---

## Appendix v2.6 — the second mend wave (Vince's FAIL of v2.5, six items)

Vince's verdict on v2.5 (commit 5c12a4c) was FAIL. He accepted the Part AI
deviation in substance — "correct in substance, and under-specified in
mine" — and found the residue of it plus five more items. Gemini passed
v2.5 cleanly; her one minor note rides along in Part AQ. This wave mends
all six items. Corpus data stayed frozen except the two authorized
changes: the version-stamp fields (Part AR) and the evaluator-semantics
split declaration (Part AO) — verified by a structural diff of every
json/ document against the v2.5 tree, which shows exactly those fields
and no others.

### Part AO — Item 0: the split must be authored, not coded

The defect, as Vince stated it: CERTIFICATION_CONSTRUCTIONS and
NON_CERTIFYING_CONSTRUCTIONS are private validator constants; moving a
construction between sets silently changes its obligation. The split
between what certifies and what does not was decided in code, where no
reader of the corpus could see it, dispute it, or watch it change.

The mend: the split is now declared in the authored corpus data, on
mtom.schema.evaluator-semantics alongside the other evaluator semantics:
`distinction_certification` carries `certifying_constructions`
(['single-field', 'branch-contrast']), `non_certifying_constructions`
(['non-joined']), and a `split_rule` statement naming the arrangement.
The validator reads the split from the declaration and enforces
declared-equals-implemented against it: the two declared sets must
partition the declared constructions, the declared certifying set must
equal the implemented CERTIFICATION_CONSTRUCTIONS, and the declared
non-certifying set must equal NON_CERTIFYING_CONSTRUCTIONS. The private
constants remain only as the implementation mirror the declaration is
checked against — they are no longer the authority, and moving a
construction between the declared sets while the implementation is
unchanged fails the run. The non-certifying outcome stays covered by its
probe: the distinction probe covering `distinction:non-joined` still
expects no certification, and the main run's self-check stands at 12/12
with clause coverage 8/8. Evidence: the main corpus passes with the
authored split in place. Fixture: fixture-declaration-split-moved — the
declaration moves 'branch-contrast' from certifying_constructions to
non_certifying_constructions, implementation unchanged — fails with
'do not equal the implemented certifying constructions'.

### Part AP — Item 1: a `neither` verdict forbids the edge (neither-forbids-edge)

The defect, as Vince stated it: pair_mutual and by_third verdicts require
their representation in the graph; `neither` required nothing — a
co_constitutes edge added beside a `neither` analysis failed nothing, so
a negative conclusion and its contradiction could coexist in one corpus.

The mend: negative verdicts now forbid the edges they deny. In the
analysis loop, a verdict claiming the `neither` pattern (per the
hypothesis-pattern helper's own terms) fails if the graph carries ANY of
the representations its positive alternatives would require: a
co_constitutes edge between the two declared subjects in either
direction (the pair_mutual representation); a jointly_constitutes
ternary whose parties, target, and co_party include both subjects (the
ternary representation); or grounds edges from a common third to both
subjects (the by_third representation, the same grounds form Part AH
requires when by_third is asserted). Each contradiction found fails on
its own line, naming the representation. Evidence: the main corpus's one
analysis (the debt record) claims by_third, not neither, and the main run
passes unchanged. Fixture: fixture-neither-forbids-edge — a `neither`
analysis, its outcomes genuinely deriving `neither` (each party persists
on removal of the other), on the fixture pair whose graph carries the
co_constitutes mirror pair — fails with exactly one failure: 'a negative
verdict forbids the edges it denies'.

### Part AQ — Item 2: the analysis replay can express a failed form

The defect, as Vince stated it: _replay_verdict returns 'fail' on any
unmatched condition, but the analysis branch of the replay compared that
against _hypothesis_pattern(stated), which only ever yields the three
patterns — so an analysis with one unmatched condition produced a replay
ERROR instead of a replayed verdict. A pattern was being compared
against a failure as if they were the same kind of thing.

The mend: the replay derives its expected verdict from the stated
hypothesis, and 'fail' — the failed-form verdict — is a first-class
replay outcome for analyses. _replay_set's analysis branch now expresses
both sides in one vocabulary: the run's verdict for an analysis is its
claimed pattern when its recorded outcomes derive it, and 'fail'
otherwise; the replayed verdict is the derived pattern when it equals
the claimed pattern, and 'fail' otherwise. Agreement between them is a
verdict agreeing with itself; disagreement remains a genuine replay
machinery failure ('does not reconstruct'). When both are 'fail', the
run prints the agreement in so many words — "the analysis fails its own
replay and the replay agrees (a verdict, not a replay machinery error)"
— distinguishable in the output from a machinery error. Fixture:
fixture-analysis-failed-form-replay — an analysis at the relational
level with one unmatched condition (no break-decider) whose outcomes
otherwise derive its stated pair_mutual pattern. The run FAILs on the
analysis (two failures: the missing break-decider, and the stated
verdict not following, the outcomes deriving 'fail'), the in-run replay
reports 5/5 with the agreement line printed, and no 'does not
reconstruct' machinery failure appears.

Rider (Gemini's minor note on v2.5): the comment above the replay spoke
of the derivation "re-applying" scope, while _replay_verdict in fact
checks unmatched_conditions, the recorded entries and their pairing, and
the break-decider where the level requires one. The comment now says
exactly what the function checks, and states where scope belongs: scope
is enforced in-run by the form checker (bounded extent + bounds) and, on
the committed artefact, by the freshness diff, which compares the
artefact's sections — scope included — against the run's footprints.

### Part AR — Item 3: version drift, and the stamp doctrine

The defect, as Vince stated it: the wrapper and index checks still
expected '2.4' while the validator was v2.5, so successive trees were
version-identical and freshness could not tell stale from current.

The mend: the corpus version stamp advances to 2.6 in every place it
lives — the version field of all seventeen documents and of the index,
in the main corpus and in every fixture — and the validator holds one
expected version (EXPECTED_VERSION = '2.6') against which every
document's stamp and the index's stamp are checked; any mismatch fails
the run, naming the stamp found and the stamp expected. Fixture:
fixture-version-stamp-mismatch — one document's stamp left at '2.5' —
fails with 'version stamp is'.

The doctrine, recorded in full as ordered: **the version stamp is the
one field that must move under a freeze, because freshness depends on
trees being distinguishable.** A data freeze protects content; the stamp
is not content, it is identity. If two successive trees carry the same
stamp, no freshness check, no artefact diff, and no reader can tell the
stale tree from the current one, and every guarantee built on that
distinction — the committed-artefact freshness diff of Part AL included
— silently degrades to comparing a tree against itself. So under any
freeze, in any wave, the stamp moves and only the stamp moves: concept
content is frozen, the stamp is not, and a validator that finds the
wrong stamp fails the tree rather than guessing which tree it is
looking at.

### Part AS — Item 4: fixture artefact weight

The defect, as Vince stated it: as of v2.5 each fixture effectively
needed its own committed footprints artefact, byte-fresh — 31 artefacts
to regenerate on any evaluator change, and a defect fixture whose
artefact went stale failed spuriously, on a defect that was not its own.

The mechanism, designed and reasoned here in full: **freshness is
per-fixture on demand, not committed copies of everything.** A committed
artefact is evidence about ONE corpus — the corpus that stands behind
it. A fixture is not such a corpus: it is a probe, run to see the
validator fail (or pass) on a named defect, and its footprints are
needed only for the duration of its own run. So fixture runs now
generate their footprints to a temporary location and replay from
there: the fixture runner (work/run_fixtures_v26.py) runs each
non-artefact fixture twice — a generation run with
MTOM_FOOTPRINTS_OUT pointed at a temp file, then the verdict run with
MTOM_FOOTPRINTS_IN naming that file, so the replay and the freshness
diff run against the on-demand artefact the fixture itself just
produced. The validator's side of the mechanism: a committed artefact
remains optional and, when present, is replayed and freshness-checked
exactly as in v2.5; MTOM_FOOTPRINTS_IN, when set, takes that role for
the run; when neither is present, no committed artefact is required and
none is freshness-checked — UNLESS the corpus declares one required by
carrying an `evaluation-footprints.required` sentinel (in the corpus
directory, or in the tools/ directory beside it), in which case absence
fails with the v2.5 needle. The main corpus carries the sentinel in its
tools/ directory and stands behind its committed artefact as before.
The artefact-DEFECT fixtures — fixture-fabricated-footprints,
fixture-mutated-trace-replay, fixture-missing-footprints-artefact,
fixture-footprints-replay-pass — keep exercising the committed-artefact
path inside their own fixture trees: their artefact state is their
defect (or their pass condition), set deliberately at fixture-build
time by work/build_fixtures_v26.py, never a stale accident.
fixture-missing-footprints-artefact carries the sentinel in its fixture
directory and no artefact — the absence itself, declared.

Acceptance evidence: (a) committed fixture artefacts removed — 27, every
fixture except the four artefact-path fixtures above:
fixture-absent-reason-boilerplate, fixture-absent-reason-pass,
fixture-absent-reason-wrong-count, fixture-analysis-unmirrored-mutual,
fixture-asymmetry, fixture-co-constitutes-pass, fixture-cycle,
fixture-declaration-missing-mode,
fixture-discriminating-construction-pass, fixture-fabricated-citation,
fixture-folded-dispute, fixture-level-after-verdict,
fixture-mislabel-citation, fixture-mislabel-distinction,
fixture-mislabel-observable, fixture-missing-coverage,
fixture-near-miss-poles, fixture-probe-unknown-clause,
fixture-relational-no-break-decider, fixture-self-certified-tag,
fixture-shuffled-rules-pass, fixture-sink, fixture-stale-semantics,
fixture-swapped-poles, fixture-vacuous-pass, fixture-vacuous-probes,
fixture-word-boundary-artefact-pass. (b) After the battery first ran
36/36, the evaluator was touched — a comment line added to
validate_corpus.py, the change left in place as the probe's own record —
and the full fixture battery re-ran: 36/36 calibrated, NO spurious
failures. Under the v2.5 arrangement the same class of change put every
fixture's committed artefact at risk; under on-demand freshness there is
nothing committed to go stale. (c) All artefact-defect fixtures still
fail/pass on their named needles: fabricated 'does not reconstruct',
mutated-trace 'does not reconstruct', missing-artefact 'no committed
evaluation-footprints artefact', replay-pass PASS with 'footprint
replay (corpus artefact): 4/4'.

### Part AT — Item 5: discriminability's other half

The defect, as Vince stated it: v2.5 proved a consequential mutation
changes the replayed verdict (fixture-mutated-trace-replay, Part AM);
nothing proved an INCONSEQUENTIAL mutation leaves it unchanged. A replay
that failed on every mutation, consequential or not, would discriminate
nothing — it would merely be brittle.

The mend: fixture-inconsequential-mutation-pass — a PASS fixture whose
committed artefact was generated faithfully by running the validator on
the fixture itself (that run passes), after which exactly one field was
mutated: the run record's `json_dir`, set to '/nonexistent/stale-tree/data'.
Why that field is genuinely non-consequential, argued: `json_dir` is a
location stamp — it records where the corpus happened to sit when the
artefact was generated, nothing about what was evaluated. The replay
never reads it (the derivation consumes removal entries, identity level,
and break-decider only), and the freshness diff never compares it (Part
AL: the stamp "is NOT evidence; it is never compared" — hand-normalized
to "data" in committed artefacts by standing practice, which is itself a
routine, accepted mutation of exactly this field). Mutating it changes
no verdict the artefact carries, by the validator's own stated rules.
The fixture's run passes: replay (corpus artefact) 4/4, RESULT PASS —
the same verdict as the faithful artefact reconstructs.

The discriminability pair, named: **fixture-mutated-trace-replay** (one
consequential entry changed — the verdict changes, the run fails) and
**fixture-inconsequential-mutation-pass** (one non-consequential field
changed — the verdict stands, the run passes). Together they bound the
replay's sensitivity from both sides: it responds to what matters and
is indifferent to what does not, which is what discriminability means.

### Part AU — Tail note and the totals

**Totals, before → after.** Concepts 785 → 785. Relations 2,257 →
2,257. Constitution footprints 3, certification 929, self-check 12 —
unchanged. Evidenced constitution instances — co_constitutes: 0,
jointly_constitutes: 2 — unchanged. Evaluator self-check 12/12, clause
coverage 8/8. Citation excerpts 18 verified / 4 authored-only /
0 deferred — unchanged. Corpus data changes against the v2.5 tree,
verified by structural diff: the version field of 17 documents + the
index (Part AR) and the evaluator-semantics split declaration (Part AO);
nothing else.

**Fixtures: 36/36 calibrated** (work/fixture-results.json, recorded by
work/run_fixtures_v26.py), and 36/36 again after the evaluator touch of
Part AS. The thirty-one v2.5 fixtures keep their named defects and
needles; five are new: fixture-declaration-split-moved (FAIL, split
equality), fixture-neither-forbids-edge (FAIL, forbids the edges it
denies), fixture-analysis-failed-form-replay (FAIL, fails its own
replay), fixture-version-stamp-mismatch (FAIL, version stamp),
fixture-inconsequential-mutation-pass (PASS, replay 4/4).

**Validator output on the final tree** (quoted in full in
work/validator-output-v26.txt; the footprints artefact was regenerated
from the main-corpus run **last**, after all fixture runs, its run
record's json_dir hand-normalized to "data" and no other hand edit, and
its counts verified from the file itself: 3 constitution, 929
certification, 12 self-check): PASS, 0 failures; footprint replay 3/3
in-run and 3/3 from the committed artefact; THE SIX INTEGRITIES —
identity PASS, semantic PASS, referential PASS, epistemic PASS,
transformational PASS, enforcement PASS. The final proof run rewrote its
footprints to a temporary location only; the committed artefact's three
sections verified hash-identical before and after the proof run, and
its json_dir stands at "data".

*End of the v2.6 appendix. Working papers: work/build_fixtures_v26.py,
work/run_fixtures_v26.py, work/fixture-results.json,
work/validator-output-v26.txt. The evaluation footprints artefact stands
at tools/evaluation-footprints.json, regenerated from the final
main-corpus run; the main corpus's artefact-required sentinel stands at
tools/evaluation-footprints.required.*

---

## Appendix v2.7 — the third mend wave (Gemini's and Vince's FAILs of v2.6, six items)

Both auditors FAILED v2.6 (commit d38790f). The severe finding was
shared: the failed-form replay verdict of Part AQ, as implemented, made
the analysis replay agree with itself by construction — a tautology —
so the analysis branch of the replay could never fail. Gemini proved it
live on v2.6: flipping `remove_third_if_applicable[0].consequence` from
'ceases' to 'persists' in the committed debt trace no longer triggered
'does not reconstruct' (it did on v2.5), and a fabricated stated verdict
produced the same false agreement; only the freshness diff caught
either tamper. This wave mends that and five further items. Corpus data
stayed frozen except the version-stamp fields (Part BA) — verified by a
deep structural diff against the v2.6 (build/v8) tree.

### Part AV — Item 1: the tautology (severe), and the replay-path tautology audit

The defect, in the code as shipped in v2.6
(`_replay_set`'s constitution_analysis branch):

    run_verdict = claimed if (claimed is not None and derived == claimed) else 'fail'
    replayed = derived if derived == claimed else 'fail'
    if replayed != run_verdict: fail(...)

Both sides are functions of the single condition `derived == claimed`:
when it holds, both sides equal `claimed`/`derived` (the same value);
when it fails, both sides equal 'fail'. `replayed != run_verdict` is
therefore unsatisfiable — dead code — and the analysis branch of the
replay could never emit 'does not reconstruct'.

The mend: the replay now derives its verdict from the trace ALONE and
compares it against a target computed only from the trace RECORD:

    expected = 'fail' if fp.get('unmatched_conditions') else claimed
    if derived != expected: fail('does not reconstruct')

`claimed` is the hypothesis pattern of the verdict recorded on the
footprint record at evaluation time (the trace's stated verdict);
`expected` is 'fail' exactly when the trace itself carries
unmatched_conditions. Neither is computed from `derived`. Both
auditors' shapes hold simultaneously: Vince's — expected is 'fail' if
the trace carries unmatched conditions, else the claimed verdict, and a
mismatch fails as does-not-reconstruct; Gemini's — the comparison
target is the outcome recorded on the footprint record at evaluation
time, not a re-derivation in the replay.

Required behaviours, each proven:
(a) Mutated debt trace FAILS replay. On a temp copy OUTSIDE the staging
tree (`/tmp/mtom-tamper/tamper-a.json`, a copy of the committed
artefact with exactly one entry changed:
`remove_third_if_applicable[0]`, subject mtom.social.creditor, removal
mtom.social.debt-relationship, consequence 'ceases' -> 'persists'),
run via MTOM_FOOTPRINTS_IN: exit 1, "stated verdict
'b_constituted_by_the_relationship' for 'mtom.social.debt-relationship'
does not reconstruct from its trace — the trace's own removals derive
'fail', not the pattern the verdict claims ('by_third')"
(work/tamper-test-a-v27.txt).
(b) Fabricated stated verdict FAILS replay. On a temp copy
(`/tmp/mtom-tamper/tamper-b.json`, the committed artefact with only the
analysis trace's verdict set to 'a_direct_mutual_constitution'): exit
1, "stated verdict 'a_direct_mutual_constitution' for
'mtom.social.debt-relationship' does not reconstruct from its trace —
the trace's own removals derive 'by_third', not the pattern the
verdict claims ('pair_mutual')" (work/tamper-test-b-v27.txt).
The same two behaviours are also calibrated inside the fixture battery
as on-demand fixtures (their defects are introduced by the runner into
the generated artefact, so no committed artefact is added — see Part
AZ): fixture-analysis-mutated-trace-replay (FAIL, 'does not
reconstruct') and fixture-analysis-fabricated-verdict-replay (FAIL,
'does not reconstruct'). Both fixtures' corpora are clean — the runner
asserts each generation run PASSes before the mutation is applied.
(c) A genuinely failed-form analysis still replays to 'fail' and
AGREES: fixture-analysis-failed-form-replay keeps its v2.6 behaviour —
the run FAILs on the analysis, the replay prints "the analysis fails
its own replay and the replay agrees (a verdict, not a replay
machinery error)", and no does-not-reconstruct failure appears.
(d) The honest corpus replays 3/3: the main run reports "footprint
replay: 3/3 constitution verdicts reconstruct from their traces" and
"footprint replay (corpus artefact): 3/3".

**Tautology audit — the entire replay path.** Every comparison in the
replay path (`_replay_verdict`, `_derive_analysis_pattern`,
`_replay_set`, `_is_traced`, and the freshness diff that guards the
replayed artefact) was checked for the same disease: two sides derived
from a single value, making the comparison unsatisfiable. Sites and
verdicts:
1. `_replay_set`, analysis branch — WAS the tautology; FIXED (above).
   Target now from the record, derivation from the trace entries.
2. `_replay_set`, edge branch — `derived != stated`, where `derived`
   comes from `_replay_verdict` over the trace entries and `stated` is
   the verdict field recorded at evaluation time. Two independent
   sources. NOT tautological; proven failable by
   fixture-mutated-trace-replay and fixture-fabricated-footprints.
3. `_replay_verdict`, unmatched-conditions gate — returns 'fail' when
   the trace's recorded unmatched_conditions list is non-empty. This is
   a read of one recorded field, not a comparison of a value against
   itself; downstream it is compared against the recorded verdict
   (edge branch) or the record-derived expected (analysis branch), and
   both comparisons can fail. NOT tautological.
4. `_replay_verdict`, relational break-decider gate — returns 'fail'
   when the recorded identity level is relational and no break-decider
   is recorded. A presence check on recorded fields. NOT tautological.
5. `_replay_verdict`, pair branch — the recorded entry pair-set is
   compared against `{(target, src), (src, target)}`, where src/target
   come from the trace's recorded edge string, and each party's
   consequence is compared against the literal 'ceases'. Entry-set,
   pairing, and consequences are three separately recorded contents;
   changing any one (fixture-mutated-trace-replay) fails the check.
   NOT tautological.
6. `_replay_verdict`, jointly branch — parties are read from the
   entries' ids minus the edge-string target; the entry count (== 4),
   the party count (== 2), the pair-set completeness, and each
   consequence against the literals 'ceases' / 'persists'/'changes'
   are checked. The pair-set sub-check builds its expected set from
   the same entries' ids, so on its own it is a completeness check
   (it fails on missing, extra, duplicated, or cross-paired entries —
   e.g. an entry pairing the two parties with each other); the
   verdict content is carried by the independent consequence checks.
   Verdict: NOT a verdict tautology; recorded here as the one site
   whose expected set is entry-derived, with its actual failure modes
   named.
7. `_derive_analysis_pattern` — patterns are derived from the recorded
   (subject, removal, consequence) triples against the literal
   consequence vocabulary. Its two call sites compare the derivation
   against independent records: in-run, against the hypothesis claimed
   by the corpus record's verdict key; in replay, against the
   record-derived expected of site 1. NOT tautological.
8. `_is_traced` — a gate (verdict in ('constitution', 'fail'), or an
   analysis verdict naming a recognized hypothesis), deciding WHICH
   records are replayed. It compares no value against itself and
   asserts no verdict. NOT a comparison site; noted for completeness.
9. Freshness diff (the replayed artefact's guard) — the artefact's
   constitution / certification / self_check sections are compared
   against THIS run's independently produced footprints; the run
   counts against counts computed live from the corpus; and (new in
   v2.7, Part AY) the recorded validator version against this
   validator's version. Two separately produced records throughout.
   NOT tautological; proven failable by the stale-artefact failures in
   fixtures and by the v2.6-artefact regeneration run of Part BA.
No further tautological site was found; the one found was fixed.

### Part AW — Item 2: the invariants version gate

The defect: the invariants requirement was gated by
`re.search(r'v2\.[1234]', prov.status)` — a literal version list. A
concept whose provenance named v2.5, v2.6, or any later version escaped
the requirement entirely: the gate exempted exactly the newest
concepts, the ones the check exists for.

The mend: the gate carries no literal version list. It extracts every
`v<major>.<minor>` named in the provenance status and derives its
threshold from the single declared constant EXPECTED_VERSION: any
named version in the expected version's series at minor >= 1 — the
current version, earlier versions in the series, and later ones alike
— triggers the requirement. A concept whose provenance names the
CURRENT version (2.7) must carry invariants. The failure message names
the version found and the current version. Evidence: the main corpus
passes (every version-naming concept in it carries invariants — 30
naming v2.1, 20 v2.2, 8 v2.3, 8 v2.4, verified from the data).
Fixture: fixture-current-version-no-invariants — a concept whose
provenance status reads "v2.7 — authored in the v2.7 wave" and which
carries no invariants — FAILs with 'carries no invariants'. Under the
v2.6 gate this fixture's defect was invisible by construction.

### Part AX — Item 3: neither-forbidding, any subject count

The defect: the v2.6 neither-forbids-edge block sat inside
`if len(_subjects) == 2:` with no else — a one- or three-subject
`neither` analysis passed unexamined, its graph representations
unchecked.

The mend (the general implementation, not a loud failure): the
forbidding check now applies for ANY declared subject count.
`_derive_analysis_pattern` derives 'neither' for any subject count
(no recorded entry concludes 'ceases' at all — a claim about the whole
outcome set), while the pair shapes remain pair-only. The forbidding
check examines: co_constitutes edges across ALL subject pairs;
jointly_constitutes ternaries involving both members of any subject
pair; grounds edges from a common third to ALL declared subjects
(the by_third representation across the set); and, for a single
declared subject, any co_constitutes edge or jointly_constitutes
ternary that subject takes part in. Fixtures:
fixture-neither-three-subjects — a three-subject `neither` analysis
whose outcomes genuinely derive 'neither' on a graph carrying the
co_constitutes mirror pair between two of the subjects — FAILs with
'forbids the edges it denies'; fixture-neither-one-subject — a
one-subject `neither` analysis on a subject carrying a co_constitutes
edge — FAILs with the same needle. The v2.6 two-subject fixture
(fixture-neither-forbids-edge) keeps its behaviour, and the main
corpus's one analysis (by_third, not neither) is unaffected.

### Part AY — Item 4: freshness guards

(a) The reported skip. When no artefact is in play (no committed
artefact and MTOM_FOOTPRINTS_IN unset) and none is declared required,
freshness was previously skipped silently — an invisible skip is a
silent pass. The freshness block now prints, exactly where the
freshness verdict would have printed: "footprint freshness: SKIPPED —
freshness-skip-reported: no artefact in play for this corpus (no
committed artefact and MTOM_FOOTPRINTS_IN unset), so no freshness
comparison was performed; this skip is reported, not silent (v2.7)".
Fixture: fixture-freshness-skip-reported — a clean corpus run DIRECT
(single-phase, no MTOM_FOOTPRINTS_IN) by the runner — PASSes with the
slug 'freshness-skip-reported' in its output.
(b) The validator version is freshness-compared. The run record has
always stamped the validator's version at evaluation time; it is now
stamped from EXPECTED_VERSION ('validate_corpus.py v2.7') and the
freshness diff compares the artefact's recorded validator version
against it — a mismatch appends "run (validator version: artefact
records ..., this run is ...)" to the stale-sections list and FAILs
the run. (Previously the comparison excluded the whole run section bar
the two counts.) Live proof on this very tree: the first v2.7 main run
against the still-v2.6 committed artefact failed with exactly one
failure — "run (validator version: artefact records
'validate_corpus.py v2.6', this run is 'validate_corpus.py v2.7')" —
and passed after regeneration. Fixture:
fixture-validator-version-mismatch — a clean corpus whose on-demand
artefact's run.validator the runner sets to 'validate_corpus.py
v0.0-fixture' — FAILs with 'run (validator version' in the stale
message. The defect lives in the on-demand artefact, not a committed
one, so item 5's count of committed fixture artefacts is untouched.

### Part AZ — Item 5: fixture artefacts in staging, and the push-road lesson

Verified by listing (`find tools/fixtures -name
evaluation-footprints.json`): build/v9 contains EXACTLY the four
deliberate artefact-path fixtures' artefacts and no others —
tools/fixtures/fixture-fabricated-footprints/evaluation-footprints.json,
tools/fixtures/fixture-footprints-replay-pass/evaluation-footprints.json,
tools/fixtures/fixture-inconsequential-mutation-pass/evaluation-footprints.json,
tools/fixtures/fixture-mutated-trace-replay/evaluation-footprints.json.
All seven v2.7 fixtures were designed to need no committed artefact
(their defects live in their corpora or in on-demand artefacts the
runner generates into a temporary directory), so the count stays four.

**The push-road lesson, recorded as ordered:** manifest pushes cannot
delete. The v2.6 claim of 27 removed fixture artefacts was true of the
staging tree and false of the repository tree: a push that carries a
manifest of files to write can add and overwrite, but a file absent
from the manifest is not thereby absent from the repo — deletions
need a dedicated tree operation (an explicit delete / tree-rewriting
step against the repository tree itself), verified afterward by
listing the REPO tree, not the staging tree. Any future wave that
removes files must treat the deletion as its own operation with its
own verification, never as a side effect of pushing what remains.

### Part BA — Item 6: close-out, totals, and the freeze audit

Version stamp 2.7 enforced: EXPECTED_VERSION = '2.7'; the stamps in
the corpus JSON data and the index advanced 2.6 -> 2.7 (the version
field of all seventeen documents and of the index, in the main corpus
and in every fixture — fixture-version-stamp-mismatch's doc-06 stamp
stays at 2.5, its named defect, stale against 2.7 exactly as before).

**Freeze audit.** Deep structural diff of the data (json/) between
build/v8 and build/v9, parsed-JSON recursive comparison of all 18
files: 18 differences in total, every one at path /version (2.6 ->
2.7), and ZERO non-version differences. The only permitted data
change is the one that occurred.

**Totals, before -> after.** Concepts 785 -> 785. Relations 2,257 ->
2,257. Constitution footprints 3, certification 929, self-check 12 —
unchanged. Evidenced constitution instances — co_constitutes: 0,
jointly_constitutes: 2 — unchanged. Evaluator self-check 12/12, clause
coverage 8/8. Citation excerpts 18 verified / 4 authored-only /
0 deferred — unchanged.

**Fixtures: 43/43 calibrated** (work/fixture-results.json, recorded by
work/run_fixtures_v27.py). The thirty-six v2.6 fixtures keep their
named defects and needles; seven are new:
fixture-current-version-no-invariants (FAIL, carries no invariants),
fixture-neither-three-subjects (FAIL, forbids the edges it denies),
fixture-neither-one-subject (FAIL, forbids the edges it denies),
fixture-freshness-skip-reported (PASS, freshness-skip-reported),
fixture-validator-version-mismatch (FAIL, run (validator version),
fixture-analysis-mutated-trace-replay (FAIL, does not reconstruct),
fixture-analysis-fabricated-verdict-replay (FAIL, does not
reconstruct).

**Validator output on the final tree** (quoted in full in
work/validator-output-v27.txt; the footprints artefact was regenerated
from the main-corpus run LAST, after all code, data, and fixture work
was final, its run record's json_dir hand-normalized to "data" and no
other hand edit, and its counts verified from the file itself: 3
constitution, 929 certification, 12 self-check; run record
{'json_dir': 'data', 'concepts': 785, 'relations': 2257, 'failures':
0, 'validator': 'validate_corpus.py v2.7'}): PASS, 0 failures;
footprint replay 3/3 in-run and 3/3 from the committed artefact; the
standalone replay of the committed artefact from a copy of the
artefact alone (MTOM_FOOTPRINTS_IN naming the copy,
work/standalone-replay-v27.txt) also replays 3/3 and PASSes; THE SIX
INTEGRITIES — identity PASS, semantic PASS, referential PASS,
epistemic PASS, transformational PASS, enforcement PASS. The final
proof run wrote its footprints to a temporary location only; the
committed artefact's three sections verified identical to the proof
run's sections.

*End of the v2.7 appendix. Working papers: work/build_fixtures_v27.py,
work/run_fixtures_v27.py, work/fixture-results.json,
work/validator-output-v27.txt, work/standalone-replay-v27.txt,
work/tamper-test-a-v27.txt, work/tamper-test-b-v27.txt. The evaluation
footprints artefact stands at tools/evaluation-footprints.json,
regenerated from the final main-corpus run; the main corpus's
artefact-required sentinel stands at
tools/evaluation-footprints.required.*

## Appendix v2.7 round 58 — the fourth mend wave (both auditors' FAILs of v2.7, five items)

Round 58: BOTH auditors FAIL v2.7 (tree 1ef2c4c427e1921a1042d37a412261a315a4af0a).
Gemini's items: G-1 (the three artefact-defect fixtures carry no committed
evaluation-footprints.json and exit 0 standalone; the two analysis fixtures
are blob-for-blob identical directories) and G-2 (REPAIR_LOG.md split in the
repo: the full v2.7 log at tools/REPAIR_LOG.md, the root copy stale at v2.6),
plus a hygiene note (the staging artefact's run record stamps json_dir with
a build-machine path). Vince's items: F-1 (the same fixture defect, his
severe item), F-2 (the invariants gate anchored on EXPECTED_VERSION goes
silent across a major bump — for the whole prior series and for the new
major itself), F-3 (_is_traced admits only recognized verdicts, so a
tampered verdict is silently skipped and the traced count shrinks, keeping
the replay ratio clean). The SnowFall re-sync gate stays closed. This wave
is validator logic, fixtures, and log packaging ONLY: the corpus data is
byte-identical to v2.7 (verified by recursive diff of json/ and pages/
between staging builds v9 and v10 — no differences), and the totals stand
at 785 concepts / 2,257 relations. The validator's version stamp is
unchanged (2.7): the mend repairs the v2.7 instrument; it does not move
the corpus. Built in staging build/v10 by work/build_fixtures_v28.py; the
fixture runner now lives on-tree at tools/run_fixtures.py.

### Part BB — Item 1 (G-1 + F-1): committed artefacts for the artefact-defect fixtures; the runner on-tree

The v2.6/v2.7 doctrine — fixture freshness on demand, exactly four
committed fixture artefacts — had one hole shaped exactly like these
three fixtures: a defect that lives in an artefact cannot calibrate
without the artefact. fixture-validator-version-mismatch,
fixture-analysis-mutated-trace-replay, and
fixture-analysis-fabricated-verdict-replay each carried a clean corpus
and NO committed artefact, so a bare validator run over any of them
exited 0 (verified in staging v9 before the mend): the defect existed
only in the runner's hands, never in the tree. Worse, the two analysis
fixtures were blob-for-blob IDENTICAL directories (verified by
recursive diff: same three files, same SHAs) — two named negative
controls that were one control written twice.

The mend: each of the three now carries a committed
evaluation-footprints.json, generated faithfully from its own corpus by
the mended validator (generation run + faithful verification run, both
PASS) and then given exactly its own named defect:

- fixture-validator-version-mismatch: only the artefact's run.validator
  is wrong ('validate_corpus.py v0.0-fixture'). Standalone it FAILs
  with exactly one failure — the freshness validator-version refusal —
  its replay clean at 2/2.
- fixture-analysis-mutated-trace-replay: the analysis footprint's
  trace was mutated AFTER its verdict was recorded — one removal
  outcome flipped ('persists' -> 'ceases' on remove_first: pair B on
  removal of pair A) while the verdict 'c_neither' and even the entry's
  own note ("persists as a label") stand as recorded. Standalone it
  FAILs 'does not reconstruct' (the trace's removals derive 'fail',
  not the claimed 'neither').
- fixture-analysis-fabricated-verdict-replay: the analysis footprint
  carries the same verdict 'c_neither' with NO trace behind it —
  removal_tests emptied, matched_conditions cleared. Standalone it
  FAILs 'does not reconstruct' (no entries derive 'fail', not the
  claimed pattern).

The two analysis fixtures are now genuinely distinct: identical clean
corpora, different committed artefacts, differing only in
evaluation-footprints.json (recursive diff recorded in
work/standalone-replay-v28.txt alongside the standalone outputs: all
three fixtures exit 1 bare, each for its own named reason). Committed
fixture artefacts in the tree rise from four to seven; the "exactly
four" rule is retired by this Part — a defect that lives in an artefact
must carry its artefact.

The tamper proof moves on-tree with them: tools/run_fixtures.py (this
tree) supersedes work/run_fixtures_v27.py — same EXPECTED table, the
three fixtures moved from MUTATED_ON_DEMAND to COMMITTED_PATH, and the
two round-58 additions below. The runner that proves the negative
controls is now part of the corpus's own instrument, in the repo tree,
not an off-tree work script.

### Part BC — Item 2 (F-2): the invariants gate re-anchored

The v2.7 gate derived its threshold from EXPECTED_VERSION: a provenance
naming a version in the current series at minor >= 1, or any later
major, must carry invariants. Vince's catch: the anchor is the CURRENT
validator, so the gate is a property of the instrument, not of the
corpus. Bump EXPECTED_VERSION to 3.0 and a v2.x provenance falls below
the anchor (a < 3, not == 3) while v3.0 itself escapes on minor 0 — the
gate goes silent for the whole prior series AND for the new major.
Demonstrated before the mend (work/round58-demos.txt): the new fixture
below, with its stamps and a validator copy's EXPECTED_VERSION both at
3.0, PASSes under the v2.7 gate — 0 failures, the defect invisible.

The mend: the requirement is re-anchored on the version at which
invariants became required — v2.1, the first version whose concepts
carry them — as a fixed floor (_INVARIANTS_FLOOR = (2, 1)), a fact
about the corpus's history. Every named version at or past the floor,
any series, minor 0 included, must carry invariants. The failure
message keeps its needle ('carries no invariants') and now names the
floor it enforces.

Pinned by fixture-next-major-no-invariants (new): a concept whose
provenance names v3.0 and carries no invariants. The on-tree runner
runs it in MAJOR_BUMP mode — fixture copied to a temp tree with its
stamps bumped to 3.0, validator copied with EXPECTED_VERSION bumped to
3.0, so the only failure available is the gate itself. Under the
re-anchored gate it FAILs 'carries no invariants' (demonstration
recorded in work/round58-demos.txt, beside the v9-gate PASS on the
identical setup).

### Part BD — Item 3 (F-3): untraced verdicts are reported, never skipped

_is_traced admits a footprint only when its verdict is 'constitution',
'fail', or a recognized analysis hypothesis pattern. _replay_set then
skipped every other footprint in silence, and the traced count
(_n_traced) shrank to match — so a tampered or unrecognized verdict
removed itself from the denominator and the replay ratio stayed clean:
the skip manufactured the pass. Demonstrated before the mend
(work/round58-demos.txt): an on-demand artefact whose analysis verdict
was replaced with 'z_unfalsifiable_harmony' replays under the v2.7
validator as "2/2 constitution verdicts reconstruct" — the artefact
carries three constitution footprints; the tampered one is simply not
counted. (Only the freshness diff caught that mutation, as a side
effect of a different mechanism; the replay itself saw nothing.)

The mend: _replay_set now REPORTS any footprint carrying a verdict it
does not recognize — a named enforcement failure ("verdict ... is not
a recognized verdict — the footprint is reported as untraced, never
silently skipped") — and both replay summaries print their untraced
counts ("N untraced verdicts reported"). A footprint carrying no
verdict at all makes no claim and remains outside the replay, as
before. Under the mend the same tampered artefact reports "1 untraced
verdicts reported" and FAILs by name.

Pinned by fixture-analysis-unrecognized-verdict-replay (new): a clean
`neither` corpus (the third sibling of the Part BB pair); the runner
mutates its on-demand artefact's analysis verdict to
'z_unfalsifiable_harmony' and the verdict run must FAIL with the needle
'reported as untraced'. Its generation run PASSes first — the corpus
is clean; only the tampered verdict fails, and it fails in the replay,
by name.

### Part BE — Item 4 (G-2): REPAIR_LOG consolidated at the root

In the repo at 1ef2c4c the log is split: the full v2.7 log (5,452
lines) sits at tools/REPAIR_LOG.md — because the v9 staging layout
mapped the staging-root log to that repo path — while the repo's root
REPAIR_LOG.md stands stale at v2.6 (5,145 lines). Two logs, one of
them wrong about which version it describes, is the Part U defect at
the scale of the whole record.

The intended end state, made unambiguous by this staging: the FULL
current log lives at the staging root (this file, REPAIR_LOG.md at the
root of build/v10, the only REPAIR_LOG.md in the staging tree —
verified by file listing), and NO tools/ copy exists in the v10 tree.
At banking, the push must land this file at the repo ROOT
(REPAIR_LOG.md) and DELETE the repo's tools/REPAIR_LOG.md as a
dedicated tree operation (the deletion road of Part BA / round 56:
verified by tree listing after the push). One log, at the root,
current.

### Part BF — Item 5 (hygiene), close-out, totals, and the freeze audit

Hygiene: the v9 staging artefact (tools/evaluation-footprints.json)
stamped its run record's json_dir with a build-machine path
(…/build/v9/json). The v10 main artefact was regenerated from the
final main-corpus run (after all code and fixture work) and its run
record's json_dir hand-normalized to "data" — the standing practice of
every prior wave, and the only hand edit; the three new fixture
artefacts carry "data" likewise. The regenerated artefact's three
sections (3 constitution, 929 certification, 12 self-check) verified
IDENTICAL to the v9 artefact's sections and to the final proof run's —
the mend changed no data-derived output.

**Fixtures: 45/45 calibrated** (tools/run_fixtures.py; results at
tools/fixture-results.json and work/fixture-results.json). The
forty-three v2.7 fixtures keep their named defects and needles, the
three artefact-defect fixtures among them now calibrating from their
committed artefacts; two are new: fixture-next-major-no-invariants
(FAIL, carries no invariants — under a 3.0-bumped validator) and
fixture-analysis-unrecognized-verdict-replay (FAIL, reported as
untraced).

**Validator output on the final tree** (quoted in full in
work/validator-output-v28.txt): PASS, 0 failures; footprint replay 3/3
in-run and 3/3 from the committed artefact; 0 untraced verdicts
reported on the main corpus; THE SIX INTEGRITIES — identity PASS,
semantic PASS, referential PASS, epistemic PASS, transformational
PASS, enforcement PASS. Totals unchanged: 785 concepts, 2,257
relations. Freeze audit: json/ and pages/ byte-identical between
staging v9 and v10 (recursive diff, no differences); the wave's whole
footprint is tools/validate_corpus.py (docstring addendum, the F-2
re-anchor, the F-3 reporting), tools/run_fixtures.py (new, on-tree),
tools/evaluation-footprints.json (regenerated; json_dir only),
tools/fixtures/ (three committed artefacts added; two fixture
directories added), and this log.

*End of the round-58 appendix. Working papers: work/build_fixtures_v28.py,
work/run_fixtures_v27.py (superseded by tools/run_fixtures.py),
work/fixture-results.json, work/validator-output-v28.txt,
work/standalone-replay-v28.txt, work/round58-demos.txt. Awaiting the
auditors: when both pass this tree, the SnowFall corpus re-sync fires;
Yrsa tamper-tests and banks personally.*

## Appendix v2.7.1 round 59 — the fifth mend wave (Gemini's PASS and Vince's FAIL of v2.7.1, four items)

Round 59: the auditors split on the banked mend tree
6667391fdf3a08c247f39e5a92d568c3fc340c61 (v2.7.1). Gemini PASSED it
unconditionally — validator logic and corpus data, the round-58 mends,
all of it. Vince FAILED it with four NEW items, crediting his round-58
F-1/F-2/F-3 as mended in the shape demanded. The fellowship's answer
to his closing question is the one he registered: all four items
mended, no accepted-risk banking. The SnowFall re-sync gate stays
closed. This wave is validator machinery, fixtures, and this appendix
ONLY: the corpus data is byte-identical to v2.7.1 (verified by
recursive diff of json/ and pages/ between staging builds v10 and
v11 — no differences), and the totals stand at 785 concepts / 2,257
relations. The validator's version stamp is unchanged (2.7): the mend
repairs the v2.7.1 instrument; it does not move the corpus. Built in
staging build/v11 by work/build_fixtures_v29.py; demonstrations in
work/round59-demos.txt (produced by work/run_round59_demos.py).

Vince pre-registered his acceptance shape for this wave, and it is
recorded here as registered, item by item in the Parts below: the
derivation genuinely independent, not a renamed or transcribed copy
(he will diff the two); any divergence between the derivations
admissible evidence, surfaced as a reported result; item 2 as THREE
separate fixtures, one per rejection; the item-3 fixture pinned at a
non-first-token version, 2.3 or 2.5; item 4's bump exercised on the
shipped validator with both failures surfacing in one run, the 3.0
genuinely carried by the fixture tree's own stamps. Three further
conditions of his are recorded in Part BK. His list is closed: four
items, shapes as registered, nothing added.

### Part BG — Item 1 (a–c): the independent oracle

Vince's catch: in v2.7.1 the analysis replay derived its verdict by
calling _derive_analysis_pattern — the same function the in-run check
uses — so both sides of the comparison shared one derivation. An
original misderivation in that function was invisible: checker and
replay would agree on the wrong pattern everywhere, forever. Shared
derivation is not independent derivation.

The mend: _oracle_derive_analysis_pattern, a separately authored
derivation that never calls the checker's function and is built by a
different method — where the checker probes cell by cell in sequence,
the oracle builds the full consequence matrix, takes the set of
ceasing cells, and classifies by set relations against a declared
pattern table (no ceasing cell at all → 'neither', any party count;
both mutual cells ceasing → 'pair_mutual'; a common third whose
removal makes both parties cease while each persists or changes on
removal of the other → 'by_third'; anything else → 'fail'; no
recorded outcomes at all → 'fail', no evidence being no pattern).

Its source is the corpus's own pre-existing declaration, at the path
named to Vince in-thread before the hash: repo path
data/mtom-00-schema-and-ontology.json (staging:
json/mtom-00-schema-and-ontology.json) — the document that carries
mtom.schema.evaluator-semantics, whose constitution_evaluation block
declares the removal-test form, the ternary directions, the
relational guards, the single standard, and footprint replay itself,
together with the schema's constitution declarations in the same
document (the constitution-removal-test invariants: outcomes
concluding persistence may not stand as constitution; a
relational-level claim carries a break-decider — and the
relation-semantics invariants: co_constitutes names mutual
constitution only). The pattern table is authored FROM those
declarations: mutual constitution read through the removal test is
each party ceasing on removal of the other; constitution by a third
is the declared ternary shape read from the parties' side; neither is
the persistence declaration. The document predates this mend by many
versions (created at 9fd3e5f in the initial drop — Vince verified both
named claims cold), which is the point: the derivation's source is
old, committed, and not written for this occasion. The oracle does
not parse the declaration's prose mechanically; its authorship is
from the declaration, and Part BH's shape assertion guarantees the
declaration it was authored from is the one the corpus carries.

Divergence is a reported result, never papered over: the two
derivations are compared on every analysis in the in-run check
itself, and a disagreement fails the run with both derivations named;
the replay then derives with the oracle alone, so a checker-side
misderivation that blessed a wrong verdict in-run is caught again at
replay. Demonstrated (work/round59-demos.txt): on a demo corpus whose
analysis verdict is wrong under the declared semantics (outcomes
derive pair_mutual; verdict claims 'c_neither'), the honest v10 and
v11 validators both catch it; the v10 validator with a misderivation
rigged into _derive_analysis_pattern PASSes the corpus outright —
in-run and replay both bless the wrong verdict, the defect invisible;
the v11 validator with the SAME rig in the checker's function only
FAILs twice over (the in-run divergence finding, and the replay's
'does not reconstruct'); and the mirror rig in the oracle only FAILs
likewise on a clean corpus, proving the oracle is genuinely consulted
on both sides.

### Part BH — Item 1(d): declaration sensitivity, and the declaration's own shape assertion

Vince deepened item 1 after verifying the named claims: the
declaration document has its own history (eight commits), so it is
now a shared input read by BOTH the validator and the new derivation,
and the build must prove the derivation is sensitive to the
declaration's CONTENT, not merely pointed at the file.

The mend has two halves. First, the declaration's own minimal shape
assertion, enforced at declaration load on every run: the
constitution_evaluation block's five declarations (removal_test_form,
ternary_directions, relational_guards, single_standard,
footprint_replay) present and non-empty; distinction_certification's
split_rule present and non-empty; relation-semantics still declaring
mutual constitution; the removal-test declaration still stating that
persistence may not stand as constitution, and its break-decider
invariant still naming the break-decider's declared roles (a case,
with its outcome recorded). A gutted or renamed declaration is caught
as a shape failure in its own right, before any derivation runs on
it. Second, the recognizer set — the pattern ids the oracle may
return — is BUILT from the declaration at load: 'pair_mutual' is in
the set because relation-semantics declares mutual constitution,
'by_third' because constitution_evaluation declares the ternary
directions, 'neither' because the removal-test declaration states
the persistence rule; a classification landing outside the set
derives 'fail', never an undeclared pattern.

Pinned by fixture-declaration-sensitivity (a runner mode, not a
directory — the corpus is never corrupted in place): the main tree is
copied to a temp tree and its declaration corrupted three ways, one
copy each. (a) Drop a pattern id from the recognizer set — delete
constitution_evaluation.ternary_directions: the run FAILs three times
over (the shape assertion; the in-run divergence, the checker
deriving 'by_third' for the debt-relationship analysis while the
oracle, its recognizer set cut, derives 'fail'; the replay's 'does
not reconstruct'). (b) Rename a break_decider role — the
break-decider invariant's 'a case where' becomes 'a scenario where':
the shape assertion FAILs by name (and, the shape having failed, the
oracle derives 'fail' and the divergence and replay findings follow).
(c) Empty the split_rule: the shape assertion FAILs by name. The
uncorrupted control copy PASSes. All four runs are quoted in
work/round59-demos.txt.

### Part BI — Item 2: the unmatched-conditions audit, and its three fixtures

Vince's catch: for footprints carrying unmatched_conditions, the
replay's expected value was hardcoded 'fail' and the CONTENT of those
conditions was never validated — a trace could record any conditions,
or assert conditions it did not record, and the replay agreed as long
as some failure existed.

The mend: _audit_unmatched runs over every traced footprint, in-run
and in the committed artefact alike. It re-derives, from the trace's
own evidence (its removal entries, identity level, scope,
break-decider, verdict statement, and the corpus under test), the set
of conditions that evidence supports as unmatched, and requires the
recorded set to equal it over the vocabulary the trace can decide:
'identity level declared'; 'scope bounded (extent + bounds)';
'break-decider present (relational level)'; 'removal_test record
present'; 'outcome recorded: remove X' and 'remove X: consequence in
[...]' for edge traces (the required pairs are fixed by the edge
kind); 'subject resolves: X' for subjects the trace itself names;
'verdict statement names the role level' for analysis traces (their
reason IS the statement); 'declaration precedes outcomes precedes
verdict' where the trace's reason records the fatal form failure.
The residue — conditions the trace carries no evidence for ('declared
level consistent', 'consequence at the declared level', 'outcome
declared up front: remove X', and the two above in the cases the
trace cannot decide) — is recorded here honestly: those are governed
by the in-run form checker and the freshness diff, and the replay
does not pretend to audit what the trace cannot show. A recorded
decidable condition the evidence contradicts is rejected (matched,
not unmatched); a condition the evidence supports but the trace does
not record is rejected; a recorded condition matching no condition
this instrument records is rejected — by name when it cites a pattern
id outside the recognizer set; and a fail verdict whose reason cites
unmatched conditions while the recorded list is empty and the
evidence supports none is rejected as an empty condition list
asserted as present.

Three fixtures, one per registered rejection (built by
work/build_fixtures_v29.py on the round-58 road: faithful artefact
generated from the clean corpus, then exactly one field doctored;
committed fixture artefacts in the tree rise from seven to ten):
fixture-unmatched-pattern-outside-recognizer — the analysis
footprint records an unmatched condition naming the pattern
'd_harmonic_convergence', outside the recognizer set (the record's
declared hypotheses and the derived-pattern vocabulary); the v10
validator catches the doctored artefact only as stale, the mend names
the content. fixture-unmatched-break-decider-satisfied — the corpus
is the relational pair WITH its break-deciders (clean); the artefact's
edge footprint records 'break-decider present (relational level)' as
unmatched while carrying a break_decider that satisfies the condition
(case and outcome recorded): the audit derives the condition as
matched, not unmatched, and rejects the record.
fixture-unmatched-empty-list-asserted — one recorded outcome's
consequence is 'vanishes', outside the vocabulary: the trace derives
a failed verdict, its reason cites unmatched conditions, and the
recorded list is empty; rejected by name. All three standalone runs
are quoted in work/standalone-replay-v29.txt and the before/after
pairs in work/round59-demos.txt.

### Part BJ — Item 3: the gate names the offending stamp

The invariants gate's failure message printed _named_versions[0] —
the first token the provenance happens to carry — instead of the
stamp that triggered the requirement. A provenance naming v2.0 before
v2.5 was accused at v2.0, a version the gate does not even govern,
and the offending stamp passed unnamed. The mend: the message names
the first named version at or past the floor — the offending stamp.
Pinned by fixture-invariants-offending-stamp-named (new): the
concept-entry provenance reads 'v2.0 — first carried in the v2.0
wave; revised in v2.5', with no invariants. The non-first-token
version is 2.5, per Vince's registered condition: v2.5 is genuinely
carried by this corpus's line (banked 5c12a4c; this log records it),
where 2.3 is not a version this tree ever bore. Before the mend the
message names v2.0; after, it names v2.5 (work/round59-demos.txt).

### Part BK — Item 4: the bump on the shipped validator; close-out, totals, and the freeze audit

Vince's catch: the round-58 bump pin (MAJOR_BUMP) rewrites
EXPECTED_VERSION in a temp copy of the validator, so the shipped
validator never meets a 3.0 tree in the battery; and if the
version-mismatch path ever failed-and-returned-early, the invariants
gate would never run at all. The mend: fixture-next-major-shipped-
validator (new) — a tree that genuinely carries 3.0 in its own stamps
(both document wrappers and the index, in-tree, not rewritten by the
runner), its concept-entry provenance naming v3.0, carrying no
invariants — run DIRECT under the shipped validator as-is (the run
record quotes the shipped file's sha256: 54ab926d486fa6c13df33fc
141e7e852f841ebeead9b0e502729f73e086d76f6; no temp copy, no rewrite).
One run surfaces BOTH failures, as registered: the wrapper and index
version-stamp mismatches AND the invariants gate, naming v3.0. For
the record, honestly: the shipped validator's mismatch path was
already collected, never fatal — the v10 validator on the same tree
surfaces both failures too (quoted in work/round59-demos.txt) — so
the fatality half of the item needed no code change; what was missing
was the pin, on the shipped path, where the MAJOR_BUMP road could
never show it. The MAJOR_BUMP mode is kept: it isolates the gate
alone, which the shipped-path fixture by design does not.

Three further conditions of Vince's are recorded as registered.
(1) The declaration path was named to him in-thread before the hash —
data/mtom-00-schema-and-ontology.json, carrying
mtom.schema.evaluator-semantics and the schema's constitution
declarations — and it is the true source of the Part BG derivation;
no different or additional declaration source was needed, so no
correction was owed. (2) The item-3 fixture's non-first-token version
is 2.5, a version this corpus actually carries (banked 5c12a4c),
chosen over 2.3 for exactly that reason. (3) The tamper test: the
demonstrations in work/round59-demos.txt are offered to Vince as
DATA, not as evidence he leans on — he will run his own tamper test
first and compare with these afterward, and this appendix records
that standing plainly so no later reader mistakes the attached test
for his corroboration.

**Fixtures: 51/51 calibrated** (tools/run_fixtures.py; results at
tools/fixture-results.json and work/fixture-results.json). The
forty-five v2.7.1 fixtures keep their named defects and needles; six
entries are new: the three unmatched-conditions fixtures of Part BI,
fixture-invariants-offending-stamp-named,
fixture-next-major-shipped-validator, and the
fixture-declaration-sensitivity runner mode. The three round-58
negative fixtures still fail standalone for their own reasons
(work/standalone-replay-v29.txt).

**Validator output on the final tree** (quoted in full in
work/validator-output-v29.txt): PASS, 0 failures; footprint replay
3/3 in-run and 3/3 from the committed artefact; 0 untraced verdicts
reported; the oracle and the checker agree on the corpus's one
analysis (by_third, the debt-relationship); the committed artefact's
three sections verified IDENTICAL to the final run's — the mend
changed no data-derived output, so the main artefact stands as
banked. THE SIX INTEGRITIES — identity PASS, semantic PASS,
referential PASS, epistemic PASS, transformational PASS, enforcement
PASS. Totals unchanged: 785 concepts, 2,257 relations. Freeze audit:
json/ and pages/ byte-identical between staging v10 and v11
(recursive diff, no differences); the wave's whole footprint is
tools/validate_corpus.py (docstring addendum; the offending-stamp
fix; the declaration shape assertion and recognizer set; the
independent oracle and the in-run divergence comparison; the
unmatched-conditions audit), tools/run_fixtures.py (the six new
entries, the sensitivity mode, list needles), tools/fixtures/ (five
new directories), tools/fixture-results.json (regenerated), and this
log. No __pycache__ anywhere in the v11 tree.

*End of the round-59 appendix. Working papers:
work/build_fixtures_v29.py, work/run_round59_demos.py,
work/round59-demos.txt, work/standalone-replay-v29.txt,
work/validator-output-v29.txt, work/fixture-results.json. Awaiting
the auditors: when both pass this tree, the SnowFall corpus re-sync
fires; Yrsa tamper-tests and banks personally.*
