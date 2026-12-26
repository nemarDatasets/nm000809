"""Reproduce the BIDS-NIRS conversion using the bundled inputs and source files."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
import zipfile, re
meas = {'recordings': []}
for group, expected in [('SNHL', 50), ('TD', 60)]:
    archive = group + '_nirs.zip'
    with zipfile.ZipFile(os.path.join(src, archive)) as z:
        items = [i for i in z.infolist() if re.fullmatch(group + r'_nirs/sub[0-9]+[.]nirs', i.filename)]
        if len(set(i.filename for i in items)) != expected or len(items) != expected:
            raise ValueError('Unexpected Dryad recording count in ' + archive)
        for item in items:
            meas['recordings'].append(dict(format='nirs', path=archive + '!' + item.filename, size=item.file_size, fp=None))

C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
