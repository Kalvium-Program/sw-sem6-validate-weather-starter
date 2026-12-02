# Validation practice: weather (worked example)

Needs Python 3.12 or newer. Everything runs on your laptop.

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python validate_weather.py data/weather_2026-03_good.csv
python validate_weather.py data/weather_2026-03_renamed.csv
```

Results are written to `output/accepted.csv` and `output/quarantine.csv`.
