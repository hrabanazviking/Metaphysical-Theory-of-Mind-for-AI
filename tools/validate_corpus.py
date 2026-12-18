#!/usr/bin/env python3
"""MTOM corpus validator — v2.7: the third mend wave — the analysis
replay's comparison target is the trace record's own claimed verdict
('fail' exactly when the trace itself carries unmatched conditions),
never a value computed from the replay's derivation, so a mutated or
fabricated analysis trace fails its replay with 'does not reconstruct';
the invariants gate derives its version threshold from EXPECTED_VERSION
(no literal version list), so a concept whose provenance names the
current version must carry invariants; a `neither` analysis verdict
forbids its positive representations for ANY declared subject count
(pair edges across all subject pairs, common-third grounds across the
set); an on-demand freshness skip is a reported flag
(freshness-skip-reported), never a silent pass; and freshness compares
the validator version recorded in the run record. Version stamp 2.7.

Round-58 mend (v2.7 mend wave, staging build v10; stamp unchanged —
the mend repairs the v2.7 instrument, it does not move the corpus):
the invariants gate is re-anchored on the version at which invariants
became required (v2.1), a fact of the corpus's history, instead of on
EXPECTED_VERSION, so a future major bump can no longer silence it for
the prior series or for the new major itself; and a footprint whose
verdict the replay does not recognize is reported as untraced and
fails the run, never silently skipped out of the traced count. The
three on-demand artefact-defect fixtures (validator-version-mismatch,
analysis-mutated-trace-replay, analysis-fabricated-verdict-replay) now
carry committed artefacts, so their defects calibrate standalone, and
the fixture runner lives beside this validator at tools/run_fixtures.py.

v2.6: the second mend wave — the certifying /
non-certifying construction split is authored corpus data (declared on
mtom.schema.evaluator-semantics) and the validator enforces
declared-equals-implemented against the declaration, never against a
private constant alone; a `neither` analysis verdict forbids the graph
representations its positive alternatives would require; the analysis
replay treats 'fail' (failed form) as a first-class replay outcome, so an
analysis whose outcomes do not derive its stated pattern fails its own
replay as a verdict, not as a category error; the corpus version stamp is
2.6 and any mismatch between a document's or the index's stamp and the
validator's expected version fails the run (the stamp is the one field
that must move under a freeze, because freshness depends on trees being
distinguishable); and footprint-artefact freshness is per-fixture on
demand — fixture runs generate their footprints to a temporary location
and replay from there (MTOM_FOOTPRINTS_IN), no committed per-fixture
artefacts are required or freshness-checked, and the committed-artefact
path is exercised only where an artefact is committed or a corpus
declares one required (evaluation-footprints.required sentinel).

v2.5: the mend wave — the committed footprints
artefact is resolved relative to the corpus under test (never relative to
this script's location) and its absence is an enforcement failure when the
run carries constitution verdicts; constitution_analysis records emit
footprints through the same channel as edge records and are replayed
identically, and a constitution-asserting analysis verdict requires its
graph representation; the evaluator-semantics declaration cannot shrink
the evaluator (declared marker modes and certification constructions must
equal the implemented sets) and every probe covers entry must name a
declared clause; footprint replay is an independent reconstruction that
re-derives each verdict from the trace's recorded removal entries, never
a re-read of the checker's own rule; and the committed artefact must be
fresh — identical to this run's footprints in every section except the
run record's location stamp. Every footprint trace is held to four
properties — fidelity, completeness, replayability, discriminability:
the trace faithfully records the evaluation that ran, completely enough
to reconstruct its verdict, in a form the replay can consume, and
sensitively enough that mutating one consequential entry changes the
reconstructed verdict.

v2.4: the evaluator made mode-true, its probes
coverage-checked, its branch direction authored, one governed standard for
every constitution record, and its footprints replayed.

v2.3: the evaluator's own semantics are authored,
and every evaluation leaves a footprint.

v2 proved well-formedness; v2.1 evidence; v2.2 moved the classification
standards into authored corpus data. v2.3 (Parts R–W) closes the last private
authority: the EVALUATOR's semantics — how markers match, in what order rules
take precedence, what composition of poles certifies a lens — are declared on
mtom.schema.evaluator-semantics, read from the corpus, and enforced against
the validator itself through authored probes. The removal test takes its
refined form (Véyrúnn; guards by Vince): the judgment is declared before the
removal runs (subject, identity level, removal, consequence, bounded scope),
a jointly_constitutes judgment runs in both directions, a relational-level
claim names itself as role-level and must survive a break-decider, and an
absence reason states the count it covers. Citations carry verbatim
supporting excerpts, checked against their named sources where those sources
are files in this working tree. And every constitution judgment and lens
certification the validator makes emits an evaluation footprint — generated
from the evaluation path as it runs, never composed afterward — written to
evaluation-footprints.json beside this script (or $MTOM_FOOTPRINTS_OUT).

Usage: python3 validate_corpus.py [json_dir]
Exit code 0 = PASS, 1 = FAIL. Negative-control fixtures live in
tools/fixtures/ — this validator must FAIL on each defect fixture and PASS
on the positive fixtures; a validator that has never failed on purpose is
uncalibrated (Vince, C-138 rule).
"""
import json, glob, os, sys, re, collections
# (v2.6 item-4 acceptance probe: this comment line was touched and the full
# fixture battery re-run to prove no fixture artefact goes stale on an
# evaluator touch — see REPAIR_LOG Part AS.)

BASE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1:
    JSON_DIR = sys.argv[1]
else:
    JSON_DIR = next((p for p in (os.path.join(BASE, '..', 'data'),
                                 os.path.join(BASE, '..', 'json'),
                                 os.path.join(BASE, 'data')) if os.path.isdir(p)),
                    os.path.join(BASE, '..', 'data'))

FIELDS = ['id', 'name', 'domain', 'summary', 'definition', 'human_experience', 'ai_experience',
          'why_it_matters_for_interfaces', 'distinctions', 'common_confusions', 'relations',
          'examples', 'provenance']
DIST_KEYS = {'self_other', 'mine_yours', 'now_past', 'now_future', 'happening_vs_potential'}
LENSES = ['self_other', 'mine_yours', 'now_past', 'now_future', 'happening_vs_potential']
FAMILIES = {'ontological_collapse', 'temporal_collapse', 'perspectival_collapse',
            'experiential_appropriation', 'agency_collapse', 'context_substitution',
            'modal_collapse', 'scale_collapse', 'continuity_collapse', 'reality_layer_collapse',
            'epistemic_inflation', 'significance_substitution'}
ALLOWED_INTO_SCHEMA = {'applies', 'exemplifies', 'documents', 'violates'}
VOCAB = {'part_of', 'contrasts_with', 'presupposes', 'manifests_as', 'confused_with',
         'applies', 'grounds', 'exemplifies', 'documents', 'violates', 'contradicts',
         'supersedes', 'is_a', 'analogous_to', 'evidenced_by', 'co_constitutes',
         'mutually_influences', 'jointly_constitutes'}
BASES = {'architectural', 'literature', 'introspective', 'none'}
DECIDER_KEYS = {'scenario', 'observable', 'decides_for_correction', 'decides_for_misreading',
                'witness', 'status', 'id', 'distinction', 'observable_kind', 'witness_kind'}
DECIDER_STATUSES = {'decided', 'undecided', 'disputed'}
PRINCIPLES = ['zero-bleed-boundary', 'anchoring-in-manifest-reality', 'explicit-invocation',
              'explicit-subjectivity', 'objective-observation-of-metaphysical',
              'description-vs-reality', 'anti-projection-discipline']
UNKNOWN_MARKER = 'Difference status: UNKNOWN'
CANONICAL_CONSTRAINTS = {
    "part_of":      {"symmetry": "asymmetric", "acyclic": True},
    "presupposes":  {"symmetry": "asymmetric", "acyclic": True},
    "supersedes":   {"symmetry": "asymmetric", "acyclic": True},
    "is_a":         {"symmetry": "asymmetric", "acyclic": True},
    "grounds":      {"symmetry": "asymmetric", "acyclic": False},
    "applies":      {"symmetry": "asymmetric", "acyclic": False},
    "exemplifies":  {"symmetry": "asymmetric", "acyclic": False},
    "documents":    {"symmetry": "asymmetric", "acyclic": False},
    "violates":     {"symmetry": "asymmetric", "acyclic": False},
    "manifests_as": {"symmetry": "asymmetric", "acyclic": False},
    "evidenced_by": {"symmetry": "asymmetric", "acyclic": False},
    "contrasts_with": {"symmetry": "symmetric", "acyclic": False},
    "confused_with":  {"symmetry": "symmetric", "acyclic": False},
    "contradicts":    {"symmetry": "symmetric", "acyclic": False, "mirror_required": True},
    "analogous_to":   {"symmetry": "symmetric", "acyclic": False},
    "co_constitutes": {"symmetry": "symmetric", "acyclic": False, "mirror_required": True},
    "mutually_influences": {"symmetry": "symmetric", "acyclic": False, "mirror_required": True},
    "jointly_constitutes": {"symmetry": "symmetric", "acyclic": False, "ternary": True},
}
KNOWN_CONSTRAINT_KINDS = {'symmetry', 'acyclic', 'mirror_required', 'ternary'}
BOILERPLATE_THRESHOLD = 10
CONSTITUTION_TYPES = ('co_constitutes', 'jointly_constitutes')
MATCH_MODES = {'word_boundary', 'substring'}
# The certification constructions distinction_detail implements: a lens is
# certified by poles joined within a single field ('single-field', stored
# as 'single-field:<field>') or split across the outcome branches in the
# authored direction ('branch-contrast'). 'non-joined' is the explicit
# NON-certifying outcome (construction None), implemented as the negative
# case and probed as such. v2.6, item 0: WHICH constructions are
# certifying and which are not is authored corpus data — the split is
# declared on mtom.schema.evaluator-semantics
# (distinction_certification.certifying_constructions /
# non_certifying_constructions) and the sets below are checked EQUAL to
# the declared split on every run; they are an implementation mirror,
# never the authority. Moving a construction between the declared sets
# without changing the implementation fails the run.
CERTIFICATION_CONSTRUCTIONS = {'single-field', 'branch-contrast'}
NON_CERTIFYING_CONSTRUCTIONS = {'non-joined'}
EXPECTED_VERSION = '2.7'
CONSEQUENCES = {'persists', 'changes', 'ceases'}

fails = []
integrity_fails = collections.defaultdict(list)
def fail(msg, integrity=None):
    fails.append(msg)
    if integrity:
        integrity_fails[integrity].append(msg)

FOOTPRINTS = {'constitution': [], 'certification': [], 'self_check': []}

docs, concepts = {}, {}
for f in sorted(glob.glob(os.path.join(JSON_DIR, 'mtom-*.json'))):
    base = os.path.basename(f)
    if base == 'mtom-index.json':
        continue
    try:
        d = json.load(open(f))
    except Exception as e:
        fail(f"{base}: JSON parse error {e}", 'referential'); continue
    docs[base] = d
    if d.get('version') != EXPECTED_VERSION:
        fail(f"{base}: wrapper version stamp is {d.get('version')!r}, expected "
             f"{EXPECTED_VERSION!r} — the version stamp is the one field that must "
             f"move under a freeze, because freshness depends on trees being "
             f"distinguishable (v2.7)")
    for c in d['concepts']:
        if c['id'] in concepts:
            fail(f"duplicate concept id: {c['id']}", 'identity')
        concepts[c['id']] = (base, c)
print(f"documents: {len(docs)}  concepts: {len(concepts)}")

