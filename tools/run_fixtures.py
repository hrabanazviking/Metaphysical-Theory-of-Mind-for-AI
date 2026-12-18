#!/usr/bin/env python3
"""Run the corpus validator over all fixtures and record outcomes to
tools/fixture-results.json. Each defect fixture must FAIL with its named
defect in the output; each positive fixture must PASS.

This runner lives ON-TREE (tools/, beside the validator) since the
round-58 mend: the tamper proof for the analysis-replay negative
controls is part of the corpus's own instrument, not an off-tree work
script. It supersedes work/run_fixtures_v27.py.

Modes:
- COMMITTED_PATH fixtures carry their own committed
  evaluation-footprints.json in their fixture directory and run
  single-phase against their own trees. Since round 58 this set
  includes the three artefact-defect fixtures
  (fixture-validator-version-mismatch,
  fixture-analysis-mutated-trace-replay,
  fixture-analysis-fabricated-verdict-replay): their defects live in
  their committed artefacts, so they calibrate STANDALONE — a bare
  `python3 tools/validate_corpus.py tools/fixtures/<name>` exits 1
  with the named defect, no runner mediation. Committed fixture
  artefacts in the tree: ten (round 59 added the three
  unmatched-conditions audit fixtures).
- DIRECT fixtures run single-phase with no MTOM_FOOTPRINTS_IN — the
  freshness skip must be REPORTED (fixture-freshness-skip-reported).
- MUTATED_ON_DEMAND fixtures are clean corpora run in two phases: a
  generation run writes faithful footprints to a temp file (asserted
  PASS — the corpus is clean), the runner then mutates exactly the
  named field of that temp artefact, and the verdict run replays from
  it (MTOM_FOOTPRINTS_IN). No artefact is ever committed for these.
- MAJOR_BUMP fixtures pin the invariants gate across a major-version
  bump: the fixture is copied to a temp tree with its version stamps
  bumped to the named major, and run under a temp copy of the
  validator whose EXPECTED_VERSION is bumped to match — so the only
  failure available to it is the gate itself.
- SHIPPED_BUMP (round 59, item 4): a fixture tree that genuinely
  carries the next major's stamps in its own files, run DIRECT under
  the shipped validator as-is — no rewritten copy — so the run must
  surface BOTH the version-mismatch failures and the invariants gate
  in one pass (mismatch is collected, never fatal).
- DECLARATION_SENSITIVITY (round 59, item 1(d)): not a directory. The
  main corpus tree is copied to a temp tree and its declaration
  (mtom-00) corrupted three ways, one copy each — a pattern's
  declaration dropped (ternary_directions), a break-decider role
  renamed, the split_rule emptied — and the shipped validator must
  FAIL on every corrupted copy while PASSing the uncorrupted control.
  The corpus itself is never corrupted in place.
- all other fixtures use the on-demand two-phase road.
No fixture run ever writes into a fixture tree or the main corpus."""
import json, os, shutil, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
VAL = os.path.join(BASE, 'validate_corpus.py')
FIX = os.path.join(BASE, 'fixtures')

