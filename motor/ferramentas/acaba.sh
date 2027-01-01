# acaba.sh entrada.mp4 saida.mp4 [saturacao] [LUFS] : cor mais viva, cor marcada como bt709 e voz na altura dos outros videos do TikTok
set -e; I=$1; O=$2; S=${3:-1.22}; L=${4:--14}; T=/tmp/acaba; mkdir -p $T; A=$T/$(basename "$O" .mp4).wav
ffmpeg -v error -y -i "$I" -vn -af "highpass=f=70,equalizer=f=3000:t=q:w=1.1:g=2,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=110:knee=4:makeup=1" -ar 48000 $A
M=$(ffmpeg -hide_banner -nostats -i $A -af ebur128=framelog=quiet -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(($L)-($M)+.35,2))")
ffmpeg -v error -y -i "$I" -i $A -map 0:v -map 1:a -vf "eq=saturation=$S,scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p" -af "volume=${G}dB,aresample=192000,alimiter=limit=0.82:attack=3:release=60:level=false,aresample=44100" -ar 44100 -c:v libx264 -preset medium -crf 20 -maxrate 3200k -bufsize 6400k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart "$O"
echo "ganho $G dB"
