# One command per step. Pin exact versions in a lock file once your
# dependencies settle (for example: uv lock, or pip freeze > requirements.lock).
PY ?= python
AS_OF ?= 2026-03-01

.PHONY: setup train test serve batch monitor docker

setup:
	$(PY) -m pip install -e ".[dev]"

train:
	$(PY) -m churn.train

test:
	$(PY) -m pytest -q

serve:
	$(PY) -m uvicorn churn.api:app --app-dir src --host 0.0.0.0 --port 8000

batch:
	$(PY) -m churn.batch --as-of $(AS_OF)

monitor:
	$(PY) -m churn.monitor

docker:
	docker build -t churn-service .