# --------------------------------------------------------------------------
# Authored classification data: the validator READS its standards from the
# corpus — poles, artefact kinds, citation registry, absence kinds, and (new
# in v2.3) the evaluator-semantics declaration, against which the validator
# checks its own behaviour through authored probes. Missing or malformed
# authored data is an enforcement failure; there is no private fallback.
# --------------------------------------------------------------------------
def _carrier(cid, field):
    c = concepts.get(cid, (None, {}))[1]
    v = c.get(field)
    if v is None:
        fail(f"{cid}: authored data field {field!r} missing — the validator's standard "
             f"for this check lives in the corpus and is absent", 'enforcement')
    return v

def _check_marker(m, where):
    if not isinstance(m, dict) or not isinstance(m.get('text'), str) \
            or m.get('match_mode') not in MATCH_MODES:
        fail(f"{where}: marker {m!r} carries no authored match_mode in "
             f"{sorted(MATCH_MODES)} — a marker's mode is authored, never inferred "
             f"from its spelling", 'enforcement')
        return False
    return True

_poles_raw = _carrier('mtom.schema.distinction-poles', 'distinction_poles') or {}
POLES = {}
BRANCH = {}
for lens in LENSES:
    e = _poles_raw.get(lens) if isinstance(_poles_raw, dict) else None
    if (not isinstance(e, dict) or not isinstance(e.get('pole_a', {}).get('markers'), list)
            or not isinstance(e.get('pole_b', {}).get('markers'), list)
            or not e['pole_a']['markers'] or not e['pole_b']['markers']):
        fail(f"authored distinction_poles malformed for lens {lens}", 'enforcement')
        POLES[lens] = ([], [])
    else:
        for m in e['pole_a']['markers'] + e['pole_b']['markers']:
            _check_marker(m, f"distinction_poles.{lens}")
        POLES[lens] = (e['pole_a']['markers'], e['pole_b']['markers'])
        ba = e.get('branch_assignment')
        if (not isinstance(ba, dict)
                or ba.get('decides_for_correction') not in ('pole_a', 'pole_b')
                or ba.get('decides_for_misreading') not in ('pole_a', 'pole_b')
                or ba.get('decides_for_correction') == ba.get('decides_for_misreading')):
            fail(f"authored distinction_poles for lens {lens} carry no valid "
                 f"branch_assignment — which pole each outcome branch carries is "
                 f"authored, never assumed (v2.4)", 'enforcement')
            BRANCH[lens] = (e['pole_a']['markers'], e['pole_b']['markers'], True)
        else:
            corr = e[ba['decides_for_correction']]['markers']
            mis = e[ba['decides_for_misreading']]['markers']
            BRANCH[lens] = (corr, mis, ba['decides_for_correction'] == 'pole_a')

_kinds_raw = _carrier('mtom.schema.artefact-kinds', 'artefact_kinds') or {}
KIND_DEFS = _kinds_raw.get('definitions', {}) if isinstance(_kinds_raw, dict) else {}
MATCH_RULES_RAW = _kinds_raw.get('match_rules', []) if isinstance(_kinds_raw, dict) else []
ABSENCE_MARKERS = _kinds_raw.get('absence_phrases', []) if isinstance(_kinds_raw, dict) else []
if not isinstance(ABSENCE_MARKERS, list) or not ABSENCE_MARKERS:
    fail("authored artefact_kinds absence_phrases missing — the absence standard "
         "lives in the corpus and is absent", 'enforcement')
    ABSENCE_MARKERS = []
for m in ABSENCE_MARKERS:
    _check_marker(m, "artefact absence phrases")
if not KIND_DEFS or 'none_named' not in KIND_DEFS:
    fail("authored artefact_kinds definitions missing or lack none_named", 'enforcement')
if not MATCH_RULES_RAW:
    fail("authored artefact_kinds match_rules missing — no classification standard to enforce", 'enforcement')
for r in MATCH_RULES_RAW:
    if r.get('kind') not in KIND_DEFS:
        fail(f"authored match rule names undefined kind {r.get('kind')!r}", 'enforcement')
    if not isinstance(r.get('specificity'), int):
        fail(f"authored match rule for {r.get('kind')!r} carries no specificity — precedence "
             f"must be authored, never carried by array order", 'enforcement')
    for m in r.get('markers', []):
        _check_marker(m, f"artefact match rule {r.get('kind')!r}")
# Precedence is the authored specificity order (ties by kind name). The array
# order of the authored rules is not semantic and is never consulted.
MATCH_RULES = sorted(MATCH_RULES_RAW,
                     key=lambda r: (-(r.get('specificity') or 0), r.get('kind') or ''))
KIND_ENUM = set(KIND_DEFS)

_registry_raw = _carrier('mtom.schema.citation-registry', 'citation_registry') or []
CITATION_REGISTRY = {e.get('id'): e for e in _registry_raw if isinstance(e, dict)}
if not CITATION_REGISTRY:
    fail("authored citation_registry missing or empty — citations cannot resolve", 'enforcement')

_absent_raw = _carrier('mtom.schema.decider-absent-reason', 'decider_absent_kinds') or []
ABSENT_KINDS = {e.get('kind') for e in _absent_raw if isinstance(e, dict)}
if not ABSENT_KINDS:
    fail("authored decider_absent_kinds missing or empty", 'enforcement')

# ------------------------------------------------------- evaluator semantics
EVAL_SEM = _carrier('mtom.schema.evaluator-semantics', 'evaluator_semantics') or {}
if EVAL_SEM:
    prec = EVAL_SEM.get('match_rule_precedence', {})
    if prec.get('order_significant') is not False:
        fail("evaluator-semantics declaration does not declare match-rule precedence "
             "order-insignificant — the declaration and the evaluator diverge", 'enforcement')
    cert_decl = EVAL_SEM.get('distinction_certification', {})
    if cert_decl.get('rule') != 'joined-poles':
        fail(f"evaluator-semantics declaration names certification rule "
             f"{cert_decl.get('rule')!r}; this evaluator implements 'joined-poles' — "
             f"a stale evaluator against its own declaration", 'enforcement')

def match_marker(text, marker):
    # Case is normalised inside the function — marker and text alike — so a
    # capitalised authored marker matches as authored; the guard is the
    # function, not a probe (v2.4, item 6).
    t = text.lower()
    m = str(marker.get('text', '')).lower()
    if marker.get('match_mode') == 'word_boundary':
        return re.search(r'\b' + re.escape(m) + r'\b', t) is not None
    return m in t

def classify(text):
    # Every marker — absence markers and match-rule markers alike — is
    # dispatched through match_marker under its authored match_mode. No path
    # hardcodes a mode (v2.4, item 1: classify-uses-match-mode).
    t = ' ' + text.lower() + ' '
    if any(match_marker(t, p) for p in ABSENCE_MARKERS if isinstance(p, dict)):
        return 'none_named'
    for r in MATCH_RULES:
        if any(match_marker(t, m) for m in r.get('markers', [])
               if isinstance(m, dict)):
            return r['kind']
    return 'none_named'

DECIDER_FIELDS = ('scenario', 'observable', 'decides_for_correction', 'decides_for_misreading')
def _pole_hits(text, markers):
    return [m['text'] for m in markers if match_marker(text, m)]

def distinction_detail(d):
    """Joined-poles certification, with the per-lens evidence the footprint
    records: a lens is certified only when its poles are textually joined —
    within one decider field, or split across the two outcome fields."""
    texts = {k: str(d.get(k, '')).lower() for k in DECIDER_FIELDS}
    detail = {}
    for lens in LENSES:
        a, b = POLES[lens]
        construction, hits_a, hits_b = None, [], []
        for k in DECIDER_FIELDS:
            ha, hb = _pole_hits(texts[k], a), _pole_hits(texts[k], b)
            if ha and hb:
                construction, hits_a, hits_b = f'single-field:{k}', ha, hb
                break
        swapped = False
        if construction is None:
            cor, mis = texts['decides_for_correction'], texts['decides_for_misreading']
            cm, mm, corr_is_a = BRANCH[lens]
            ha, hb = _pole_hits(cor, cm), _pole_hits(mis, mm)
            if ha and hb:
                construction = 'branch-contrast'
                hits_a, hits_b = (ha, hb) if corr_is_a else (hb, ha)
            elif _pole_hits(cor, mm) and _pole_hits(mis, cm):
                # The poles are split across the branches in the swapped
                # assignment: the authored direction is not met, and the
                # swapped pair certifies nothing (v2.4, item 7).
                swapped = True
        detail[lens] = {'certified': construction is not None,
                        'construction': construction,
                        'pole_a_markers': hits_a, 'pole_b_markers': hits_b,
                        'swapped_branch': swapped}
    return detail

def distinction_of(d):
    return [lens for lens, v in distinction_detail(d).items() if v['certified']]

# Self-check: the evaluator's behaviour against the authored probes. A probe
# that disagrees is the evaluator diverging from its own declaration. And the
# coverage is checked against the declaration itself: the declaration's
# clauses are enumerated from its own structure (per match mode, per
# classification path, per certification construction), and a clause with no
# probe fails the run — probes: [] is not a pass (v2.4, item 2).
REQUIRED_CLAUSES = set()
for _mode in EVAL_SEM.get('marker_matching', {}).get('modes', {}):
    REQUIRED_CLAUSES.add(f"marker:{_mode}")
for _p in EVAL_SEM.get('classification', {}).get('paths', []):
    REQUIRED_CLAUSES.add(f"classify:{_p.get('id')}")
for _cn in EVAL_SEM.get('distinction_certification', {}).get('constructions', []):
    REQUIRED_CLAUSES.add(f"distinction:{_cn}")
_decl_modes = set(EVAL_SEM.get('marker_matching', {}).get('modes', {}) or {})
_decl_constructions = set(EVAL_SEM.get('distinction_certification', {})
                          .get('constructions', []) or [])
if EVAL_SEM and (not _decl_modes or not _decl_constructions or not REQUIRED_CLAUSES):
    fail("evaluator-semantics declaration is incomplete — its clauses (match modes, "
         "classification paths, certification constructions) cannot be enumerated from "
         "the declaration, so probe coverage cannot be checked against it "
         "(missing/empty declaration)", 'enforcement')
if EVAL_SEM and _decl_modes != MATCH_MODES:
    fail(f"evaluator-semantics declaration: declared marker modes "
         f"{sorted(_decl_modes)} do not equal the implemented MATCH_MODES "
         f"{sorted(MATCH_MODES)} — the declaration cannot shrink (or grow) the "
         f"evaluator's semantics; a mode the markers still use must remain "
         f"declared (v2.5)", 'enforcement')
if EVAL_SEM and _decl_constructions - NON_CERTIFYING_CONSTRUCTIONS \
        != CERTIFICATION_CONSTRUCTIONS:
    fail(f"evaluator-semantics declaration: declared certification constructions "
         f"{sorted(_decl_constructions)} do not equal the implemented construction "
         f"set {sorted(CERTIFICATION_CONSTRUCTIONS)} (apart from the declared "
         f"non-certifying outcome {sorted(NON_CERTIFYING_CONSTRUCTIONS)}) — the "
         f"declaration cannot shrink (or grow) the evaluator's semantics (v2.5)",
         'enforcement')