EXPECTED = {
    'fixture-cycle': ('FAIL', 'presupposes CYCLE'),
    'fixture-sink': ('FAIL', 'non-schema->schema edge not allowed'),
    'fixture-self-certified-tag': ('FAIL', 'must resolve discriminator'),
    'fixture-vacuous-pass': ('FAIL', 'empty decider set AND no decider_absent_reason'),
    'fixture-folded-dispute': ('FAIL', 'decider:disputed'),
    'fixture-asymmetry': ('FAIL', 'manifests_as ASYMMETRY VIOLATION'),
    'fixture-missing-coverage': ('FAIL', 'missing coverage'),
    'fixture-stale-semantics': ('FAIL', 'stale validator'),
    'fixture-co-constitutes-pass': ('PASS', None),
    'fixture-mislabel-distinction': ('FAIL', '!= recomputed'),
    'fixture-mislabel-observable': ('FAIL', 'observable_kind'),
    'fixture-mislabel-citation': ('FAIL', 'does not resolve'),
    'fixture-absent-reason-pass': ('PASS', None),
    'fixture-absent-reason-boilerplate': ('FAIL', 'boilerplate'),
    'fixture-absent-reason-wrong-count': ('FAIL', 'covers_count is'),
    'fixture-fabricated-citation': ('FAIL', 'does not appear in its named source'),
    'fixture-shuffled-rules-pass': ('PASS', None),
    'fixture-near-miss-poles': ('FAIL', '!= recomputed'),
    'fixture-discriminating-construction-pass': ('PASS', None),
    'fixture-relational-no-break-decider': ('FAIL', 'break-decider'),
    'fixture-level-after-verdict': ('FAIL', 'level-declared-before-removal'),
    'fixture-swapped-poles': ('FAIL', '!= recomputed'),
    'fixture-vacuous-probes': ('FAIL', 'uncovered clause'),
    'fixture-word-boundary-artefact-pass': ('PASS', 'RESULT: PASS'),
    'fixture-footprints-replay-pass': ('PASS', 'footprint replay (corpus artefact): 4/4'),
    'fixture-fabricated-footprints': ('FAIL', 'does not reconstruct'),
    'fixture-missing-footprints-artefact': ('FAIL', 'no committed evaluation-footprints artefact'),
    'fixture-analysis-unmirrored-mutual': ('FAIL', 'requires its edge'),
    'fixture-declaration-missing-mode': ('FAIL', 'do not equal the implemented MATCH_MODES'),
    'fixture-probe-unknown-clause': ('FAIL', 'unknown clause'),
    'fixture-mutated-trace-replay': ('FAIL', 'does not reconstruct'),
    'fixture-declaration-split-moved': ('FAIL', 'do not equal the implemented certifying constructions'),
    'fixture-neither-forbids-edge': ('FAIL', 'forbids the edges it denies'),
    'fixture-analysis-failed-form-replay': ('FAIL', 'fails its own replay'),
    'fixture-version-stamp-mismatch': ('FAIL', 'version stamp is'),
    'fixture-inconsequential-mutation-pass': ('PASS', 'footprint replay (corpus artefact): 4/4'),
    # v2.7 additions
    'fixture-current-version-no-invariants': ('FAIL', 'carries no invariants'),
    'fixture-neither-three-subjects': ('FAIL', 'forbids the edges it denies'),
    'fixture-neither-one-subject': ('FAIL', 'forbids the edges it denies'),
    'fixture-freshness-skip-reported': ('PASS', 'freshness-skip-reported'),
    # round-58 mend: the three artefact-defect fixtures now carry
    # committed artefacts and calibrate standalone (COMMITTED_PATH).
    'fixture-validator-version-mismatch': ('FAIL', 'run (validator version'),
    'fixture-analysis-mutated-trace-replay': ('FAIL', 'does not reconstruct'),
    'fixture-analysis-fabricated-verdict-replay': ('FAIL', 'does not reconstruct'),
    # round-58 additions
    'fixture-analysis-unrecognized-verdict-replay': ('FAIL', 'reported as untraced'),
    'fixture-next-major-no-invariants': ('FAIL', 'carries no invariants'),
    # round-59 additions — item 2: the unmatched-conditions audit,
    # one fixture per registered rejection (COMMITTED_PATH artefacts).
    'fixture-unmatched-pattern-outside-recognizer': ('FAIL', 'outside the recognizer set'),
    'fixture-unmatched-break-decider-satisfied': ('FAIL', 'matched, not unmatched'),
    'fixture-unmatched-empty-list-asserted': ('FAIL', 'empty condition list asserted as present'),
    # item 3: the gate names the offending stamp (v2.5, not the first
    # token v2.0 the provenance carries first).
    'fixture-invariants-offending-stamp-named': ('FAIL', 'names v2.5'),
    # item 4: the bump on the shipped validator — both failures in
    # one run, the 3.0 genuinely carried by the tree's own stamps.
    'fixture-next-major-shipped-validator': ('FAIL', ['version stamp is',
                                                      'carries no invariants',
                                                      'names v3.0']),
    # item 1(d): declaration sensitivity — the entry PASSES when the
    # control passes and all three corruptions are caught.
    'fixture-declaration-sensitivity': ('PASS', ['ternary_directions',
                                                 'break-decider',
                                                 'split_rule']),
}

