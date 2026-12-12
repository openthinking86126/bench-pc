set -eu
bash src/build.sh
bash src/animate.sh
python3 src/cameras.py
python3 src/titles.py
python3 src/previews.py revised 42
