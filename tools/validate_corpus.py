#!/usr/bin/env python3
"""MTOM corpus validator — v2.2: well-formed, well-evidenced, and no longer
its own oracle.

v2 proved well-formedness; v2.1 (Parts A/F/G/H/J/K) proved evidence. v2.2
(Parts L–Q) removes the validator's last private authority: every
classification this validator enforces is read from AUTHORED CORPUS DATA —
the distinction poles (mtom.schema.distinction-poles), the artefact kinds
and their match rules (mtom.schema.artefact-kinds), the citation registry
(mtom.schema.citation-registry), and the decider-absence kinds
(mtom.schema.decider-absent-reason). The validator holds no pole lists, no
kind keywords, no citation derivations of its own; a standard it enforces
can be read, disputed, and repaired in the corpus it governs. Constitution
edges (co_constitutes, jointly_constitutes) must carry a removal_test
record concluding constitution, per Vince's ruling (Part L/M).

Usage: python3 validate_corpus.py [json_dir]
Default json_dir: ../data, ../json, or ./data relative to this script.
Exit code 0 = PASS, 1 = FAIL. Negative-control fixtures live in
tools/fixtures/ — this validator must FAIL on each defect fixture and PASS
on the positive fixtures; a validator that has never failed on purpose is
uncalibrated (Vince, C-138 rule).
"""
import json, glob, os, sys, re, collections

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

fails = []
integrity_fails = collections.defaultdict(list)
def fail(msg, integrity=None):
    fails.append(msg)
    if integrity:
        integrity_fails[integrity].append(msg)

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
    if d.get('version') != '2.2':
        fail(f"{base}: wrapper version is {d.get('version')!r}, expected '2.2'")
    for c in d['concepts']:
        if c['id'] in concepts:
            fail(f"duplicate concept id: {c['id']}", 'identity')
        concepts[c['id']] = (base, c)
print(f"documents: {len(docs)}  concepts: {len(concepts)}")

# --------------------------------------------------------------------------
# Authored classification data (Part O): the validator READS its standards
# from the corpus. Missing or malformed authored data is an enforcement
# failure, and every dependent check then fails loudly rather than falling
# back to a private constant — there is no private constant left.
# --------------------------------------------------------------------------
def _carrier(cid, field):
    c = concepts.get(cid, (None, {}))[1]
    v = c.get(field)
    if v is None:
        fail(f"{cid}: authored data field {field!r} missing — the validator's standard "
             f"for this check lives in the corpus and is absent", 'enforcement')
    return v

_poles_raw = _carrier('mtom.schema.distinction-poles', 'distinction_poles') or {}
POLES = {}
for lens in LENSES:
    e = _poles_raw.get(lens) if isinstance(_poles_raw, dict) else None
    if (not isinstance(e, dict) or not isinstance(e.get('pole_a', {}).get('markers'), list)
            or not isinstance(e.get('pole_b', {}).get('markers'), list)
            or not e['pole_a']['markers'] or not e['pole_b']['markers']):
        fail(f"authored distinction_poles malformed for lens {lens}", 'enforcement')
        POLES[lens] = ([], [])
    else:
        POLES[lens] = (e['pole_a']['markers'], e['pole_b']['markers'])

_kinds_raw = _carrier('mtom.schema.artefact-kinds', 'artefact_kinds') or {}
KIND_DEFS = _kinds_raw.get('definitions', {}) if isinstance(_kinds_raw, dict) else {}
MATCH_RULES = _kinds_raw.get('match_rules', []) if isinstance(_kinds_raw, dict) else []
ABSENCE_PHRASES = _kinds_raw.get('absence_phrases', []) if isinstance(_kinds_raw, dict) else []
if not KIND_DEFS or 'none_named' not in KIND_DEFS:
    fail("authored artefact_kinds definitions missing or lack none_named", 'enforcement')
if not MATCH_RULES:
    fail("authored artefact_kinds match_rules missing — no classification standard to enforce", 'enforcement')
for r in MATCH_RULES:
    if r.get('kind') not in KIND_DEFS:
        fail(f"authored match rule names undefined kind {r.get('kind')!r}", 'enforcement')
