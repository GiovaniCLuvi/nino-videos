# comparar.sh antigo.mp4 novo.mp4 vitinho.mp4 saida.mp4 [segundos=71.7] : tres colunas com titulo; o som e o do video novo
set -e
F=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf; S=${5:-71.7}
L(){ echo "[$1:v]setpts=PTS-STARTPTS,fps=30,scale=632:1124:flags=lanczos,setsar=1,pad=640:1240:4:110:color=0x14141c,drawtext=fontfile=$F:text='$2':fontsize=46:fontcolor=$3:x=(w-tw)/2:y=34[$4]"; }
ffmpeg -y -v error -t $S -i "$1" -t $S -i "$2" -t $S -i "$3" -filter_complex "$(L 0 'NINO ANTIGO' white a);$(L 1 'NINO NOVO' 0xFFD54A b);$(L 2 'VITINHO' white c);[a][b][c]hstack=3[v]" -map "[v]" -map 1:a -c:v libx264 -preset faster -crf 23 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$4"
ls -la "$4"
