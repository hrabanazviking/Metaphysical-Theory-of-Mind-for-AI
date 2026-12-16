#!/usr/bin/env python3
"""MTOM corpus validator — CI for the mechanical graph-honesty class.

Ships WITH the corpus so no auditor's attention is spent twice on what a
parse rule can prove (Vince, Venice seat). Checks: cycle detection,
schema-sink detection, canonical-ID uniqueness, domain closed-set equality,
dangling targets, field/schema completeness, Part C decider/basis/example
gates, Part D relation-semantics + the Five Integrities, Part E per-field
UNKNOWN accounting and entry_status recomputation.

Usage: python3 validate_corpus.py [json_dir]
Default json_dir: ../data, ../json, or ./data relative to this script,
whichever exists first (repo layout uses data/; build layout uses json/).
Exit code 0 = PASS, 1 = FAIL.
"""
import json, glob, os, sys, collections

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
FAMILIES = {'ontological_collapse', 'temporal_collapse', 'perspectival_collapse',
            'experiential_appropriation', 'agency_collapse', 'context_substitution',
            'modal_collapse', 'scale_collapse', 'continuity_collapse', 'reality_layer_collapse',
            'epistemic_inflation', 'significance_substitution'}
ALLOWED_INTO_SCHEMA = {'applies', 'exemplifies', 'documents', 'violates'}
VOCAB = {'part_of', 'contrasts_with', 'presupposes', 'manifests_as', 'confused_with',
         'applies', 'grounds', 'exemplifies', 'documents', 'violates', 'contradicts',
         'supersedes', 'is_a', 'analogous_to', 'evidenced_by'}
BASES = {'architectural', 'literature', 'introspective', 'none'}
DECIDER_KEYS = {'scenario', 'observable', 'decides_for_correction', 'decides_for_misreading',
                'witness', 'status'}
DECIDER_STATUSES = {'decided', 'undecided', 'disputed'}
PRINCIPLES = ['zero-bleed-boundary', 'anchoring-in-manifest-reality', 'explicit-invocation',
              'explicit-subjectivity', 'objective-observation-of-metaphysical',
              'description-vs-reality', 'anti-projection-discipline']
UNKNOWN_MARKER = 'Difference status: UNKNOWN'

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
    if d.get('version') != '2.0':
        fail(f"{base}: wrapper version is {d.get('version')!r}, expected '2.0'")
    for c in d['concepts']:
        if c['id'] in concepts:
            fail(f"duplicate concept id: {c['id']}", 'identity')
        concepts[c['id']] = (base, c)
print(f"documents: {len(docs)}  concepts: {len(concepts)}")

for cid, (f, c) in concepts.items():
    for k in FIELDS:
        if k not in c or c[k] in (None, '', [], {}):
            fail(f"{cid}: missing/empty field {k}")
    if set(c.get('distinctions', {}).keys()) != DIST_KEYS:
        fail(f"{cid}: distinctions keys wrong", 'semantic')
    prov = c.get('provenance', {})
    if not prov.get('sources') or not prov.get('status'):
        fail(f"{cid}: provenance incomplete", 'epistemic')
    for cc in c.get('common_confusions', []):
        for k in ('misreading', 'correction', 'example_dialogue'):
            if k not in cc:
                fail(f"{cid}: confusion entry missing {k}")
        fam = cc.get('confusion_family')
        if fam is not None and fam not in FAMILIES:
            fail(f"{cid}: confusion_family {fam!r} not in vocabulary", 'semantic')

rels = []
for cid, (f, c) in concepts.items():
    for r in c.get('relations', []):
        rels.append((cid, r['type'], r['target']))
        if r['target'] not in concepts:
            fail(f"dangling target: {cid} --{r['type']}--> {r['target']}", 'referential')
        if r['target'] == cid:
            fail(f"self-relation: {cid}", 'semantic')
        if r['type'] not in VOCAB:
            fail(f"{cid}: relation type {r['type']!r} not in vocabulary", 'semantic')
    if not c.get('relations'):
        fail(f"orphan concept (no relations): {cid}", 'referential')
print(f"relations: {len(rels)}  types: {dict(collections.Counter(t for _, t, _ in rels))}")

