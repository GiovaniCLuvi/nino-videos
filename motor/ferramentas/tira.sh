# tira.sh video t0 dur passo colunas linhas largura saida : quadros reais do video, em ordem
ffmpeg -v error -y -ss $2 -t $3 -i $1 -vf "fps=1/$4,scale=$7:-1,drawtext=text='%{pts\:flt\:$2}':fontsize=15:fontcolor=red:x=3:y=3,tile=$5x$6" -frames:v 1 -q:v 3 $8
