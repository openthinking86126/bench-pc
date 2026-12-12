# Use a new folder containing copies of src, refs and licenses.
set -eu
mkdir -p frames logs portraits models clean release/copy proofs
bash src/compile.sh
bash src/prepare.sh
python3 src/sound.py
python3 src/film.py proof
python3 src/film.py
bash src/master.sh
bash src/cards.sh 1 2 3 4 5 6 7 8 9 10
python3 src/sheet.py final
blender -b --factory-startup --python-exit-code 1 -P src/audit.py -- --baked
python3 src/contacts.py
python3 src/package.py
blender -b src/Desktop.blend --python-exit-code 1 -P src/clearance.py
blender -b models/05-Z890-HERO.blend --python-exit-code 1 -P src/map-points.py
ffmpeg -v error -y -ss 6.5 -i release/07.mp4 -frames:v 1 -vf scale=1080:-2 -q:v 2 proofs/usb.jpg
python3 src/index.py
