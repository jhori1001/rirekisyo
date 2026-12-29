#!/bin/bash
# 裏で書き出して、終わったら確認用の画像まで作る。進み具合は work/render_<ID>.log(最後に LOOK と出たら終わり)
cd "$(dirname "$0")/.." && mkdir -p work && P=$1
(setsid nohup bash -c "python run.py run $P --from factcheck; echo ENDX; python tools/look.py $P; echo LOOK" > work/render_$P.log 2>&1 < /dev/null &)
