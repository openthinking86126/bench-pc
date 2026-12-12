#!/usr/bin/env bash
# Run in a disposable build directory with the source tree and asset pack.
set -eu
mkdir -p frames clean logs proofs portraits models release
bash src/compile.sh
bash src/prepare.sh
python3 src/contacts.py
blender -b src/Desktop.blend --python-exit-code 1 -P src/clearance.py
blender -b --factory-startup --python-exit-code 1 -P src/audit.py -- --baked
python3 src/sound.py
python3 src/film.py proof
python3 - <<'PY'
import json, subprocess
for flavor in ['raw','rel']:
    movie='proofs/transition-'+flavor+'.mp4'
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie]))
    v,a=info['streams']
    assert (v['width'],v['height'],v['nb_frames'],a['channels'])==(1920,1080,'48',2)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',movie,'-f','null','-'],check=True)
    print(movie,'verified')
PY
