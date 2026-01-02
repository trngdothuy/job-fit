
***SET UP
export PYTHONPATH=.
source venv/bin/activate
python test_ai.py
python cli/main.py analyze cv.txt job.txt
python cli/main.py cover cv.pdf job.txt
