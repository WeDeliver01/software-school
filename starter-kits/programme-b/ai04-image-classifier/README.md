# AI 04 project: product image classifier

Starter repository for the AI 04 module project. Sellers on an online marketplace upload product
photos; your model suggests one of six categories (books, clothing, electronics, furniture,
kitchenware, toys), flags low-confidence photos for human review, and runs as a CPU inference
service with a p95 latency under 150 ms.

Read the full brief and rubric in the module document, section 5. This README covers the code.

## Set up

```bash
python -m venv .venv && source .venv/bin/activate
make setup          # CPU builds of torch and torchvision, then this package
```

## Get the data

```bash
make data           # licensed product photos
```

The download URL and checksum come with the project brief. Put them in `scripts/dataset.json`, or set
`DATASET_URL` and `DATASET_SHA256`. The script checks the checksum, refuses unsafe paths in the
archive and arranges the images as `data/images/{train,val,test}/<category>/`.

Until you have the URL, or to run things quickly, use stand-in images:

```bash
make data-synthetic # procedural drawings, one style per category
```

They are drawings, not photos. Use them to build and test the pipeline, never to judge a model.

## What is done, and what you build

| File | State | Your job |
|---|---|---|
| `src/classifier/labels.py`, `config.py`, `preprocess.py`, `synthetic.py` | done | read them |
| `src/classifier/data.py` | `EvalTransform` done | training transforms with augmentation; loaders with subset and class checks |
| `src/classifier/model.py` | `load_checkpoint` done | `build_model`: a small CNN plus pretrained MobileNetV3-Small and ResNet-18 with new heads, optional frozen backbone |
| `src/classifier/train.py` | CLI done | the training loop, early stopping, checkpoint, history and experiment log |
| `src/classifier/evaluate.py` | plotting and CLI done | predictions, per-class metrics, confusion matrix, error-analysis CSV |
| `src/classifier/threshold.py` | stub | review statistics and the threshold choice |
| `src/classifier/export.py` | metadata and CLI done | ONNX export and the parity check |
| `src/classifier/service/app.py` | runs on the placeholder | full response, upload validation, model version |

Each stub's docstring is its contract. The automated tests rely on these contracts, so keep the
function names, arguments and return shapes.

## The workflow

```bash
make train CONFIG=configs/baseline.yaml            # writes models/baseline/
make evaluate RUN=models/baseline SPLIT=val        # metrics, confusion matrix, predictions CSV
make export RUN=models/baseline                    # model.onnx, threshold from val, parity check
make bench RUN=models/baseline                     # p50 / p95 / p99 over 200 requests
make serve RUN=models/baseline                     # http://localhost:8000/docs
make evaluate RUN=models/<final> SPLIT=test        # once, at the very end
```

Every run appends a row to `models/runs.csv`: that is your experiment log. You may also use MLflow
or TensorBoard. Make a config file per experiment and change one thing at a time.

A run folder holds `model.pt` (best weights and metadata), `history.csv`, `config.yaml`, and after
export, `model.onnx` and `model.json`. The service needs only the last two.

## The API

```
GET  /health    -> {"status": "ok", "model_version": "..."}
POST /predict   multipart field "file": a JPEG, PNG or WebP image
                -> {"category": "toys", "confidence": 0.93, "review": false,
                    "model_version": "baseline-3f9a1c2b7d",
                    "top": [{"category": "toys", "probability": 0.93}, ...]}   (top 3)
```

Errors: unsupported type 415; larger than 10 MB 413; empty or undecodable 422.

Out of the box the service loads `models/placeholder`, an untrained network, so you can work on the
API from day one (`make serve RUN=models/placeholder`). Its answers are random.

## Tests

```bash
make test
```

The public tests fail on the starter by design. The platform also runs hidden tests:

- a training smoke test: one epoch on 60 images, on CPU, without the test split present;
- your ONNX model on 600 hidden images: accuracy above 85%;
- your review threshold on the same images: error among auto-accepted images below 3%;
- ONNX and PyTorch outputs within tolerance on 50 images;
- API contract and validation cases, and p95 latency under 150 ms over 200 requests.

## Docker

```bash
make docker RUN=models/<final>
docker run -p 8000:8000 product-classifier
```

The image holds ONNX Runtime and the service only, no PyTorch.

## Deliverables

- This repository with your code, configs and tests.
- `docs/training_plan.md` (lesson 20 exercise), `docs/evaluation_report.md`, `docs/model_card.md`.
- A recorded demonstration of no more than 5 minutes.