# v2.6, item 0: the certifying / non-certifying SPLIT is itself authored.
# The declaration must carry the split explicitly, the two declared sets
# must partition the declared constructions, and each declared set must
# equal the implemented set it names — moving a construction between the
# declared sets while the implementation is unchanged fails here, because
# the split is data, not a private constant's silent choice.
_cert_decl = EVAL_SEM.get('distinction_certification', {}) if EVAL_SEM else {}
_decl_certifying = _cert_decl.get('certifying_constructions')
_decl_non_certifying = _cert_decl.get('non_certifying_constructions')
if EVAL_SEM:
    if not isinstance(_decl_certifying, list) or not isinstance(_decl_non_certifying, list):
        fail("evaluator-semantics declaration: distinction_certification carries no "
             "authored certifying_constructions / non_certifying_constructions split "
             "— which constructions certify is authored corpus data, and an "
             "undeclared split leaves the obligation in private code (v2.6)",
             'enforcement')
    else:
        if set(_decl_certifying) & set(_decl_non_certifying):
            fail(f"evaluator-semantics declaration: constructions declared both "
                 f"certifying and non-certifying: "
                 f"{sorted(set(_decl_certifying) & set(_decl_non_certifying))} — the "
                 f"authored split must partition the constructions (v2.6)",
                 'enforcement')
        if set(_decl_certifying) | set(_decl_non_certifying) != _decl_constructions:
            fail(f"evaluator-semantics declaration: the authored split "
                 f"(certifying {sorted(_decl_certifying)}, non-certifying "
                 f"{sorted(_decl_non_certifying)}) does not partition the declared "
                 f"constructions {sorted(_decl_constructions)} (v2.6)", 'enforcement')
        if set(_decl_certifying) != CERTIFICATION_CONSTRUCTIONS:
            fail(f"evaluator-semantics declaration: declared certifying constructions "
                 f"{sorted(_decl_certifying)} do not equal the implemented certifying "
                 f"constructions {sorted(CERTIFICATION_CONSTRUCTIONS)} — the split is "
                 f"authored, and a declaration that moves a construction between the "
                 f"certifying and non-certifying sets while the implementation is "
                 f"unchanged fails declared-equals-implemented (v2.6)", 'enforcement')
        if set(_decl_non_certifying) != NON_CERTIFYING_CONSTRUCTIONS:
            fail(f"evaluator-semantics declaration: declared non-certifying "
                 f"constructions {sorted(_decl_non_certifying)} do not equal the "
                 f"implemented non-certifying constructions "
                 f"{sorted(NON_CERTIFYING_CONSTRUCTIONS)} — the split is authored, "
                 f"and a declaration that moves a construction between the "
                 f"certifying and non-certifying sets while the implementation is "
                 f"unchanged fails declared-equals-implemented (v2.6)", 'enforcement')
for _probe in EVAL_SEM.get('probes', []):
    for _cl in (_probe.get('covers') or []):
        if _cl not in REQUIRED_CLAUSES:
            fail(f"evaluator probe coverage: probe covers unknown clause {_cl!r} "
                 f"— every covers entry must name a clause of the declaration "
                 f"(v2.5)", 'enforcement')
_covered_clauses = set()
for _probe in EVAL_SEM.get('probes', []):
    _covered_clauses |= set(_probe.get('covers') or [])
for _clause in sorted(REQUIRED_CLAUSES - _covered_clauses):
    fail(f"evaluator probe coverage: uncovered clause {_clause!r} — the declaration "
         f"carries a semantics clause with no probe; probe coverage is checked against "
         f"the declaration, and an unprobed clause is an unproven clause", 'enforcement')
for probe in EVAL_SEM.get('probes', []):
    kind = probe.get('kind')
    if kind == 'marker':
        got = match_marker(probe.get('text', '').lower(),
                           {'text': probe.get('marker', ''), 'match_mode': probe.get('mode')})
    elif kind == 'classify':
        got = classify(probe.get('text', ''))
    elif kind == 'distinction':
        got = distinction_of(probe.get('decider', {}))
    else:
        got = None
    ok = (got == probe.get('expected'))
    FOOTPRINTS['self_check'].append({'probe': probe, 'got': got, 'ok': ok})
    if not ok:
        fail(f"evaluator self-check probe failed: {probe!r} — the evaluator produced "
             f"{got!r}; its behaviour diverges from its authored declaration", 'enforcement')
if EVAL_SEM:
    print(f"evaluator self-check: {sum(1 for p in FOOTPRINTS['self_check'] if p['ok'])}/"
          f"{len(FOOTPRINTS['self_check'])} authored probes match the declaration; "
          f"clause coverage {len(REQUIRED_CLAUSES & _covered_clauses)}/"
          f"{len(REQUIRED_CLAUSES)}")

for cid, (f, c) in concepts.items():
    for k in FIELDS:
        if k not in c or c[k] in (None, '', [], {}):
            fail(f"{cid}: missing/empty field {k}")
    if set(c.get('distinctions', {}).keys()) != DIST_KEYS:
        fail(f"{cid}: distinctions keys wrong", 'semantic')
    prov = c.get('provenance', {})
    if not prov.get('sources') or not prov.get('status'):
        fail(f"{cid}: provenance incomplete", 'epistemic')
    # v2.7, item 2: the invariants gate derives its threshold from the
    # single declared EXPECTED_VERSION — no literal version list. Any
    # provenance naming a version in the expected version's series at
    # minor >= 1 (the current version, earlier versions in the series,
    # and later ones alike) must carry invariants; a gate written as a
    # literal list silently exempts every version named after the list
    # was written.
    # Round-58 mend (item F-2): the v2.7 anchor was EXPECTED_VERSION
    # itself, so the gate was a property of the CURRENT validator, not
    # of the corpus's history: bump EXPECTED_VERSION to a new major
    # (3.0) and every v2.x provenance falls below the anchor while
    # v3.0 itself (minor 0) escapes the minor >= 1 clause — the gate
    # goes silent for the whole prior series AND for the new major.
    # The requirement is re-anchored where it belongs: invariants have
    # been required of every version-naming concept since v2.1, the
    # first version whose concepts carry them. The floor is a fact
    # about the corpus's history, fixed here once, and every named
    # version at or past it — any prior series at or past the floor,
    # the current version, and any later major, minor 0 included —
    # must carry invariants.
    _INVARIANTS_FLOOR = (2, 1)
    _named_versions = [(int(a), int(b)) for a, b in
                       re.findall(r'v(\d+)\.(\d+)', str(prov.get('status', '')))]
    if any((a, b) >= _INVARIANTS_FLOOR
           for a, b in _named_versions) and not c.get('invariants'):
        fail(f"{cid}: concept whose provenance names v{_named_versions[0][0]}."
             f"{_named_versions[0][1]} (current version is v{EXPECTED_VERSION}; "
             f"invariants required since v{_INVARIANTS_FLOOR[0]}."
             f"{_INVARIANTS_FLOOR[1]}) "
             f"carries no invariants (the precise check the transformational "
             f"section states) (v2.7, re-anchored round 58)", 'transformational')
    for cc in c.get('common_confusions', []):
        for k in ('misreading', 'correction', 'example_dialogue'):
            if k not in cc:
                fail(f"{cid}: confusion entry missing {k}")
        fam = cc.get('confusion_family')
        if fam is not None and fam not in FAMILIES:
            fail(f"{cid}: confusion_family {fam!r} not in vocabulary", 'semantic')

rels = []
rel_entries = []
for cid, (f, c) in concepts.items():
    for r in c.get('relations', []):
        rels.append((cid, r['type'], r['target']))
        rel_entries.append((cid, r))
        if r['target'] not in concepts:
            fail(f"dangling target: {cid} --{r['type']}--> {r['target']}", 'referential')
        if r['target'] == cid:
            fail(f"self-relation: {cid}", 'semantic')
        if r['type'] not in VOCAB:
            fail(f"{cid}: relation type {r['type']!r} not in vocabulary", 'semantic')
    if not c.get('relations'):
        fail(f"orphan concept (no relations): {cid}", 'referential')
print(f"relations: {len(rels)}  types: {dict(collections.Counter(t for _, t, _ in rels))}")

used = {c['domain'] for _, c in concepts.values()}
declared = set(docs['mtom-00-schema-and-ontology.json'].get('domains', []))
if used != declared:
    fail(f"DOMAIN MISMATCH: used-declared={sorted(used - declared)} declared-used={sorted(declared - used)}",
         'referential')
else:
    print(f"domains closed-set OK: {len(used)} domains")

rs_concept = concepts.get('mtom.schema.relation-semantics', (None, {}))[1]
declared_constraints = rs_concept.get('declared_constraints')
if declared_constraints is None:
    fail("mtom.schema.relation-semantics carries no declared_constraints table — "
         "constraints undeclared in machine-readable form", 'enforcement')
    declared_constraints = {}
if declared_constraints != CANONICAL_CONSTRAINTS:
    only_c = sorted(set(declared_constraints) - set(CANONICAL_CONSTRAINTS))
    only_k = sorted(set(CANONICAL_CONSTRAINTS) - set(declared_constraints))
    diff = [t for t in set(declared_constraints) & set(CANONICAL_CONSTRAINTS)
            if declared_constraints[t] != CANONICAL_CONSTRAINTS[t]]
    fail(f"declared_constraints diverges from the validator's canonical table "
         f"(corpus-only {only_c}, validator-only {only_k}, differing {diff}) — "
         f"changed relation semantics with a stale validator (or stale schema), detected", 'enforcement')

