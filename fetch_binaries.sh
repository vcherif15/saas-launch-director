#!/bin/sh
# Fonts, props, example footage and starter films ship in the release ZIP.
set -e
cd "$(dirname "$0")"
URL="https://github.com/vcherif15/saas-launch-director/releases/download/v1.0/saas-launch-director-final.zip"
curl -L -o /tmp/saas-launch-director-final.zip "$URL"
python3 - <<'PY'
import zipfile
z = zipfile.ZipFile('/tmp/saas-launch-director-final.zip')
for n in z.namelist():
    if n.endswith('/'):
        continue
    rel = n.split('/', 1)[1] if '/' in n else n
    try:
        z.read(n).decode('utf-8')
        continue  # text already in the repo
    except UnicodeDecodeError:
        pass
    import os
    os.makedirs(os.path.dirname(rel) or '.', exist_ok=True)
    open(rel, 'wb').write(z.read(n))
    print('fetched', rel)
PY
echo "binaries in place"