COMMITTED_PATH = {'fixture-fabricated-footprints', 'fixture-mutated-trace-replay',
                  'fixture-footprints-replay-pass',
                  'fixture-inconsequential-mutation-pass',
                  'fixture-missing-footprints-artefact',
                  'fixture-validator-version-mismatch',
                  'fixture-analysis-mutated-trace-replay',
                  'fixture-analysis-fabricated-verdict-replay',
                  # round 59, item 2: artefact-defect fixtures whose
                  # defects live in their committed artefacts.
                  'fixture-unmatched-pattern-outside-recognizer',
                  'fixture-unmatched-break-decider-satisfied',
                  'fixture-unmatched-empty-list-asserted'}
DIRECT = {'fixture-freshness-skip-reported',
          # round 59, item 4: the shipped validator, as-is, on a tree
          # that genuinely carries 3.0 stamps.
          'fixture-next-major-shipped-validator'}

def _mutate_analysis_verdict_unrecognized(path):
    art = json.load(open(path))
    done = False
    for tr in art['constitution']:
        if tr.get('kind') == 'constitution_analysis':
            # A verdict string no hypothesis pattern recognizes: under
            # the v2.7 replay this footprint was silently skipped and
            # the run passed; the round-58 mend must report it as
            # untraced and fail.
            tr['verdict'] = 'z_unfalsifiable_harmony'
            done = True
    assert done, "no analysis trace found"
    json.dump(art, open(path, 'w'), indent=1)

MUTATED_ON_DEMAND = {
    'fixture-analysis-unrecognized-verdict-replay':
        _mutate_analysis_verdict_unrecognized,
}

# fixture name -> the major version its stamps and the validator's
# EXPECTED_VERSION are bumped to for the pin run.
MAJOR_BUMP = {'fixture-next-major-no-invariants': '3.0'}

def _run_major_bump(name, bumped, tmp):
    src = os.path.join(FIX, name)
    fixdir = os.path.join(tmp, name)
    shutil.copytree(src, fixdir)
    for fn in os.listdir(fixdir):
        if fn.endswith('.json'):
            p = os.path.join(fixdir, fn)
            t = open(p).read()
            n = t.count('"version": "2.7"')
            assert n >= 1, f"{name}/{fn}: no 2.7 stamp to bump"
            open(p, 'w').write(t.replace('"version": "2.7"',
                                         f'"version": "{bumped}"'))
    val_src = open(VAL).read()
    needle = "EXPECTED_VERSION = '2.7'"
    assert val_src.count(needle) == 1, "validator stamp line not unique"
    bumped_val = os.path.join(tmp, 'validate_corpus_bumped.py')
    open(bumped_val, 'w').write(
        val_src.replace(needle, f"EXPECTED_VERSION = '{bumped}'"))
    env = dict(os.environ,
               MTOM_FOOTPRINTS_OUT=os.path.join(tmp, name + '.scratch.json'))
    env.pop('MTOM_FOOTPRINTS_IN', None)
    return subprocess.run([sys.executable, bumped_val, fixdir],
                          capture_output=True, text=True, env=env)

