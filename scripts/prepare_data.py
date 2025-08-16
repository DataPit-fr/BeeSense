# Exemple: convertir JSON-lines en Parquet
import pathlib, json
import pandas as pd
p = pathlib.Path('data/raw/sensors.jsonl')
out = pathlib.Path('data/processed/sensors.parquet')
if p.exists():
    lines = [json.loads(l) for l in p.read_text().splitlines()]
    pd.DataFrame(lines).to_parquet(out)
    print('Wrote', out)
else:
    print('No raw data found')
