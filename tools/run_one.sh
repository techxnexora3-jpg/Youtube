#!/bin/bash
# usage: run_one.sh <slug>
S=/tmp/claude-0/s/138717735210; D=$S/batchN/$1
python3 -I $S/tts/gen.py $S/tts am_michael 1.25 $D/vo $D/config.json > $D/vo_durations.txt 2>&1 || exit 1
TOTAL=$(awk '{print $NF}' $D/vo_durations.txt | tail -1)
python3 -c "import sys; t=float('$TOTAL'); sys.exit(0 if t<=29.3 else 3)" || { echo "TOO LONG $TOTAL" > $D/status; exit 3; }
(cd $D && python3 $S/scratchpad/make_short.py config.json && python3 $S/scratchpad/make_thumb_v.py config.json) > $D/render.log 2>&1 && echo "OK $TOTAL" > $D/status || echo "FAIL" > $D/status
