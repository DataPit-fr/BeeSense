"""Simulateur de capteurs BeeSense — écrit des événements JSON-lines dans data/raw."""
import time, random, json, pathlib, argparse
from datetime import datetime

def generate_sample():
    return {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "temperature_c": round(20 + random.uniform(-5,5),2),
        "humidity_pct": round(50 + random.uniform(-20,20),2),
        "weight_kg": round(30 + random.uniform(-3,3),2),
        "sound_rms": round(random.random(),4),
        "event": "none" if random.random()>0.95 else "buzzing"
    }

def main(out='data/raw/sensors.jsonl', n=100, delay=0.05):
    p = pathlib.Path(out)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('a', encoding='utf-8') as f:
        for _ in range(n):
            s = generate_sample()
            f.write(json.dumps(s) + '\n')
            print(s)
            time.sleep(delay)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='data/raw/sensors.jsonl')
    ap.add_argument('--n', type=int, default=100)
    ap.add_argument('--delay', type=float, default=0.05)
    args = ap.parse_args()
    main(args.out, args.n, args.delay)