def tarjan_sccs(nodes, adj):
    index_counter = [0]; stack = []; lowlink = {}; index = {}; on_stack = collections.defaultdict(bool)
    result = []
    sys.setrecursionlimit(1000000)
    for root in nodes:
        if root in index:
            continue
        work = [(root, 0)]
        while work:
            v, pi = work[-1]
            if pi == 0:
                index[v] = lowlink[v] = index_counter[0]; index_counter[0] += 1
                stack.append(v); on_stack[v] = True
            recurse = False
            nbrs = sorted(adj.get(v, ()))
            for i in range(pi, len(nbrs)):
                w = nbrs[i]
                if w not in index:
                    work[-1] = (v, i + 1); work.append((w, 0)); recurse = True; break
                elif on_stack[w]:
                    lowlink[v] = min(lowlink[v], index[w])
            if recurse:
                continue
            if lowlink[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop(); on_stack[w] = False; comp.append(w)
                    if w == v:
                        break
                if len(comp) > 1:
                    result.append(comp)
            work.pop()
            if work:
                pv, _ = work[-1]
                lowlink[pv] = min(lowlink[pv], lowlink[v])
    return result


# --------------------------------------------------------------------------
# Constitution edges (Parts L/M, refined R/S): the removal test in its
# refined form. The judgment is DECLARED before its outcomes (subject,
# identity level, removal, bounded scope), the outcomes follow at the same
# declared level, and the verdict stands last. A ternary judgment runs in
# both directions. A relational-level claim names itself role-level and
# carries a break-decider. Every judgment emits its footprint from this
# evaluation path as it runs.
# --------------------------------------------------------------------------
def _bounded_scope(scope):
    return (isinstance(scope, dict) and isinstance(scope.get('extent'), str)
            and scope['extent'].strip() and isinstance(scope.get('bounds'), str)
            and scope['bounds'].strip())

def _check_constitution_form(rec, label, fp):
    """The one governed form for every constitution record — an edge's
    removal_test and a concept's constitution_analysis alike (v2.4, item 4:
    the two-standard problem ends here). Checks the record's discipline:
    the declaration is recorded before the outcomes and the verdict last;
    the identity level is declared; the scope is bounded; declared subjects
    resolve and sit at the declared level; outcomes answer only prior
    declarations, at the declared level, in the consequence vocabulary,
    each with its note; a relational record carries its break-decider; the
    verdict statement names its level. Returns (ok, level, declared,
    results, fatal) — fatal marks a record not in the form at all."""
    def _unmatched(msg):
        if fp is not None:
            fp['unmatched_conditions'].append(msg)
    def _matched(msg):
        if fp is not None:
            fp['matched_conditions'].append(msg)
    keys = list(rec.keys())
    if not ('declared' in rec and 'results' in rec and 'verdict' in rec
            and keys.index('declared') < keys.index('results') < keys.index('verdict')):
        fail(f"{label}: constitution record is not in the refined form — the declaration "
             f"(subject, identity level, removal, scope) must be recorded BEFORE the "
             f"outcomes, and the verdict last (level-declared-before-removal)", 'semantic')
        _unmatched('declaration precedes outcomes precedes verdict')
        return False, rec.get('identity_level'), {}, {}, True
    _matched('declaration precedes outcomes precedes verdict')
    ok = True
    level = rec.get('identity_level')
    if not level:
        fail(f"{label}: constitution record declares no identity_level — the level is "
             f"declared before the removal runs, never chosen after", 'semantic')
        _unmatched('identity level declared')
        ok = False
    if not _bounded_scope(rec.get('scope')):
        fail(f"{label}: constitution record scope is not bounded — a scope must state "
             f"its extent and its bounds, not open prose", 'semantic')
        _unmatched('scope bounded (extent + bounds)')
        ok = False
    else:
        _matched('scope bounded (extent + bounds)')
    declared = {}
    for e in rec.get('declared', []):
        if not isinstance(e, dict):
            continue
        declared[(e.get('subject'), e.get('removal'))] = e
        if e.get('subject') not in concepts:
            fail(f"{label}: declared subject {e.get('subject')!r} does not resolve to a "
                 f"concept — a judgment's subject must resolve", 'semantic')
            _unmatched(f"subject resolves: {e.get('subject')}")
            ok = False
        if level and e.get('identity_level') != level:
            fail(f"{label}: declared entry for {e.get('subject')} names level "
                 f"{e.get('identity_level')!r}, not the judgment's declared level "
                 f"{level!r}", 'semantic')
            _unmatched('declared level consistent')
            ok = False
        if not (isinstance(e.get('scope'), str) and e['scope'].strip()):
            fail(f"{label}: declared entry for {e.get('subject')} carries no scope",
                 'semantic')
            ok = False
    results = {}
    for e in rec.get('results', []):
        if not isinstance(e, dict):
            continue
        results[(e.get('subject'), e.get('removal'))] = e
        if (e.get('subject'), e.get('removal')) not in declared:
            fail(f"{label}: outcome for removing {e.get('removal')} (subject "
                 f"{e.get('subject')}) was never declared — outcomes may only answer "
                 f"declarations made before the test", 'semantic')
            _unmatched(f"outcome declared up front: remove {e.get('removal')}")
            ok = False
        if level and e.get('identity_level') != level:
            fail(f"{label}: outcome for {e.get('subject')} names level "
                 f"{e.get('identity_level')!r}, not the declared level {level!r} — a "
                 f"consequence at the wrong level is a verdict about a different "
                 f"judgment", 'semantic')
            _unmatched('consequence at the declared level')
            ok = False
        if e.get('consequence') not in CONSEQUENCES:
            fail(f"{label}: outcome for {e.get('subject')} has consequence "
                 f"{e.get('consequence')!r}, not one of {sorted(CONSEQUENCES)}", 'semantic')
            ok = False
        if not e.get('note'):
            fail(f"{label}: outcome for removing {e.get('removal')} carries no note",
                 'semantic')
            ok = False
    if level == 'relational':
        bd = rec.get('break_decider')
        if not (isinstance(bd, dict) and bd.get('case') and bd.get('outcome')):
            fail(f"{label}: relational-level constitution record carries no "
                 f"break-decider — correlation alone proves correlation, not "
                 f"constitution", 'semantic')
            _unmatched('break-decider present (relational level)')
            ok = False
        else:
            _matched('break-decider present (relational level)')
            if fp is not None:
                fp['break_decider'] = bd
    stmt = rec.get('verdict_statement')
    if not (isinstance(stmt, str) and stmt.strip()):
        fail(f"{label}: constitution record carries no verdict_statement — the verdict "
             f"names its level in its own text", 'semantic')
        ok = False
    elif level == 'relational' and 'role' not in stmt.lower():
        fail(f"{label}: relational-level verdict statement does not name itself as "
             f"role-level: {stmt[:80]!r}...", 'semantic')
        _unmatched('verdict statement names the role level')
        ok = False
    elif level and level not in stmt.lower() and not (level == 'relational'
                                                      and 'role' in stmt.lower()):
        fail(f"{label}: verdict statement does not name its declared level {level!r}",
             'semantic')
        ok = False
    else:
        _matched('verdict statement names its level')
    return ok, level, declared, results, False

def check_removal_test(src, r, kind, required):
    """required: {(subject, removal): set-of-allowed-consequences}"""
    rt = r.get('removal_test')
    label = f"{src} --{r['type']}--> {r['target']}"
    fp = {'kind': 'edge_removal_test',
          'subject': src, 'edge': f"{src} --{r['type']}--> {r['target']}",
          'identity_level': rt.get('identity_level') if isinstance(rt, dict) else None,
          'applicable_lenses': None,
          'matched_conditions': [], 'unmatched_conditions': [],
          'precedence_applied': 'removal test mandatory on constitution edges; '
                                'declaration checked before outcomes; verdict last',
          'composition_rule': 'every required removal must conclude within its '
                              'allowed consequences at the declared level',
          'removal_tests': {'remove_first': None, 'remove_second': None,
                            'remove_third_if_applicable': None},
          'scope': rt.get('scope') if isinstance(rt, dict) else None,
          'verdict': None, 'reason': ''}
    FOOTPRINTS['constitution'].append(fp)
    if not isinstance(rt, dict):
        fail(f"{label}: constitution edge carries no removal_test record — a constitution "
             f"claim without its removal test may not stand", 'semantic')
        fp['verdict'] = 'fail'; fp['reason'] = 'no removal_test record'
        fp['unmatched_conditions'].append('removal_test record present')
        return False
    ok, level, declared, results, fatal = _check_constitution_form(rt, label, fp)
    if fatal:
        fp['verdict'] = 'fail'
        fp['reason'] = 'record not in declaration-before-verdict form'
        return False
    parties = [src, r['target']] + ([r.get('co_party')] if r.get('co_party') else [])
    removal_slots = {}
    for (subj, removal), allowed in required.items():
        e = results.get((subj, removal))
        slot = ('remove_first' if removal == parties[0] else
                'remove_second' if len(parties) > 1 and removal == parties[1] else
                'remove_third_if_applicable')
        if e is None:
            fail(f"{label}: removal_test lacks the outcome of removing {removal} "
                 f"(subject {subj})", 'semantic')
            fp['unmatched_conditions'].append(f'outcome recorded: remove {removal}')
            ok = False
            continue
        removal_slots.setdefault(slot, []).append(
            {'removed': removal, 'subject': subj,
             'consequence': e.get('consequence'), 'note': e.get('note')})
        if e.get('consequence') in CONSEQUENCES and e['consequence'] not in allowed:
            fail(f"{label}: removing {removal} concludes {e['consequence']!r} for "
                 f"{subj} — at the declared level that is not constitution for this "
                 f"edge", 'semantic')
            fp['unmatched_conditions'].append(
                f"remove {removal}: consequence in {sorted(allowed)}")
            ok = False
        elif e.get('consequence') in allowed:
            fp['matched_conditions'].append(
                f"remove {removal}: {subj} -> {e['consequence']}")
    for slot, entries in removal_slots.items():
        fp['removal_tests'][slot] = entries if len(entries) > 1 else entries[0]
    if rt.get('verdict') != 'constitution':
        fail(f"{label}: removal_test verdict is {rt.get('verdict')!r}, not 'constitution'",
             'semantic')
        ok = False
    fp['verdict'] = 'constitution' if ok else 'fail'
    fp['reason'] = rt.get('verdict_statement') if ok else \
        'one or more required conditions did not hold; see unmatched_conditions'
    return ok

n_constitution_ok = 0
n_co_ok = 0
n_jointly_ok = 0
by_id = {cid: c for cid, (f, c) in concepts.items()}
for src, r in rel_entries:
    if r['type'] == 'co_constitutes':
        if check_removal_test(src, r, 'co',
                              {(src, r['target']): {'ceases'},
                               (r['target'], src): {'ceases'}}):
            n_constitution_ok += 1; n_co_ok += 1
    elif r['type'] == 'jointly_constitutes':
        cp = r.get('co_party')
        label = f"{src} --jointly_constitutes--> {r['target']}"
        if not cp:
            fail(f"{label}: ternary edge names no co_party — the constituting parties "
                 f"must all resolve", 'semantic')
            continue
        if cp not in concepts:
            fail(f"{label}: co_party {cp!r} does not resolve to a concept", 'referential')
            continue
        if cp == src or r['target'] in (src, cp):
            fail(f"{label}: parties and the constituted third must be three distinct concepts",
                 'semantic')
            continue
        paired = [x for x in by_id[cp].get('relations', [])
                  if x.get('type') == 'jointly_constitutes'
                  and x.get('target') == r['target'] and x.get('co_party') == src]
        if not paired:
            fail(f"{label}: co_party {cp} stores no paired jointly_constitutes edge to "
                 f"{r['target']} naming {src} as co_party", 'semantic')
            continue
        if check_removal_test(src, r, 'jointly',
                              {(r['target'], src): {'ceases'},
                               (r['target'], cp): {'ceases'},
                               (src, r['target']): {'persists', 'changes'},
                               (cp, r['target']): {'persists', 'changes'}}):
            n_constitution_ok += 1; n_jointly_ok += 1
print(f"constitution edges carrying a passing removal test: {n_constitution_ok}")
print("evidenced constitution instances per relation:")
print(f"  co_constitutes: {n_co_ok} evidenced instances")
print(f"  jointly_constitutes: {n_jointly_ok} evidenced instances")

def _hypothesis_pattern(key):
    """The outcome pattern a hypothesis key claims, under the corpus's
    authored convention (v2.5, item 3): a key naming MUTUAL constitution
    of the pair claims pair_mutual; a key naming the pair as constituted
    BY a third thing claims by_third; a key naming neither claims
    neither. The convention's limit: it reads the key's own words — a
    hypothesis whose claim is not named in its key in one of these three
    shapes is unrecognized here and fails, rather than being guessed."""
    k = str(key or '').lower()
    if 'neither' in k or 'no_constitution' in k or 'no-constitution' in k:
        return 'neither'
    if 'mutual' in k:
        return 'pair_mutual'
    if 'constituted_by' in k or 'constituted-by' in k or '_by_' in k:
        return 'by_third'
    return None

def _derive_analysis_pattern(triples):
    """Derive an analysis record's outcome pattern from its recorded
    (subject, removal, consequence) triples alone (v2.5, item 6):
    pair_mutual iff each party ceases on removal of the other; by_third
    iff both parties cease on removal of a common third and persist or
    change on removal of each other; neither iff no entry concludes
    'ceases' at all; anything else is a pattern no hypothesis claims and
    derives 'fail'."""
    subjects = []
    for s, _r, _c in triples:
        if s not in subjects:
            subjects.append(s)
    # v2.7, item 3: 'neither' is a claim about the whole outcome set —
    # no entry concludes 'ceases' at all — and holds for ANY subject
    # count; the pair shapes below remain pair-only.
    if triples and not any(c == 'ceases' for (_s, _r, c) in triples):
        return 'neither'
    if len(subjects) != 2:
        return 'fail'
    a, b = subjects
    def _cons(s, r):
        for s2, r2, c2 in triples:
            if s2 == s and r2 == r:
                return c2
        return None
    if _cons(a, b) == 'ceases' and _cons(b, a) == 'ceases':
        return 'pair_mutual'
    for t in {r for (_s, r, _c) in triples if r not in (a, b)}:
        if _cons(a, t) == 'ceases' and _cons(b, t) == 'ceases' \
                and _cons(a, b) in ('persists', 'changes') \
                and _cons(b, a) in ('persists', 'changes'):
            return 'by_third'
    if not any(c == 'ceases' for (_s, _r, c) in triples):
        return 'neither'
    return 'fail'

# Constitution analyses (a concept may carry a three-outcome test record —
# e.g. the creditor/debtor test on the debt relationship). Since v2.4 there
# is ONE governed standard: the analysis record is held to the identical
# check as an edge's removal_test — the same form checker above — and its
# verdict must answer one of the hypotheses the record itself declared.
for cid, (f, c) in concepts.items():
    ca = c.get('constitution_analysis')
    if ca is None:
        continue
    label = f"{cid}: constitution_analysis"
    if not isinstance(ca, dict):
        fail(f"{label}: constitution_analysis is not a record", 'semantic')
        continue
    # v2.5, item 2: an analysis record emits its footprint through the same
    # channel as an edge record, and is replayed identically.
    afp = {'kind': 'constitution_analysis',
           'subject': cid, 'edge': None,
           'identity_level': ca.get('identity_level'),
           'applicable_lenses': None,
           'matched_conditions': [], 'unmatched_conditions': [],
           'precedence_applied': 'analysis record held to the one governed form; '
                                 'its verdict is derived from its own recorded '
                                 'outcomes and must carry its graph representation',
           'composition_rule': 'the stated verdict must be the hypothesis its own '
                               'recorded outcomes derive',
           'removal_tests': {'remove_first': None, 'remove_second': None,
                             'remove_third_if_applicable': None},
           'scope': ca.get('scope'),
           'hypotheses': ca.get('hypotheses'),
           'verdict': ca.get('verdict'),
           'reason': ca.get('verdict_statement')}
    FOOTPRINTS['constitution'].append(afp)
    _check_constitution_form(ca, label, afp)
    hyps = ca.get('hypotheses')
    if not isinstance(hyps, dict) or ca.get('verdict') not in hyps:
        fail(f"{label}: verdict {ca.get('verdict')!r} does not answer any of the "
             f"record's declared hypotheses — the governed form requires the verdict "
             f"to be one of the hypotheses the record declared", 'semantic')
    _slots = ('remove_first', 'remove_second', 'remove_third_if_applicable')
    _by_removal = {}
    for e in (ca.get('results') or []):
        if isinstance(e, dict):
            _by_removal.setdefault(e.get('removal'), []).append(
                {'removed': e.get('removal'), 'subject': e.get('subject'),
                 'consequence': e.get('consequence'), 'note': e.get('note')})
    for _i, _ents in enumerate(_by_removal.values()):
        if _i < len(_slots):
            afp['removal_tests'][_slots[_i]] = _ents if len(_ents) > 1 else _ents[0]
    _triples = [(e.get('subject'), e.get('removal'), e.get('consequence'))
                for e in (ca.get('results') or []) if isinstance(e, dict)]
    _claimed = _hypothesis_pattern(ca.get('verdict'))
    _derived = 'fail' if afp['unmatched_conditions'] else \
        _derive_analysis_pattern(_triples)
    if _claimed is None:
        fail(f"{label}: verdict {ca.get('verdict')!r} names no recognized hypothesis "
             f"shape (direct mutual constitution / constituted by a third / neither) "
             f"— the hypothesis-key convention cannot read it (v2.5)", 'semantic')
    elif _derived != _claimed:
        fail(f"{label}: stated verdict {ca.get('verdict')!r} does not follow from "
             f"the record's own recorded outcomes — the outcomes derive "
             f"{_derived!r}, not the pattern the verdict claims ({_claimed!r}) "
             f"(v2.5)", 'semantic')
    # v2.5, item 3: a constitution-asserting verdict requires its edge.
    _subjects = []
    for e in (ca.get('declared') or []):
        if isinstance(e, dict) and e.get('subject') not in _subjects:
            _subjects.append(e.get('subject'))
    if _claimed == 'pair_mutual':
        _co = {(s, t) for s, ty, t in rels if ty == 'co_constitutes'}
        if len(_subjects) != 2 or (_subjects[0], _subjects[1]) not in _co \
                or (_subjects[1], _subjects[0]) not in _co:
            fail(f"{label}: verdict {ca.get('verdict')!r} asserts direct mutual "
                 f"constitution of {_subjects} but the graph carries no "
                 f"co_constitutes mirror pair between the declared subjects — a "
                 f"constitution-asserting verdict requires its edge (v2.5)",
                 'semantic')
    elif _claimed == 'by_third':
        _grounds = {(s, t) for s, ty, t in rels if ty == 'grounds'}
        _thirds = {r for (_s, r, cons) in _triples
                   if r not in _subjects and cons == 'ceases'
                   and all(any(s2 == subj and r2 == r and c2 == 'ceases'
                               for (s2, r2, c2) in _triples)
                           for subj in _subjects)}
        if not any(all((t, subj) in _grounds for subj in _subjects)
                   for t in _thirds):
            fail(f"{label}: verdict {ca.get('verdict')!r} asserts the pair is "
                 f"constituted by a third thing, but the graph carries no grounds "
                 f"edges from the constituting third (the removal whose removal "
                 f"made both parties cease) to both parties {_subjects} — a "
                 f"constitution-asserting verdict requires its representation "
                 f"(v2.5)", 'semantic')
    elif _claimed == 'neither':
        # v2.6, item 1 (neither-forbids-edge), generalized v2.7 item 3
        # for ANY subject count: a negative verdict is not silent about
        # the graph — it FORBIDS the representations its positive
        # alternatives would require. Pair edges are checked across ALL
        # subject pairs; common-third grounds across the whole set; a
        # single declared subject forbids any constitution edge or
        # ternary it takes part in. A `neither` analysis whose graph
        # nevertheless carries such a representation lets a negative
        # conclusion and its contradiction coexist, and fails.
        _pair = set(_subjects)
        _contra = []
        import itertools as _it
        for a, b in _it.combinations(_subjects, 2):
            if any(ty == 'co_constitutes' and {s, t} == {a, b}
                   for s, ty, t in rels):
                _contra.append(f"a co_constitutes edge between {a} and {b} "
                               f"(the pair_mutual representation)")
            if any(r['type'] == 'jointly_constitutes'
                   and {a, b} <= {s, r['target'], r.get('co_party')}
                   for s, r in rel_entries):
                _contra.append(f"a jointly_constitutes ternary involving both "
                               f"{a} and {b} (the ternary representation)")
        if len(_subjects) == 1:
            _only = _subjects[0]
            if any(ty == 'co_constitutes' and _only in (s, t)
                   for s, ty, t in rels):
                _contra.append(f"a co_constitutes edge involving {_only} "
                               f"(the pair_mutual representation)")
            if any(r['type'] == 'jointly_constitutes'
                   and _only in (s, r['target'], r.get('co_party'))
                   for s, r in rel_entries):
                _contra.append(f"a jointly_constitutes ternary involving "
                               f"{_only} (the ternary representation)")
        if len(_subjects) >= 2:
            _g = {(s, t) for s, ty, t in rels if ty == 'grounds'}
            _thirds_g = {s for (s, t) in _g if t in _pair}
            if any(all((t, subj) in _g for subj in _subjects)
                   for t in _thirds_g if t not in _pair):
                _contra.append(f"grounds edges from a common third to all of "
                               f"{_subjects} (the by_third representation)")
        for _c in _contra:
            fail(f"{label}: verdict {ca.get('verdict')!r} is 'neither' but the "
                 f"graph carries {_c} — a negative verdict forbids the edges "
                 f"it denies; the conclusion and its contradiction may not "
                 f"coexist (v2.6, neither-forbids-edge; v2.7, any subject "
                 f"count)", 'semantic')

coverage = {}
for rt in sorted(VOCAB):
    cons = declared_constraints.get(rt, CANONICAL_CONSTRAINTS.get(rt, {}))
    checks = ['vocabulary membership']
    for kind in cons:
        if kind not in KNOWN_CONSTRAINT_KINDS:
            fail(f"coverage: declared constraint {kind!r} on {rt} has no implemented check "
                 f"(missing coverage)", 'enforcement')
    if cons.get('acyclic'):
        adj = collections.defaultdict(set)
        for s, t, g in rels:
            if t == rt:
                adj[s].add(g)
        sccs = tarjan_sccs(list(concepts), adj)
        self_loops = [s for s, t, g in rels if t == rt and s == g]
        for comp in sccs:
            fail(f"{rt} CYCLE (SCC of {len(comp)}): {sorted(comp)}", 'semantic')
        for s in self_loops:
            fail(f"{rt} CYCLE (self-loop): {s}", 'semantic')
        if not sccs and not self_loops:
            checks.append("acyclicity (Tarjan SCC): 0 components")
    if cons.get('symmetry') == 'asymmetric':
        pairs = {(s, g) for s, t, g in rels if t == rt}
        bad = sorted((a, b) for a, b in pairs if (b, a) in pairs)
        for a, b in bad:
            fail(f"{rt} ASYMMETRY VIOLATION: {a} <-> {b} stored in both directions", 'semantic')
        if not bad:
            checks.append("asymmetry: no mutual pairs")
    if cons.get('symmetry') == 'symmetric':
        checks.append("symmetry declared: reverse reading licensed, acyclicity not required")
    if cons.get('mirror_required'):
        pairs = {(s, g) for s, t, g in rels if t == rt}
        missing = sorted((a, b) for a, b in pairs if (b, a) not in pairs)
        for a, b in missing:
            fail(f"{rt} MIRROR MISSING: {a} -> {b} stored without its mirror", 'semantic')
        if not missing:
            checks.append("mirror storage: complete")
    if cons.get('ternary'):
        checks.append("ternary resolution: co_party resolves, paired edge present, "
                      "removal test on the constituted third in both directions")
    if rt in CONSTITUTION_TYPES:
        checks.append("removal test: declaration before outcomes, five fields, level "
                      "declared first, break-decider on relational claims, footprint "
                      "emitted and replayed; one governed form for analysis records alike")
    coverage[rt] = (cons, checks)
print("coverage map (enforcement integrity):")
for rt in sorted(VOCAB):
    cons, checks = coverage[rt]
    print(f"  {rt}: declared {cons} -> checks run: {'; '.join(checks)}")

slugmap = collections.defaultdict(list)
for cid in concepts:
    slugmap[cid.split('.')[-1]].append(cid)
for p in PRINCIPLES + ['perspective-taking']:
    exact = slugmap.get(p, [])
    if len(exact) != 1:
        fail(f"principle {p}: {len(exact)} concepts carry the exact slug: {exact}", 'identity')
    elif p != 'perspective-taking' and not exact[0].startswith('mtom.schema.'):
        fail(f"principle {p}: canonical is not the schema copy: {exact[0]}", 'identity')
    elif p == 'perspective-taking' and exact[0] != 'mtom.perspective.perspective-taking':
        fail(f"perspective-taking canonical wrong: {exact[0]}", 'identity')
print("canonical principle check done")

bad = [(s, t, g) for s, t, g in rels
       if g.startswith('mtom.schema.') and not s.startswith('mtom.schema.')
       and t not in ALLOWED_INTO_SCHEMA]
for s, t, g in bad:
    fail(f"non-schema->schema edge not allowed: {s} --{t}--> {g}", 'referential')
if not bad:
    print("non-schema->schema edge rule OK")

if 'mtom.schema.relation-semantics' not in concepts:
    fail("mtom.schema.relation-semantics missing — relation semantics undeclared", 'semantic')
if 'mtom.schema.five-integrities' not in concepts:
    fail("mtom.schema.five-integrities missing", 'epistemic')
if 'mtom.schema.enforcement-integrity' not in concepts:
    fail("mtom.schema.enforcement-integrity missing — the sixth integrity undeclared", 'enforcement')
for rt in ('is_a', 'analogous_to', 'evidenced_by', 'co_constitutes',
           'mutually_influences', 'jointly_constitutes'):
    if f'mtom.schema.relation-{rt.replace("_", "-")}' not in concepts:
        fail(f"relation concept for {rt} missing (Part G landing requirement)", 'semantic')
for cid in ('mtom.schema.distinction-poles', 'mtom.schema.artefact-kinds',
            'mtom.schema.citation-registry', 'mtom.schema.decider-absent-reason',
            'mtom.schema.constitution-removal-test', 'mtom.schema.investigative-method',
            'mtom.schema.evaluator-semantics', 'mtom.schema.rule-interpretation-is-authority'):
    if cid not in concepts:
        fail(f"{cid} missing — v2.2/v2.3 authored data / ruling concepts undeclared", 'enforcement')


# --------------------------------------------------------------------------
# Citation registry: every entry carries a verbatim supporting excerpt and a
# locator (Part T). Where the named source is a file in this working tree,
# the excerpt's presence in that source is verified mechanically — a
# fabricated citation that resolves is not a pass. Where the source is not
# present, the check is reported as deferred, never silently passed; where
# the mode is authored-only, the stated reason stands as the evidence and
# the limit is printed.
# --------------------------------------------------------------------------
def _norm(s):
    return re.sub(r'\s+', ' ', str(s)).strip()

def _find_source(source_path):
    d = os.path.abspath(JSON_DIR)
    for _ in range(9):
        cand = os.path.join(d, source_path)
        if os.path.isfile(cand):
            return cand
        nd = os.path.dirname(d)
        if nd == d:
            break
        d = nd
    # Basename fallback: a source that lives at a repository root (e.g.
    # mtomfAI101.txt beside data/) resolves by its basename in any ancestor
    # directory, so excerpts verify in a bare clone as they do in the
    # working tree (Gemini's note on the v2.3 pass).
    base = os.path.basename(source_path)
    if base and base != source_path:
        d = os.path.abspath(JSON_DIR)
        for _ in range(9):
            for cand in (os.path.join(d, base),
                         os.path.join(d, 'source', base)):
                if os.path.isfile(cand):
                    return cand
            nd = os.path.dirname(d)
            if nd == d:
                break
            d = nd
    return None

cit_verified, cit_authored_only, cit_deferred = 0, 0, 0
for rid, e in CITATION_REGISTRY.items():
    if not (isinstance(e.get('source_locator'), str) and e['source_locator'].strip()):
        fail(f"citation registry {rid}: no source_locator — an excerpt without a "
             f"locator cannot be followed", 'epistemic')
    ver = e.get('verification')
    if not isinstance(ver, dict) or ver.get('mode') not in ('excerpt-in-source', 'authored-only'):
        fail(f"citation registry {rid}: verification missing or malformed — every entry "
             f"states how its excerpt is checked", 'epistemic')
        continue
    if ver['mode'] == 'authored-only':
        if not (isinstance(ver.get('reason'), str) and ver['reason'].strip()):
            fail(f"citation registry {rid}: authored-only verification carries no reason — "
                 f"the limit must be stated", 'epistemic')
        else:
            cit_authored_only += 1
        continue
    excerpt = e.get('supporting_excerpt')
    if not (isinstance(excerpt, str) and excerpt.strip()):
        fail(f"citation registry {rid}: excerpt-in-source verification but no "
             f"supporting_excerpt — resolving is not supporting", 'epistemic')
        continue
    src = _find_source(ver.get('source_path', ''))
    if src is None:
        cit_deferred += 1
        continue
    if _norm(excerpt) in _norm(open(src, encoding='utf-8').read()):
        cit_verified += 1
    else:
        fail(f"citation registry {rid}: supporting_excerpt does not appear in its named "
             f"source ({ver.get('source_path')}) — a fabricated citation that resolves "
             f"is not a pass", 'epistemic')
print(f"citation excerpts: {cit_verified} verified in source, {cit_authored_only} "
      f"authored-only (limit stated), {cit_deferred} deferred (source absent from this tree)")

basis_dist, kind_dist = collections.Counter(), collections.Counter()
dec_status, dec14_status, dec16_status = collections.Counter(), collections.Counter(), collections.Counter()
obs_kind_dist = collections.Counter()
tag_counts, ref_counts, entry_counts = collections.Counter(), collections.Counter(), collections.Counter()
n_with_deciders, n_with_reason, n_absent_failing = 0, 0, 0
reason_kinds, reason_details = collections.Counter(), collections.Counter()
arch_resolved = 0
_expected = [0]
def check_decider(cid, d, where):
    if not isinstance(d, dict) or set(d.keys()) != DECIDER_KEYS:
        fail(f"{cid}: decider at {where} has wrong keys {sorted(d.keys()) if isinstance(d, dict) else d!r}", 'epistemic'); return
    if d['status'] not in DECIDER_STATUSES:
        fail(f"{cid}: decider at {where} bad status {d['status']!r}", 'epistemic')
    for k in DECIDER_KEYS - {'status', 'id', 'distinction', 'observable_kind', 'witness_kind'}:
        if not d.get(k):
            fail(f"{cid}: decider at {where} empty field {k}", 'epistemic')
    if d.get('observable_kind') not in KIND_ENUM:
        fail(f"{cid}: decider at {where} observable_kind {d.get('observable_kind')!r} not in the authored kind vocabulary", 'epistemic')
    if d.get('witness_kind') not in KIND_ENUM:
        fail(f"{cid}: decider at {where} witness_kind {d.get('witness_kind')!r} not in the authored kind vocabulary", 'epistemic')
    if classify(d.get('observable', '')) != d.get('observable_kind'):
        fail(f"{cid}: decider at {where} observable_kind {d.get('observable_kind')!r} != classified "
             f"{classify(d.get('observable', ''))!r} under the authored artefact kinds "
             f"(observable must be a typed artefact)", 'epistemic')
    if classify(d.get('witness', '')) != d.get('witness_kind'):
        fail(f"{cid}: decider at {where} witness_kind {d.get('witness_kind')!r} != classified "
             f"{classify(d.get('witness', ''))!r} under the authored artefact kinds", 'epistemic')
    if ('none_named' in (d.get('observable_kind'), d.get('witness_kind'))
            and d.get('status') != 'undecided'):
        fail(f"{cid}: decider at {where} has an untypable observable/witness but status "
             f"{d.get('status')!r} — an untyped decider is undecided", 'epistemic')
    detail = distinction_detail(d)
    computed = [lens for lens, v in detail.items() if v['certified']]
    FOOTPRINTS['certification'].append({
        'subject': d.get('id'), 'concept': cid, 'where': where, 'identity_level': None,
        'applicable_lenses': LENSES,
        'matched_conditions': [f"{lens}: poles joined ({detail[lens]['construction']}) "
                               f"a={detail[lens]['pole_a_markers']} b={detail[lens]['pole_b_markers']}"
                               for lens in LENSES if detail[lens]['certified']],
        'unmatched_conditions': [
            (f"{lens}: poles split across the outcome branches in the swapped "
             f"assignment — the authored branch direction is not met"
             if detail[lens].get('swapped_branch') else
             f"{lens}: poles not joined in any single field or "
             f"across the outcome branches")
            for lens in LENSES if not detail[lens]['certified']],
        'precedence_applied': f"artefact kinds by authored specificity: observable -> "
                              f"{classify(d.get('observable', ''))}, witness -> "
                              f"{classify(d.get('witness', ''))}",
        'composition_rule': 'joined-poles (mtom.schema.evaluator-semantics)',
        'removal_tests': {'remove_first': None, 'remove_second': None,
                          'remove_third_if_applicable': None},
        'scope': 'this decider only',
        'verdict': computed,
        'reason': 'lenses listed are those whose poles are textually joined in the '
                  'decider under the authored joined-poles rule'})
    if d.get('distinction') != computed:
        fail(f"{cid}: decider at {where} distinction {d.get('distinction')!r} != recomputed "
             f"{computed!r} under the authored distinction poles and the joined-poles "
             f"certification rule", 'epistemic')
    if d.get('id') != f"{cid}/decider/{_expected[0]}":
        fail(f"{cid}: decider at {where} id {d.get('id')!r} != expected "
             f"{cid}/decider/{_expected[0]}", 'epistemic')
    obs_kind_dist[d.get('observable_kind')] += 1

def _valid_reason(c):
    r = c.get('decider_absent_reason')
    return (isinstance(r, dict) and r.get('kind') in ABSENT_KINDS
            and isinstance(r.get('detail'), str) and bool(r['detail'].strip())
            and isinstance(r.get('covers_count'), int))

for cid, (f, c) in concepts.items():
    lane = f.startswith(('mtom-14', 'mtom-16'))
    decs = []
    n = 0
    n_deciderless = 0
    for i, cc in enumerate(c.get('common_confusions', [])):
        dd = cc.get('decider')
        if dd is None:
            n_deciderless += 1
            # A confusion entry without a decider is covered only by a valid
            # entry-level decider_absent_reason (Part P); otherwise it fails.
            if not _valid_reason(c):
                fail(f"{cid}: confusion entry lacks decider", 'epistemic')
        else:
            n += 1; _expected[0] = n
            check_decider(cid, dd, f"common_confusions[{i}].decider")
            if isinstance(dd, dict):
                dec_status[dd.get('status')] += 1
                decs.append((f"common_confusions[{i}].decider", dd))
    if lane:
        dd = c.get('decider')
        tgt = dec14_status if f.startswith('mtom-14') else dec16_status
        if dd is None:
            fail(f"{cid}: concept lacks concept-level decider (required lane)", 'epistemic')
        else:
            n += 1; _expected[0] = n
            check_decider(cid, dd, 'concept.decider')
            if isinstance(dd, dict):
                tgt[dd.get('status')] += 1
                decs.append(("concept.decider", dd))
    elif c.get('decider'):
        n += 1; _expected[0] = n
        check_decider(cid, c['decider'], 'concept.decider')
        if isinstance(c['decider'], dict):
            decs.append(("concept.decider", c['decider']))
    b = c.get('ai_difference_basis')
    if b not in BASES:
        fail(f"{cid}: ai_difference_basis {b!r} missing/invalid", 'epistemic')
    else:
        basis_dist[b] += 1
        cit = c.get('ai_difference_citation')
        if b in ('architectural', 'literature'):
            if cit not in CITATION_REGISTRY:
                fail(f"{cid}: ai_difference_citation {cit!r} does not resolve in the authored "
                     f"citation registry — a citation that resolves nowhere may not stand", 'epistemic')
            else:
                if b == 'architectural':
                    arch_resolved += 1
        else:
            if cit is not None:
                fail(f"{cid}: basis {b} must carry ai_difference_citation null, found {cit!r}", 'epistemic')
        if b == 'none' and UNKNOWN_MARKER not in c.get('ai_experience', ''):
            fail(f"{cid}: basis none but ai_experience not marked UNKNOWN", 'epistemic')
        if b != 'none' and UNKNOWN_MARKER in c.get('ai_experience', ''):
            fail(f"{cid}: ai_experience marked UNKNOWN but basis is {b}", 'epistemic')
    for ex in c.get('examples', []):
        k = ex.get('kind')
        if k not in ('discriminating', 'illustrative'):
            fail(f"{cid}: example missing/invalid kind {k!r}", 'epistemic')
        else:
            kind_dist[k] += 1
    ts = c.get('distinction_tag_status')
    if not isinstance(ts, dict) or set(ts.keys()) != DIST_KEYS:
        fail(f"{cid}: distinction_tag_status missing/incomplete", 'epistemic')
        ts = {}
    for lens in LENSES:
        want = {"status": "tag_only"}
        for where, dd in decs:
            if dd.get('status') == 'decided' and lens in (dd.get('distinction') or []):
                want = {"status": "discriminated",
                        "discriminator": {"kind": "decider", "where": where,
                                          "decider_id": dd.get('id'), "case": dd.get('scenario', '')}}
                break
        got = ts.get(lens)
        if got != want:
            fail(f"{cid}: tag {lens} is {got!r} != recomputed {want!r} — a discriminated tag "
                 f"must resolve discriminator -> decider id -> decider block, with the "
                 f"decider's distinction matching the lens", 'epistemic')
        else:
            tag_counts[f"{lens}:{want['status']}"] += 1
    refs = c.get('interface_convention_refs')
    imps = c.get('why_it_matters_for_interfaces', [])
    if not isinstance(refs, list) or len(refs) != len(imps):
        fail(f"{cid}: interface_convention_refs not parallel to implications", 'epistemic')
    else:
        for r in refs:
            if r == 'UNKNOWN':
                ref_counts['UNKNOWN'] += 1
            elif r not in concepts:
                fail(f"{cid}: convention_ref {r!r} does not resolve to a concept", 'epistemic')
            elif not (isinstance(by_id[r].get('convention_statement'), str)
                      and by_id[r]['convention_statement'].strip()):
                fail(f"{cid}: convention_ref {r!r} resolves, but the target carries no authored "
                     f"convention_statement — the reference is verified against the authored "
                     f"statement, not a word-overlap score", 'epistemic')
            else:
                ref_counts['pointer'] += 1
    reason = c.get('decider_absent_reason')
    if reason is not None:
        if not isinstance(reason, dict) or set(reason.keys()) != {'kind', 'detail', 'covers_count'}:
            fail(f"{cid}: decider_absent_reason is not enum-plus-detail-plus-count "
                 f"{{kind, detail, covers_count}}: {reason!r}", 'epistemic')
        elif reason.get('kind') not in ABSENT_KINDS:
            fail(f"{cid}: decider_absent_reason kind {reason.get('kind')!r} not in the authored "
                 f"absence-kind enum", 'epistemic')
        elif not (isinstance(reason.get('detail'), str) and reason['detail'].strip()):
            fail(f"{cid}: decider_absent_reason detail is empty — an absence must be stated "
                 f"specifically", 'epistemic')
        elif not isinstance(reason.get('covers_count'), int) or reason['covers_count'] < 0:
            fail(f"{cid}: decider_absent_reason covers_count {reason.get('covers_count')!r} is "
                 f"not a non-negative count — a reason states the count it covers", 'epistemic')
        elif decs:
            fail(f"{cid}: decider_absent_reason present but the entry carries deciders — "
                 f"a stated absence on a present decider set is a contradiction", 'epistemic')
        elif reason['covers_count'] != n_deciderless:
            fail(f"{cid}: decider_absent_reason covers_count is {reason['covers_count']} but "
                 f"the entry carries {n_deciderless} decider-less confusion(s) — the count "
                 f"must match the confusions the reason covers", 'epistemic')
    if decs:
        n_with_deciders += 1
    else:
        if isinstance(reason, dict) and reason.get('kind') in ABSENT_KINDS \
                and isinstance(reason.get('detail'), str) and reason['detail'].strip() \
                and isinstance(reason.get('covers_count'), int):
            n_with_reason += 1
            reason_kinds[reason['kind']] += 1
            reason_details[reason['detail']] += 1
        else:
            n_absent_failing += 1
            fail(f"{cid}: empty decider set AND no decider_absent_reason — the empty-list "
                 f"clause fails (Part J: nothing passes on nothing)", 'epistemic')
    blockers = []
    if b == 'none':
        blockers.append("ai_difference_basis:none")
    if b in ('architectural', 'literature') and c.get('ai_difference_citation') not in CITATION_REGISTRY:
        blockers.append("ai_difference_citation:missing")
    if isinstance(refs, list):
        n_unk = sum(1 for r in refs if r == 'UNKNOWN')
        if n_unk:
            blockers.append(f"convention_ref:UNKNOWN x{n_unk}")
    for lens in LENSES:
        v = ts.get(lens)
        if not (isinstance(v, dict) and v.get('status') == 'discriminated'):
            blockers.append(f"tag:{lens}:tag_only")
    if not decs:
        blockers.append("decider:absent_with_stated_reason" if isinstance(reason, dict) else "decider:missing")
    else:
        n_und = sum(1 for _, dd in decs if dd.get('status') == 'undecided')
        n_dis = sum(1 for _, dd in decs if dd.get('status') == 'disputed')
        if n_und:
            blockers.append(f"decider:undecided x{n_und}")
        if n_dis:
            blockers.append(f"decider:disputed x{n_dis}")
    if c.get('entry_blockers') != blockers:
        fail(f"{cid}: entry_blockers {c.get('entry_blockers')!r} != recomputed {blockers!r}", 'epistemic')
    recomputed = ('decided' if not blockers else
                  'disputed' if all(x.startswith('decider:disputed') for x in blockers) else 'undecided')
    if c.get('entry_status') != recomputed:
        fail(f"{cid}: entry_status {c.get('entry_status')!r} != recomputed {recomputed!r} "
             f"(disputed is preserved distinctly, never folded into undecided)", 'epistemic')
    entry_counts[c.get('entry_status')] += 1

for detail, cnt in reason_details.items():
    if cnt > BOILERPLATE_THRESHOLD:
        fail(f"decider_absent_reason suspected boilerplate: one detail string appears {cnt} times "
             f"(threshold {BOILERPLATE_THRESHOLD}): {detail[:80]!r}...", 'epistemic')

print(f"ai_difference_basis: {dict(basis_dist)}")
print(f"architectural WITH resolving citation: {arch_resolved} of {basis_dist.get('architectural', 0)}")
print(f"example kinds: {dict(kind_dist)}")
print(f"entry-level deciders: {dict(dec_status)} (total {sum(dec_status.values())})")
print(f"mtom-14 concept-level deciders: {dict(dec14_status)}")
print(f"mtom-16 concept-level deciders: {dict(dec16_status)}")
print(f"deciders by observable_kind: {dict(obs_kind_dist)}")
print(f"decider presence (Part J/P): entries with deciders {n_with_deciders}, "
      f"entries with stated absence reasons {n_with_reason} (by kind {dict(reason_kinds)}), "
      f"entries failing {n_absent_failing}")
print("Part F per-field counts (never blended):")
print(f"  ai_difference UNKNOWN (basis none): {basis_dist.get('none', 0)} of {len(concepts)} concepts")
for lens in sorted(DIST_KEYS):
    print(f"  distinction tag {lens}: discriminated (resolved decider chain) "
          f"{tag_counts[lens + ':discriminated']}, tag_only {tag_counts[lens + ':tag_only']}")
print(f"  convention_ref UNKNOWN: {ref_counts.get('UNKNOWN', 0)} of {sum(ref_counts.values())} interface implications")
print(f"  entry_status: {dict(entry_counts)}")

# Transformational integrity: the index mirrors the files exactly.
idx_path = os.path.join(JSON_DIR, 'mtom-index.json')
if os.path.exists(idx_path):
    idx = json.load(open(idx_path))
    idx_ids = {c['id'] for c in idx.get('concepts', [])}
    if idx_ids != set(concepts):
        fail(f"index/file id mismatch: index-only {sorted(idx_ids - set(concepts))[:5]} file-only {sorted(set(concepts) - idx_ids)[:5]}",
             'transformational')
    if idx.get('total_concepts') != len(concepts):
        fail("index total_concepts does not match files", 'transformational')
    if idx.get('version') != EXPECTED_VERSION:
        fail(f"index version stamp is {idx.get('version')!r}, expected "
             f"{EXPECTED_VERSION!r} — the version stamp is the one field that must "
             f"move under a freeze, because freshness depends on trees being "
             f"distinguishable (v2.7)", 'transformational')
    idx_by_id = {c['id']: c for c in idx.get('concepts', [])}
    for cid, (f, c) in concepts.items():
        e = idx_by_id.get(cid, {})
        if e.get('entry_status') != c.get('entry_status'):
            fail(f"{cid}: index entry_status does not mirror file", 'transformational'); break
        if e.get('entry_blockers') != c.get('entry_blockers'):
            fail(f"{cid}: index entry_blockers does not mirror file", 'transformational'); break
        if e.get('relations') != c.get('relations'):
            fail(f"{cid}: index relations do not mirror file", 'transformational'); break
    print("index mirrors files OK")
else:
    fail("mtom-index.json missing", 'transformational')

# Footprint replay (v2.5, item 6; v2.6, item 2): emitted records are not
# yet evidence. Each constitution verdict is RECONSTRUCTED from its
# footprint trace alone: _replay_verdict checks exactly the trace's
# recorded unmatched_conditions, its recorded (subject, removal,
# consequence) entries and their pairing, and its break-decider where the
# recorded identity level is relational — nothing else. Scope is NOT
# re-checked here: the trace's scope is enforced in-run by the form
# checker (_check_constitution_form, bounded extent + bounds) and, on the
# committed artefact, by the freshness diff below, which compares the
# artefact's sections — scope included — against this run's footprints.
# The replay never re-reads the checker's own verdict rule. The same
# replay runs over the committed artefact of the corpus under test,
# resolved relative to THAT corpus (v2.5, item 1). Traces are held to
# four properties — fidelity, completeness, replayability,
# discriminability.
def _trace_entries(fp):
    entries = []
    rt = fp.get('removal_tests') or {}
    for slot in ('remove_first', 'remove_second', 'remove_third_if_applicable'):
        v = rt.get(slot)
        if v:
            entries.extend(v if isinstance(v, list) else [v])
    return entries

def _replay_verdict(fp):
    if fp.get('unmatched_conditions'):
        return 'fail'
    entries = _trace_entries(fp)
    if not entries:
        return 'fail'
    if fp.get('identity_level') == 'relational' and not fp.get('break_decider'):
        return 'fail'
    if fp.get('kind') == 'constitution_analysis':
        return _derive_analysis_pattern(
            [(e.get('subject'), e.get('removed'), e.get('consequence'))
             for e in entries])
    edge = fp.get('edge', '')
    src_id = edge.split('--', 1)[0].strip() if '--' in edge else None
    target = edge.rsplit('-->', 1)[-1].strip() if '-->' in edge else None
    def _cons(s, r):
        for e in entries:
            if e.get('subject') == s and e.get('removed') == r:
                return e.get('consequence')
        return None
    pairs = {(e.get('subject'), e.get('removed')) for e in entries}
    if 'jointly_constitutes' in edge:
        ids = set()
        for e in entries:
            ids.add(e.get('subject')); ids.add(e.get('removed'))
        parties = ids - {target}
        if len(parties) != 2 or len(entries) != 4:
            return 'fail'
        expected = {(target, p) for p in parties} | {(p, target) for p in parties}
        if pairs != expected:
            return 'fail'
        for p in parties:
            if _cons(target, p) != 'ceases':
                return 'fail'
            if _cons(p, target) not in ('persists', 'changes'):
                return 'fail'
        return 'constitution'
    # Pair trace: constitution is derived iff for each party, the entry
    # whose subject is the OTHER party and whose removal is THIS party
    # concludes 'ceases'. A self-removal or wrongly-paired entry does not
    # count, and no other entry may stand in the trace.
    if not src_id or not target or len(entries) != 2:
        return 'fail'
    if pairs != {(target, src_id), (src_id, target)}:
        return 'fail'
    if _cons(target, src_id) == 'ceases' and _cons(src_id, target) == 'ceases':
        return 'constitution'
    return 'fail'

def _is_traced(fp):
    return fp.get('verdict') in ('constitution', 'fail') or \
        (fp.get('kind') == 'constitution_analysis'
         and _hypothesis_pattern(fp.get('verdict')) is not None)

def _replay_set(fps, where):
    n_ok = 0
    for fp in fps:
        if not _is_traced(fp):
            # Round-58 mend (item F-3): a footprint carrying a verdict
            # the replay does not recognize was silently skipped here,
            # so a tampered verdict shrank the traced set and the
            # replay ratio stayed clean — the skip manufactured the
            # pass. An unrecognized verdict is now REPORTED as an
            # untraced footprint and fails the run: it is counted and
            # named, never skipped. (A footprint carrying no verdict at
            # all makes no claim and remains outside the replay, as
            # before.)
            if fp.get('verdict') is not None:
                fail(f"footprint replay ({where}): verdict "
                     f"{fp.get('verdict')!r} for "
                     f"{fp.get('edge') or fp.get('subject')!r} is not a "
                     f"recognized verdict — the footprint is reported as "
                     f"untraced, never silently skipped (round-58 mend)",
                     'enforcement')
            continue
        derived = _replay_verdict(fp)
        if fp.get('kind') == 'constitution_analysis':
            stated = fp.get('verdict')
            claimed = _hypothesis_pattern(stated)
            # v2.6, item 2: like is compared with like. The replay derives
            # its expected verdict from the stated hypothesis (claimed),
            # and 'fail' — the failed-form verdict — is a first-class
            # replay outcome for an analysis: a trace whose recorded
            # outcomes do not derive its stated pattern (unmatched
            # conditions included) replays TO 'fail'. The run's own
            # verdict for the analysis is expressed in the same
            # vocabulary — its claimed pattern when its outcomes derived
            # it, 'fail' otherwise — so a failed-form analysis is
            # reported as the analysis failing its own replay (a verdict
            # the replay AGREES with), never as a pattern/'fail' category
            # error in the replay machinery.
            # v2.7, item 1: the comparison target comes from the trace
            # RECORD alone — its claimed verdict, with 'fail' expected
            # exactly when the trace itself carries unmatched
            # conditions — and NEVER from `derived`. (The v2.6 form
            # computed both sides from `derived == claimed`, making the
            # comparison unsatisfiable: dead code that could never
            # fail.) Both auditors' shapes hold here: Vince's —
            # expected = 'fail' if the trace carries
            # unmatched_conditions else claimed; Gemini's — the target
            # is the outcome recorded on the footprint record at
            # evaluation time (its stated verdict), not a re-derivation.
            expected = 'fail' if fp.get('unmatched_conditions') else claimed
            if derived != expected:
                fail(f"footprint replay ({where}): stated verdict {stated!r} for "
                     f"{fp.get('subject')!r} does not reconstruct from its trace "
                     f"— the trace's own removals derive {derived!r}, not the "
                     f"pattern the verdict claims ({claimed!r})", 'enforcement')
            elif derived == 'fail':
                print(f"footprint replay ({where}): analysis "
                      f"{fp.get('subject')!r} replays to the failed-form "
                      f"verdict 'fail' — the analysis fails its own replay "
                      f"and the replay agrees (a verdict, not a replay "
                      f"machinery error) (v2.6, kept v2.7)")
                n_ok += 1
            else:
                n_ok += 1
            continue
        stated = fp.get('verdict')
        if derived != stated:
            fail(f"footprint replay ({where}): stated verdict {stated!r} for "
                 f"{fp.get('edge') or fp.get('subject')!r} does not reconstruct "
                 f"from its trace — the trace's own removals derive {derived!r}",
                 'enforcement')
        else:
            n_ok += 1
    return n_ok

print("footprint traces are held to four properties — fidelity, "
      "completeness, replayability, discriminability")
_n_traced = sum(1 for fp in FOOTPRINTS['constitution'] if _is_traced(fp))
_n_replayed = _replay_set(FOOTPRINTS['constitution'], 'this run')
print(f"footprint replay: {_n_replayed}/{_n_traced} constitution verdicts "
      f"reconstruct from their traces")
_n_untraced_run = sum(1 for fp in FOOTPRINTS['constitution']
                      if not _is_traced(fp) and fp.get('verdict') is not None)
print(f"footprint replay: {_n_untraced_run} untraced verdicts reported "
      f"in this run's footprints (round-58 mend: untraced verdicts are "
      f"reported, never silently skipped)")
# The committed artefact belongs to the corpus under test, never to this
# script: the validator is shared across corpora (the fixtures), while the
# artefact is one corpus's own record. Resolution order (v2.5, item 1):
# (a) inside the corpus directory itself; (b) in the tools/ directory
# beside the corpus directory (repo layout data/+tools/ and staging
# layout json/+tools/ alike). There is deliberately NO fallback to
# beside-the-script as an independent candidate.
#
# v2.6, item 4 — freshness is per-fixture ON DEMAND, not committed copies
# of everything. A committed artefact is OPTIONAL: when one is present it
# is replayed and freshness-checked exactly as in v2.5 (the
# committed-artefact path, which the artefact-defect fixtures exercise
# deliberately), and when MTOM_FOOTPRINTS_IN names a footprints file —
# the fixture runner generates each fixture's footprints to a temporary
# location first — that file is replayed and freshness-checked instead.
# When NEITHER is present, no committed artefact is required and none is
# freshness-checked — UNLESS the corpus declares an artefact required by
# carrying an evaluation-footprints.required sentinel (in the corpus
# directory or in the tools/ directory beside it), in which case absence
# remains the failure it was in v2.5. The main corpus carries the
# sentinel in its tools/ directory; fixture-missing-footprints-artefact
# carries it in its fixture directory.
_fp_candidates = [os.path.join(JSON_DIR, 'evaluation-footprints.json'),
                  os.path.join(os.path.dirname(os.path.abspath(JSON_DIR)),
                               'tools', 'evaluation-footprints.json')]
_fp_sentinels = [os.path.join(JSON_DIR, 'evaluation-footprints.required'),
                 os.path.join(os.path.dirname(os.path.abspath(JSON_DIR)),
                              'tools', 'evaluation-footprints.required')]
_fp_required = any(os.path.isfile(p) for p in _fp_sentinels)
_in_fp = os.environ.get('MTOM_FOOTPRINTS_IN') or None
_ext_fp_path = None
_ext_label = 'corpus artefact'
if _in_fp:
    if os.path.isfile(_in_fp):
        _ext_fp_path = _in_fp
        _ext_label = 'on-demand artefact'
    else:
        fail(f"footprint replay: MTOM_FOOTPRINTS_IN names {_in_fp}, which is "
             f"not a file — an on-demand artefact that cannot be read cannot "
             f"be replayed (v2.6)", 'enforcement')
else:
    _ext_fp_path = next((p for p in _fp_candidates if os.path.isfile(p)), None)
COMMITTED_FP = None
if _ext_fp_path:
    try:
        COMMITTED_FP = json.load(open(_ext_fp_path))
        _ext_fps = COMMITTED_FP.get('constitution', [])
        _n_ext_traced = sum(1 for fp in _ext_fps if _is_traced(fp))
        _n_ext = _replay_set(_ext_fps, _ext_label)
        print(f"footprint replay ({_ext_label}): {_n_ext}/{_n_ext_traced} "
              f"constitution verdicts reconstruct from their traces")
        _n_ext_untraced = sum(1 for fp in _ext_fps
                              if not _is_traced(fp)
                              and fp.get('verdict') is not None)
        print(f"footprint replay ({_ext_label}): {_n_ext_untraced} "
              f"untraced verdicts reported (round-58 mend)")
    except Exception as e:
        fail(f"footprint replay: corpus artefact {_ext_fp_path} unreadable: {e}",
             'enforcement')
elif FOOTPRINTS['constitution'] and _fp_required:
    fail(f"footprint artefact: no committed evaluation-footprints artefact "
         f"found for the corpus under test; searched: "
         f"{'; '.join(_fp_candidates)} — this run carries "
         f"{len(FOOTPRINTS['constitution'])} constitution verdicts, and this "
         f"corpus declares its committed footprints artefact required "
         f"(evaluation-footprints.required sentinel present) (v2.5, kept "
         f"v2.6)", 'enforcement')
elif FOOTPRINTS['constitution']:
    print(f"footprint replay (corpus artefact): no committed artefact for "
          f"this corpus and none declared required — on-demand mode (v2.6): "
          f"the in-run replay above stands and this run's footprints are "
          f"written to the requested output location")

# Evaluation footprints: written by the evaluation itself, from the paths
# above — never composed afterward. (Amendment 1, round 52.)
fp_out = os.environ.get('MTOM_FOOTPRINTS_OUT') or os.path.join(BASE, 'evaluation-footprints.json')
# Artefact freshness (v2.5, item 7; v2.6, item 4): the artefact under
# test — committed, or the on-demand file named by MTOM_FOOTPRINTS_IN —
# when one is in play, must be THIS run's footprints — the constitution,
# certification and self_check sections identical, and the run section's
# concept/relation counts equal. The run section's json_dir is a location
# stamp (hand-normalized to "data" in committed artefacts by standing
# practice) and is NOT evidence: it is never compared. (This exemption is
# what makes the stamp the one genuinely non-consequential field in the
# artefact — see fixture-inconsequential-mutation-pass, v2.6 item 5.)
if COMMITTED_FP is not None:
    _diff = [sec for sec in ('constitution', 'certification', 'self_check')
             if COMMITTED_FP.get(sec) != FOOTPRINTS[sec]]
    _run_c = COMMITTED_FP.get('run') or {}
    if _run_c.get('concepts') != len(concepts) \
            or _run_c.get('relations') != len(rels):
        _diff.append('run (concepts/relations counts)')
    # v2.7, item 4b: freshness also compares the VALIDATOR VERSION
    # recorded in the run record — an artefact produced by a different
    # validator version is stale even when its counts agree.
    if _run_c.get('validator') != f'validate_corpus.py v{EXPECTED_VERSION}':
        _diff.append(f"run (validator version: artefact records "
                     f"{_run_c.get('validator')!r}, this run is "
                     f"'validate_corpus.py v{EXPECTED_VERSION}')")
    if _diff:
        fail(f"committed footprints artefact is stale: sections differ from "
             f"this run's footprints: {', '.join(_diff)} — the committed "
             f"artefact must be regenerated from the current corpus (v2.5)",
             'enforcement')
else:
    # v2.7, item 4a: an on-demand freshness SKIP is a REPORTED flag,
    # printed where the freshness verdict would have printed — an
    # invisible skip is a silent pass. (Slug: freshness-skip-reported.)
    print(f"footprint freshness: SKIPPED — freshness-skip-reported: no "
          f"artefact in play for this corpus (no committed artefact and "
          f"MTOM_FOOTPRINTS_IN unset), so no freshness comparison was "
          f"performed; this skip is reported, not silent (v2.7)")
FOOTPRINTS['run'] = {'json_dir': os.path.abspath(JSON_DIR), 'concepts': len(concepts),
                     'relations': len(rels), 'failures': len(fails),
                     'validator': f'validate_corpus.py v{EXPECTED_VERSION}'}
try:
    json.dump(FOOTPRINTS, open(fp_out, 'w'), indent=1)
    print(f"evaluation footprints written: {fp_out} "
          f"({len(FOOTPRINTS['constitution'])} constitution, "
          f"{len(FOOTPRINTS['certification'])} certification, "
          f"{len(FOOTPRINTS['self_check'])} self-check)")
except Exception as e:
    fail(f"could not write evaluation footprints to {fp_out}: {e}", 'enforcement')

print("\n=== THE SIX INTEGRITIES ===")
for name in ('identity', 'semantic', 'referential', 'epistemic', 'transformational', 'enforcement'):
    n = len(integrity_fails.get(name, []))
    print(f"  {name}: {'PASS' if n == 0 else f'FAIL ({n})'}")
print(f"\n=== RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failures) ===")
for m in fails:
    print("  FAIL:", m)
sys.exit(1 if fails else 0)
