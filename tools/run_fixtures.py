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
  artefacts in the tree: seven.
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
}

COMMITTED_PATH = {'fixture-fabricated-footprints', 'fixture-mutated-trace-replay',
                  'fixture-footprints-replay-pass',
                  'fixture-inconsequential-mutation-pass',
                  'fixture-missing-footprints-artefact',
                  'fixture-validator-version-mismatch',
                  'fixture-analysis-mutated-trace-replay',
                  'fixture-analysis-fabricated-verdict-replay'}
DIRECT = {'fixture-freshness-skip-reported'}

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

results = {}
tmp = tempfile.mkdtemp(prefix='mtom-fixtures-v28-')
for name in sorted(EXPECTED):
    exp, needle = EXPECTED[name]
    fixdir = os.path.join(FIX, name)
    if name in MAJOR_BUMP:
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
