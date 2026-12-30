set -e
! cmp -s AkuruLuma098-Regular.ttf unspaced.ttf || exit 2
(python pages.py >pages.log && python grid.py >gridlog && convert *Highlighted.png -resize 620 final.png) & a=$!
python sweep.py >mixfinal.log & b=$!
(python test.py && python verify.py && python contacts.py) >checkfinal.log
wait $a
wait $b
cat checkfinal.log mixfinal.log >results.txt
tail -4 results.txt
cat pages.log
