install:
	pip install -e ".[dev]"

test:
	pytest -q

demo:
	plf run cases/chain-demo.yaml --out artifacts/chain-demo

lint:
	ruff check .
