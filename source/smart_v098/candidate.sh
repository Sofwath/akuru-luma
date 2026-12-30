set -e
python draw.py
cp unspaced.ttf AkuruLuma098-Regular.ttf
python contacts.py >contacts.log &
python verify.py &
python diagnose.py >diag.log
wait
