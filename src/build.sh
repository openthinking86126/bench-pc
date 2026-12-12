set -eu
blender -b --factory-startup --python-exit-code 1 -P src/model.py > logs/model.log 2>&1 || { tail -22 logs/model.log; exit 1; }
blender -b src/Desktop.blend --python-exit-code 1 -P src/metrics.py
blender -b src/Desktop.blend --python-exit-code 1 -P src/check.py >logs/check.log 2>&1