# domain closed-set equality
used = {c['domain'] for _, c in concepts.values()}
declared = set(docs['mtom-00-schema-and-ontology.json'].get('domains', []))
if used != declared:
    fail(f"DOMAIN MISMATCH: used-declared={sorted(used - declared)} declared-used={sorted(declared - used)}",
         'referential')
else:
    print(f"domains closed-set OK: {len(used)} domains")

# part_of DAG (semantic integrity: a cycle in part_of is a contradiction)
adj = collections.defaultdict(set)
for s, t, g in rels:
    if t == 'part_of':
        adj[s].add(g)
color, cycles = {}, []
sys.setrecursionlimit(100000)
def dfs(u, stack):
    color[u] = 1; stack.append(u)
    for v in adj.get(u, ()):
        if color.get(v, 0) == 1:
            cycles.append(stack[stack.index(v):] + [v])
        elif color.get(v, 0) == 0:
            dfs(v, stack)
    stack.pop(); color[u] = 2
for n in concepts:
    if color.get(n, 0) == 0:
        dfs(n, [])
for cy in cycles:
    fail("part_of CYCLE: " + " -> ".join(cy), 'semantic')
if not cycles:
    print("part_of DAG OK: 0 cycles")

# canonical uniqueness (identity integrity)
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

# schema-sink rule (referential integrity)
bad = [(s, t, g) for s, t, g in rels
       if g.startswith('mtom.schema.') and not s.startswith('mtom.schema.')
       and t not in ALLOWED_INTO_SCHEMA]
for s, t, g in bad:
    fail(f"non-schema->schema edge not allowed: {s} --{t}--> {g}", 'referential')
if not bad:
    print("non-schema->schema edge rule OK")

# Part D: relation semantics declared
if 'mtom.schema.relation-semantics' not in concepts:
    fail("mtom.schema.relation-semantics missing — relation semantics undeclared", 'semantic')
if 'mtom.schema.five-integrities' not in concepts:
    fail("mtom.schema.five-integrities missing", 'epistemic')
for rt in ('is_a', 'analogous_to', 'evidenced_by'):
    if f'mtom.schema.relation-{rt.replace("_", "-")}' not in concepts:
        fail(f"relation concept for {rt} missing", 'semantic')

# Part C gates + counts
basis_dist, kind_dist = collections.Counter(), collections.Counter()
dec_status, dec14_status, dec16_status = collections.Counter(), collections.Counter(), collections.Counter()
def check_decider(cid, d, where):
    if not isinstance(d, dict) or set(d.keys()) != DECIDER_KEYS:
        fail(f"{cid}: decider at {where} has wrong keys", 'epistemic'); return
    if d['status'] not in DECIDER_STATUSES:
        fail(f"{cid}: decider at {where} bad status {d['status']!r}", 'epistemic')
    for k in DECIDER_KEYS - {'status'}:
        if not d.get(k):
            fail(f"{cid}: decider at {where} empty field {k}", 'epistemic')
for cid, (f, c) in concepts.items():
    b = c.get('ai_difference_basis')
    if b not in BASES:
        fail(f"{cid}: ai_difference_basis {b!r} missing/invalid", 'epistemic')
    else:
        basis_dist[b] += 1
        if b == 'none' and UNKNOWN_MARKER not in c.get('ai_experience', ''):
            fail(f"{cid}: basis none but ai_experience not marked UNKNOWN", 'epistemic')
    for ex in c.get('examples', []):
        k = ex.get('kind')
        if k not in ('discriminating', 'illustrative'):
            fail(f"{cid}: example missing/invalid kind {k!r}", 'epistemic')
        else:
            kind_dist[k] += 1
    for cc in c.get('common_confusions', []):
        d = cc.get('decider')
        if d is None:
            fail(f"{cid}: confusion entry lacks decider", 'epistemic')
        else:
            check_decider(cid, d, 'entry')
            if isinstance(d, dict):
                dec_status[d.get('status')] += 1
    if f.startswith('mtom-14') or f.startswith('mtom-16'):
        d = c.get('decider')
        tgt = dec14_status if f.startswith('mtom-14') else dec16_status
        if d is None:
            fail(f"{cid}: concept lacks concept-level decider (required lane)", 'epistemic')
        else:
            check_decider(cid, d, 'concept')
            if isinstance(d, dict):
                tgt[d.get('status')] += 1
