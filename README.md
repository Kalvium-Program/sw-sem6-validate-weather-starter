# Validation practice: weather (worked example)

Needs Python 3.12 (the course pins 3.12; see `.python-version`). Everything runs on your laptop.

```bash
python3.12 -m venv .venv          # Windows: py -3.12 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python validate_weather.py data/weather_2026-03_good.csv
python validate_weather.py data/weather_2026-03_renamed.csv
```

Results are written to `output/accepted.csv` and `output/quarantine.csv`.

Empty files, header-only files, and CSV parse errors are rejected before output files are written. Rejection preserves any existing output from an earlier run. Counts are reconciled before writing accepted and quarantine files.
A blank or whitespace-only `STATION` quarantines just that row. A missing `STATION` column rejects the file.
