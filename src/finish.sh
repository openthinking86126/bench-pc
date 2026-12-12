set -eu
python3 src/film.py "$@"
bash src/master.sh
