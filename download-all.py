"""Download published MaMI packages, verify hashes and join multipart archives."""
import argparse, hashlib, json, pathlib, shutil, urllib.request
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--specimen')
args = parser.parse_args()
base = pathlib.Path(__file__).resolve().parent
manifest = json.loads((base / 'downloads.json').read_text(encoding='utf-8'))
target = base / 'mami-downloads'
target.mkdir(exist_ok=True)
def sha(file):
    h = hashlib.sha256()
    with file.open('rb') as src:
        for b in iter(lambda: src.read(1024*1024), b''): h.update(b)
    return h.hexdigest()
for p in manifest['packages']:
    if args.specimen and p['specimenId'] != args.specimen: continue
    assets = p.get('assets', [])
    if not assets: continue
    files = []
    for a in assets:
        if pathlib.Path(a['name']).name != a['name']: raise ValueError('Unsafe filename')
        if not a['url'].startswith('https://github.com/'): raise ValueError('Unexpected download host')
        file = target / a['name']
        if not file.exists() or file.stat().st_size != a['bytes'] or sha(file) != a['sha256']:
            tmp = file.with_name(file.name + '.partial')
            print('Downloading', a['name'], flush=True)
            with urllib.request.urlopen(a['url']) as src, tmp.open('wb') as dst: shutil.copyfileobj(src, dst)
            if tmp.stat().st_size != a['bytes'] or sha(tmp) != a['sha256']: raise ValueError('Checksum mismatch: '+a['name'])
            tmp.replace(file)
        files.append(file)
    if len(files) > 1:
        joined = target / (p['assetStem'] + '.tar.gz')
        tmp = joined.with_name(joined.name + '.partial')
        with tmp.open('wb') as dst:
            for file in files:
                with file.open('rb') as src: shutil.copyfileobj(src, dst)
        tmp.replace(joined)
        print('Ready to extract:', joined)
    else: print('Ready to extract:', files[0])