KIND_ENUM = set(KIND_DEFS)

_registry_raw = _carrier('mtom.schema.citation-registry', 'citation_registry') or []
CITATION_REGISTRY = {e.get('id'): e for e in _registry_raw if isinstance(e, dict)}
if not CITATION_REGISTRY:
    fail("authored citation_registry missing or empty — citations cannot resolve", 'enforcement')

_absent_raw = _carrier('mtom.schema.decider-absent-reason', 'decider_absent_kinds') or []
ABSENT_KINDS = {e.get('kind') for e in _absent_raw if isinstance(e, dict)}
if not ABSENT_KINDS:
    fail("authored decider_absent_kinds missing or empty", 'enforcement')

def contains(text, kw):
    if ' ' in kw or "'" in kw:
        return kw in text
    return re.search(r'\b' + re.escape(kw) + r'\b', text) is not None
def classify(text):
    t = ' ' + text.lower() + ' '
    if any(p in t for p in ABSENCE_PHRASES):
        return 'none_named'
    for r in MATCH_RULES:
        if any(k in t for k in r.get('markers', [])):
            return r['kind']
    return 'none_named'
def decider_text(d):
    return ' '.join(str(d.get(k, '')) for k in
                    ('scenario', 'observable', 'decides_for_correction', 'decides_for_misreading'))
def distinction_of(d):
    blob = decider_text(d).lower()
    out = []
    for lens in LENSES:
        a, b = POLES[lens]
        if any(contains(blob, k) for k in a) and any(contains(blob, k) for k in b):
            out.append(lens)
    return out

for cid, (f, c) in concepts.items():
    for k in FIELDS:
        if k not in c or c[k] in (None, '', [], {}):
            fail(f"{cid}: missing/empty field {k}")
    if set(c.get('distinctions', {}).keys()) != DIST_KEYS:
        fail(f"{cid}: distinctions keys wrong", 'semantic')
    prov = c.get('provenance', {})
    if not prov.get('sources') or not prov.get('status'):
        fail(f"{cid}: provenance incomplete", 'epistemic')
    if re.search(r'v2\.[12]', str(prov.get('status', ''))) and not c.get('invariants'):
        fail(f"{cid}: v2.1/v2.2 concept carries no invariants (the precise check the "
             f"transformational section states)", 'transformational')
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
# Constitution edges (Part L/M): removal tests and ternary resolution.
# --------------------------------------------------------------------------
def check_removal_test(src, r, required):
    rt = r.get('removal_test')
    label = f"{src} --{r['type']}--> {r['target']}"
    if not isinstance(rt, dict):
        fail(f"{label}: constitution edge carries no removal_test record — a constitution "
             f"claim without its removal test may not stand", 'semantic')
        return False
    if rt.get('verdict') != 'constitution':
        fail(f"{label}: removal_test verdict is {rt.get('verdict')!r}, not 'constitution' — "
             f"the record concludes persistence, which is influence wearing constitution's clothes",
             'semantic')
        return False
    removals = {(x.get('removed'), x.get('subject')): x
                for x in rt.get('removals', []) if isinstance(x, dict)}
    ok = True
    for key in required:
        x = removals.get(key)
        if x is None:
            fail(f"{label}: removal_test lacks the removal of {key[0]} (subject {key[1]})", 'semantic')
            ok = False
        elif x.get('outcome') != 'ceases':
            fail(f"{label}: removal of {key[0]} concludes {x.get('outcome')!r} for {key[1]} — "
                 f"it changes and persists, which is influence, not constitution", 'semantic')
            ok = False
        elif not x.get('note'):
            fail(f"{label}: removal of {key[0]} carries no note — the outcome must be stated "
                 f"from the definitions, one sentence each", 'semantic')
            ok = False
    return ok

n_constitution_ok = 0
by_id = {cid: c for cid, (f, c) in concepts.items()}
for src, r in rel_entries:
    if r['type'] == 'co_constitutes':
        if check_removal_test(src, r, [(src, r['target']), (r['target'], src)]):
            n_constitution_ok += 1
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
        if check_removal_test(src, r, [(src, r['target']), (cp, r['target'])]):
            n_constitution_ok += 1
