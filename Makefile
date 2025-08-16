.PHONY: install test run-sim api train

install:
	python -m pip install -r requirements.txt

test:
	python -m pytest -q

run-sim:
	python scripts/run_simulator.py

api:
	cd src/api && uvicorn app:app --reload --port 8000

train:
	python src/ml/train.py configs/default.yaml
