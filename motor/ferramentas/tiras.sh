#!/bin/bash
# tiras.sh video saida.jpg largura "t0 dur passo colunas" ... : varias tiras de quadros reais, uma embaixo da outra
v=$1; o=$2; l=$3; shift 3; i=0; r=/tmp/tiras_$$; mkdir -p $r
for q in "$@"; do set -- $q; bash /root/w/my/tira.sh $v $1 $2 $3 $4 1 $l $r/$(printf %02d $i).jpg & i=$((i+1)); done; wait
python3 - $o $r <<'P'
import sys,glob
from PIL import Image
ims=[Image.open(f) for f in sorted(glob.glob(sys.argv[2]+"/*.jpg"))]; W=max(i.width for i in ims); H=sum(i.height for i in ims); S=Image.new("RGB",(W,H)); y=0
for i in ims: S.paste(i,(0,y)); y+=i.height
S.save(sys.argv[1],quality=88); print(S.size)
P
rm -rf $r
