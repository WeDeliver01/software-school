# Inference image: ONNX Runtime only, no PyTorch.
# Build after exporting:  make export RUN=models/<run> && make docker RUN=models/<run>
FROM python:3.12-slim

ARG MODEL_DIR=models/baseline
WORKDIR /app
COPY requirements-serve.txt .
RUN pip install --no-cache-dir -r requirements-serve.txt
COPY src/classifier/__init__.py src/classifier/labels.py src/classifier/preprocess.py src/classifier/
COPY src/classifier/service/ src/classifier/service/
COPY ${MODEL_DIR}/model.onnx ${MODEL_DIR}/model.json model/

ENV MODEL_DIR=/app/model PYTHONPATH=/app/src ORT_THREADS=2
EXPOSE 8000
USER nobody
CMD ["uvicorn", "--factory", "classifier.service.app:create_app", "--host", "0.0.0.0", "--port", "8000"]