def _run_declaration_sensitivity(tmp):
    """Round 59, item 1(d): the declaration is a shared input — prove
    the derivations are sensitive to its CONTENT. Copy the main corpus
    tree, corrupt the declaration (mtom-00) three ways on three
    copies, and require the shipped validator to FAIL on every
    corrupted copy and PASS on the uncorrupted control. The corpus
    itself is never corrupted in place."""
    main_json = os.path.join(BASE, '..', 'json')
    lines = []

    def _run(tag, corrupt=None):
        dst = os.path.join(tmp, 'ds-' + tag)
        shutil.copytree(main_json, dst)
        if corrupt:
            p = os.path.join(dst, 'mtom-00-schema-and-ontology.json')
            d = json.load(open(p))
            corrupt(d)
            json.dump(d, open(p, 'w'), indent=1)
        env = dict(os.environ,
                   MTOM_FOOTPRINTS_OUT=os.path.join(tmp, f'ds-{tag}.fp.json'))
        env.pop('MTOM_FOOTPRINTS_IN', None)
        return subprocess.run([sys.executable, VAL, dst],
                              capture_output=True, text=True, env=env)

    def _eval_sem(d):
        for c in d['concepts']:
            if c['id'] == 'mtom.schema.evaluator-semantics':
                return c['evaluator_semantics']
        raise AssertionError('evaluator-semantics not found')

    def _corrupt_a(d):
        # Drop a pattern id from the recognizer set: remove the
        # declaration that carries 'by_third'.
        del _eval_sem(d)['constitution_evaluation']['ternary_directions']

    def _corrupt_b(d):
        # Rename a break_decider role in the declaration.
        for c in d['concepts']:
            if c['id'] == 'mtom.schema.constitution-removal-test':
                inv = c['invariants']
                for i, s in enumerate(inv):
                    if 'break-decider' in s:
                        assert 'a case where' in s
                        inv[i] = s.replace('a case where', 'a scenario where')
                        return
        raise AssertionError('break-decider invariant not found')

    def _corrupt_c(d):
        # Empty the split_rule.
        _eval_sem(d)['distinction_certification']['split_rule'] = ''

    ok = True
    control = _run('control')
    lines.append(f"declaration sensitivity control: "
                 f"{'PASS' if control.returncode == 0 else 'FAIL'}")
    if control.returncode != 0:
        ok = False
        lines.append(control.stdout)
    for tag, corrupt, marker in (('a', _corrupt_a, 'ternary_directions'),
                                 ('b', _corrupt_b, 'break-decider'),
                                 ('c', _corrupt_c, 'split_rule')):
        r = _run(tag, corrupt)
        caught = r.returncode != 0 and marker in r.stdout
        lines.append(f"declaration sensitivity corruption-{tag} "
                     f"({marker}): {'caught' if caught else 'NOT CAUGHT'}")
        for line in r.stdout.splitlines():
            if 'FAIL:' in line and marker.split('_')[0] in line:
                lines.append('    ' + line.strip())
        if not caught:
            ok = False
            lines.append(r.stdout)
    class _R:
        pass
    res = _R()
    res.returncode = 0 if ok else 1
    res.stdout = '\n'.join(lines)
    return res

results = {}
tmp = tempfile.mkdtemp(prefix='mtom-fixtures-v29-')
for name in sorted(EXPECTED):
    exp, needle = EXPECTED[name]
    fixdir = os.path.join(FIX, name)
    if name == 'fixture-declaration-sensitivity':
        r = _run_declaration_sensitivity(tmp)
    elif name in MAJOR_BUMP:
        r = _run_major_bump(name, MAJOR_BUMP[name], tmp)
    elif name in COMMITTED_PATH or name in DIRECT:
        env = dict(os.environ,
                   MTOM_FOOTPRINTS_OUT=os.path.join(tmp, name + '.scratch.json'))
        env.pop('MTOM_FOOTPRINTS_IN', None)
        r = subprocess.run([sys.executable, VAL, fixdir],
                           capture_output=True, text=True, env=env)
    else:
        gen = os.path.join(tmp, name + '.generated.json')
        env = dict(os.environ, MTOM_FOOTPRINTS_OUT=gen)
        env.pop('MTOM_FOOTPRINTS_IN', None)
        g = subprocess.run([sys.executable, VAL, fixdir],
                           capture_output=True, text=True, env=env)
        assert os.path.isfile(gen), f"{name}: generation run wrote no footprints"
        if name in MUTATED_ON_DEMAND:
            assert g.returncode == 0, \
                f"{name}: clean corpus did not PASS its generation run:\n{g.stdout}"
            MUTATED_ON_DEMAND[name](gen)
        env = dict(os.environ, MTOM_FOOTPRINTS_IN=gen,
                   MTOM_FOOTPRINTS_OUT=os.path.join(tmp, name + '.scratch.json'))
        r = subprocess.run([sys.executable, VAL, fixdir],
                           capture_output=True, text=True, env=env)
    got = 'PASS' if r.returncode == 0 else 'FAIL'
    if isinstance(needle, list):
        needle_found = all(n in r.stdout for n in needle)
    else:
        needle_found = (needle in r.stdout) if needle else None
    ok = (got == exp) and (needle_found in (True, None))
    results[name] = {'expected': exp, 'got': got, 'needle': needle,
                     'needle_found': needle_found, 'ok': ok}
    print(f"{name}: expected {exp}, got {got}, needle_found={needle_found} -> {'OK' if ok else 'MISMATCH'}")
    if not ok:
        for line in r.stdout.splitlines():
            if 'FAIL:' in line or 'RESULT' in line:
                print('   ', line)
json.dump(results, open(os.path.join(BASE, 'fixture-results.json'), 'w'), indent=1)
bad = [n for n, v in results.items() if not v['ok']]
print(f"\n{len(results) - len(bad)}/{len(results)} fixtures calibrated")
sys.exit(1 if bad else 0)
