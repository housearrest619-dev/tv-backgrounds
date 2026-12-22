set -e
D=$1; OUT=$2
cd /tmp/claude-0/s/498530263443/scratchpad/$D
export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt
python3 -I -c "
import json,subprocess,os
N=json.load(open('narr.json'))
for k,t in N.items():
    subprocess.run(['/tmp/claude-0/s/498530263443/scratchpad/vtts/bin/edge-tts','--proxy',os.environ['HTTPS_PROXY'],'--voice','en-GB-SoniaNeural','--rate=-5%','--text',t,'--write-media',k+'.mp3'],check=True,timeout=90)
"
: > l.txt
for f in s*.png; do k=${f%.png}
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $k.mp3); t=$(python3 -c "print($d+0.8)")
 ffmpeg -y -v error -loop 1 -i $k.png -i $k.mp3 -af apad=pad_dur=0.8 -t $t -c:v libx264 -preset veryfast -tune stillimage -pix_fmt yuv420p -r 15 -c:a aac -b:a 128k $k.mp4
 echo "file '$k.mp4'" >> l.txt
done
ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy -movflags +faststart $OUT.mp4
ffmpeg -y -v error -i s01.png -vf scale=640:-1 -q:v 4 $OUT.jpg
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT.mp4
