set -eu
blender -b src/Desktop.blend --python-exit-code 1 -P src/motion.py > logs/motion.log 2>&1
blender -b src/Bench-PC.blend --python-exit-code 1 -P src/bake.py > logs/bake.log 2>&1