print(f"constitution edges carrying a passing removal test: {n_constitution_ok}")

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
                      "removal test on the constituted third")
    if rt in CONSTITUTION_TYPES:
        checks.append("removal test: record present, verdict constitution, every removal ceases")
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
            'mtom.schema.constitution-removal-test', 'mtom.schema.investigative-method'):
    if cid not in concepts:
        fail(f"{cid} missing — v2.2 authored data / ruling concepts undeclared", 'enforcement')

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
    if d.get('distinction') != distinction_of(d):
        fail(f"{cid}: decider at {where} distinction {d.get('distinction')!r} != recomputed "
             f"{distinction_of(d)!r} under the authored distinction poles", 'epistemic')
    if d.get('id') != f"{cid}/decider/{_expected[0]}":
        fail(f"{cid}: decider at {where} id {d.get('id')!r} != expected "
             f"{cid}/decider/{_expected[0]}", 'epistemic')
    obs_kind_dist[d.get('observable_kind')] += 1

def _valid_reason(c):
    r = c.get('decider_absent_reason')
    return (isinstance(r, dict) and r.get('kind') in ABSENT_KINDS
            and isinstance(r.get('detail'), str) and bool(r['detail'].strip()))

for cid, (f, c) in concepts.items():
    lane = f.startswith(('mtom-14', 'mtom-16'))
    decs = []
    n = 0
    for i, cc in enumerate(c.get('common_confusions', [])):
        dd = cc.get('decider')
        if dd is None:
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
        if not isinstance(reason, dict) or set(reason.keys()) != {'kind', 'detail'}:
            fail(f"{cid}: decider_absent_reason is not enum-plus-detail "
                 f"{{kind, detail}}: {reason!r}", 'epistemic')
        elif reason.get('kind') not in ABSENT_KINDS:
            fail(f"{cid}: decider_absent_reason kind {reason.get('kind')!r} not in the authored "
                 f"absence-kind enum", 'epistemic')
        elif not (isinstance(reason.get('detail'), str) and reason['detail'].strip()):
            fail(f"{cid}: decider_absent_reason detail is empty — an absence must be stated "
                 f"specifically", 'epistemic')
        elif decs:
            fail(f"{cid}: decider_absent_reason present but the entry carries deciders — "
                 f"a stated absence on a present decider set is a contradiction", 'epistemic')
    if decs:
        n_with_deciders += 1
    else:
        if isinstance(reason, dict) and reason.get('kind') in ABSENT_KINDS \
                and isinstance(reason.get('detail'), str) and reason['detail'].strip():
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

# Transformational integrity: the index mirrors the files exactly — ids, totals,
# version, entry_status, entry_blockers and relations. (The v2 comment claimed an
# invariants check this section did not run; v2.1 states precisely what is checked:
# index parity here, and the v2.1/v2.2-invariants check in the field gate above,
# where concepts whose provenance status names v2.1 or v2.2 must carry non-empty
# invariants.)
idx_path = os.path.join(JSON_DIR, 'mtom-index.json')
if os.path.exists(idx_path):
    idx = json.load(open(idx_path))
    idx_ids = {c['id'] for c in idx.get('concepts', [])}
    if idx_ids != set(concepts):
        fail(f"index/file id mismatch: index-only {sorted(idx_ids - set(concepts))[:5]} file-only {sorted(set(concepts) - idx_ids)[:5]}",
             'transformational')
    if idx.get('total_concepts') != len(concepts):
        fail("index total_concepts does not match files", 'transformational')
    if idx.get('version') != '2.2':
        fail(f"index version is {idx.get('version')!r}, expected '2.2'", 'transformational')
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

print("\n=== THE SIX INTEGRITIES ===")
for name in ('identity', 'semantic', 'referential', 'epistemic', 'transformational', 'enforcement'):
    n = len(integrity_fails.get(name, []))
    print(f"  {name}: {'PASS' if n == 0 else f'FAIL ({n})'}")
print(f"\n=== RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failures) ===")
for m in fails:
    print("  FAIL:", m)
sys.exit(1 if fails else 0)
