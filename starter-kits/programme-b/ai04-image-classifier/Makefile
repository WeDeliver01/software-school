PY ?= python
CONFIG ?= configs/baseline.yaml
RUN ?= models/baseline
SPLIT ?= val

.PHONY: setup data data-synthetic train evaluate export serve bench test docker

setup:
	$(PY) -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
	$(PY) -m pip install -e ".[dev]"

data:            ## licensed photos (URL from the course team)
	$(PY) scripts/download_data.py

data-synthetic:  ## procedural stand-in images, for smoke tests and CI
	$(PY) scripts/download_data.py --synthetic

train:
	$(PY) -m classifier.train --config $(CONFIG)

evaluate:
	$(PY) -m classifier.evaluate $(RUN) --split $(SPLIT)

export:
	$(PY) -m classifier.export $(RUN)

serve:
	MODEL_DIR=$(RUN) $(PY) -m uvicorn --factory classifier.service.app:create_app --app-dir src --host 0.0.0.0 --port 8000

bench:
	$(PY) scripts/benchmark.py --model-dir $(RUN) --requests 200

test:
	$(PY) -m pytest -q

docker:
	docker build --build-arg MODEL_DIR=$(RUN) -t product-classifier .
