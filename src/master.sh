set -eu
python3 src/reel.py
python3 src/verify.py > logs/test.log 2>&1 &
pid=$!
python3 src/verify.py reel > logs/reel.log 2>&1
python3 src/cables.py > logs/cables.log 2>&1
wait "$pid"
