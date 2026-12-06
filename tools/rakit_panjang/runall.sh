cd /tmp/w
python3 prep.py $(cat a.txt) > prepA.log 2>&1 &
python3 prep.py $(cat b.txt) > prepB.log 2>&1 &
wait
python3 assemble.py > asm.log 2>&1
python3 final.py > final.log 2>&1
ffmpeg -v error -y -i final.mp4 -c:v libx264 -crf 25 -preset fast -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart ringan.mp4 > ringan.log 2>&1
echo DONE > done.flag