print(f"ai_difference_basis: {dict(basis_dist)}")
print(f"example kinds: {dict(kind_dist)}")
print(f"entry-level deciders: {dict(dec_status)} (total {sum(dec_status.values())})")
print(f"mtom-14 concept-level deciders: {dict(dec14_status)}")
print(f"mtom-16 concept-level deciders: {dict(dec16_status)}")

# Part E gates: per-field UNKNOWN accounting + entry_status recomputation
tag_counts = collections.Counter()
ref_counts = collections.Counter()
entry_counts = collections.Counter()
iface_ids = {cid for cid in concepts if cid.startswith('mtom.interface.')}
for cid, (f, c) in concepts.items():
    ts = c.get('distinction_tag_status')
    if not isinstance(ts, dict) or set(ts.keys()) != DIST_KEYS:
        fail(f"{cid}: distinction_tag_status missing/incomplete", 'epistemic')
    else:
        for lens, v in ts.items():
            if v not in ('discriminated', 'tag_only'):
                fail(f"{cid}: tag status {lens}={v!r} invalid", 'epistemic')
            tag_counts[f'{lens}:{v}'] += 1
    refs = c.get('interface_convention_refs')
    imps = c.get('why_it_matters_for_interfaces', [])
    if not isinstance(refs, list) or len(refs) != len(imps):
        fail(f"{cid}: interface_convention_refs not parallel to implications", 'epistemic')
    else:
        for r in refs:
            if r != 'UNKNOWN' and r not in iface_ids:
                fail(f"{cid}: convention_ref {r!r} is not an mtom-13 concept id", 'referential')
            ref_counts['UNKNOWN' if r == 'UNKNOWN' else 'pointer'] += 1
    deciders = [cc.get('decider') for cc in c.get('common_confusions', []) if cc.get('decider')]
    if c.get('decider'):
        deciders.append(c['decider'])
    recomputed = 'decided' if (c.get('ai_difference_basis') != 'none'
                               and isinstance(refs, list) and all(r != 'UNKNOWN' for r in refs)
                               and isinstance(ts, dict) and all(v == 'discriminated' for v in ts.values())
                               and all(dd.get('status') == 'decided' for dd in deciders)) else 'undecided'
    if c.get('entry_status') != recomputed:
        fail(f"{cid}: entry_status {c.get('entry_status')!r} != recomputed {recomputed!r}", 'epistemic')
    entry_counts[c.get('entry_status')] += 1
print("Part E per-field counts (never blended):")
print(f"  ai_difference UNKNOWN (basis none): {basis_dist.get('none', 0)} of {len(concepts)} concepts")
for lens in sorted(DIST_KEYS):
    print(f"  distinction tag {lens}: discriminated {tag_counts[lens + ':discriminated']}, tag_only {tag_counts[lens + ':tag_only']}")
print(f"  convention_ref UNKNOWN: {ref_counts.get('UNKNOWN', 0)} of {sum(ref_counts.values())} interface implications")
print(f"  entry_status: {dict(entry_counts)}")

# Transformational integrity: index mirrors the files; new concepts carry invariants
idx_path = os.path.join(JSON_DIR, 'mtom-index.json')
if os.path.exists(idx_path):
    idx = json.load(open(idx_path))
    idx_ids = {c['id'] for c in idx.get('concepts', [])}
    if idx_ids != set(concepts):
        fail(f"index/file id mismatch: index-only {sorted(idx_ids - set(concepts))[:5]} file-only {sorted(set(concepts) - idx_ids)[:5]}",
             'transformational')
    if idx.get('total_concepts') != len(concepts):
        fail("index total_concepts does not match files", 'transformational')
    idx_status = {c['id']: c.get('entry_status') for c in idx.get('concepts', [])}
    for cid, (f, c) in concepts.items():
        if idx_status.get(cid) != c.get('entry_status'):
            fail(f"{cid}: index entry_status does not mirror file", 'transformational'); break
    print("index mirrors files OK")
else:
    fail("mtom-index.json missing", 'transformational')

print("\n=== THE FIVE INTEGRITIES ===")
for name in ('identity', 'semantic', 'referential', 'epistemic', 'transformational'):
    n = len(integrity_fails.get(name, []))
    print(f"  {name}: {'PASS' if n == 0 else f'FAIL ({n})'}")
print(f"\n=== RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failures) ===")
for m in fails:
    print("  FAIL:", m)
sys.exit(1 if fails else 0)
