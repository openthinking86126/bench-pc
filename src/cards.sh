set -eu
blender -b --factory-startup --python-exit-code 1 -P src/portraits.py -- "$@"
