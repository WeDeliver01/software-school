# AI 04: Deep Learning and Neural Networks

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Intermediate to advanced · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Intermediate to advanced |
| Estimated duration | 5-6 weeks, 7-9 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, PyTorch, torchvision, TensorBoard, ONNX Runtime; cloud or local GPU optional |
| Prerequisites | AI 02, AI 03 |
| Module project | Product image classifier with transfer learning, served efficiently on CPU |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 04 teaches students to build, train, debug and ship neural networks with PyTorch. It moves from tensors and autograd to the training loop, then to the architectures that matter in practice: convolutional networks, transfer learning, sequence models, attention and embeddings. The module ends with saving, exporting and optimising models for inference, so that students can deploy what they train. Attention and embeddings prepare directly for AI 05.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Work with tensors and autograd in PyTorch.
2. Define models with nn.Module and write a correct training and evaluation loop.
3. Load data efficiently with Dataset and DataLoader, including augmentation.
4. Choose activations, initialisation, optimisers and learning rate schedules.
5. Prevent overfitting with regularisation, early stopping and data augmentation.
6. Build convolutional networks and apply transfer learning.
7. Explain recurrent networks, attention and embeddings, and implement attention from scratch.
8. Diagnose training problems systematically.
9. Save, export and optimise models for efficient inference.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | From Linear Models to Neural Networks | Foundation · 40-50 minutes | `AI_DL_FOUNDATIONS_01` |
| 02 | PyTorch Tensors and Autograd | Foundation · 50-60 minutes | `AI_DL_FOUNDATIONS_01` |
| 03 | Building a Network with nn.Module | Foundation · 45-55 minutes | `AI_DL_FOUNDATIONS_01` |
| 04 | The Training Loop | Foundation · 60-70 minutes | `AI_DL_FOUNDATIONS_01` |
| 05 | Datasets, DataLoaders and Batching | Data · 50-60 minutes | `AI_DL_FOUNDATIONS_01` |
| 06 | Activation Functions and Initialisation | Training · 40-50 minutes | `AI_DL_TRAINING_01` |
| 07 | Optimisers and Learning Rate Schedules | Training · 45-55 minutes | `AI_DL_TRAINING_01` |
| 08 | Regularisation: Dropout, Weight Decay and Early Stopping | Training · 45-55 minutes | `AI_DL_TRAINING_01` |
| 09 | Normalisation and Training Stability | Training · 40-50 minutes | `AI_DL_TRAINING_01` |
| 10 | Convolutional Neural Networks | Architectures · 60-70 minutes | `AI_DL_ARCHITECTURES_01` |
| 11 | Image Pipelines and Data Augmentation | Architectures · 45-55 minutes | `AI_DL_ARCHITECTURES_01` |
| 12 | Transfer Learning with Pretrained Models | Architectures · 60-70 minutes | `AI_DL_ARCHITECTURES_01` |
| 13 | Sequence Models and Recurrent Networks | Architectures · 45-55 minutes | `AI_DL_ARCHITECTURES_01` |
| 14 | The Attention Mechanism | Architectures · 60-70 minutes | `AI_DL_ARCHITECTURES_01` |
| 15 | Embeddings and Representation Learning | Architectures · 45-55 minutes | `AI_DL_ARCHITECTURES_01` |
| 16 | Training on GPUs and Mixed Precision | Training · 45-55 minutes | `AI_DL_TRAINING_01` |
| 17 | Debugging Neural Networks | Training · 50-60 minutes | `AI_DL_TRAINING_01` |
| 18 | Saving, Loading and Exporting Models | Deployment · 45-55 minutes | `AI_DL_DEPLOY_01` |
| 19 | Efficient Inference: Quantisation and Distillation | Deployment · 45-55 minutes | `AI_DL_DEPLOY_01` |
| 20 | Module Project Workshop: Product Image Classifier | Project · 90 minutes plus independent work | `AI_DL_DEPLOY_01` |

## 4. Detailed instructional design

### Lesson 01: From Linear Models to Neural Networks

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain the limits of linear models.
- Describe a multilayer perceptron as stacked linear layers with non-linear activations.
- Explain when deep learning is and is not the right choice.

#### Narration script

Logistic regression draws a straight boundary between classes. Many real problems, such as recognising an object in a photo, need far more complex boundaries.

A multilayer perceptron stacks linear layers with non-linear activation functions between them. Each layer transforms the data into a new representation, and with enough layers and units the network can approximate very complex functions.

Deep learning shines with unstructured data, such as images, audio and text, and large datasets. For small tabular datasets, gradient-boosted trees from AI 03 often perform as well or better, train faster and are easier to explain.

An AI engineer chooses deep learning because the problem needs it, not because it is fashionable.

#### Visual direction

- Two-spiral dataset where a straight line fails and a small neural network bends the boundary around the spirals.
- Stacked layers drawn as transformations, the data cloud reshaping as it passes through each layer.
- Decision chart: data type and dataset size pointing to trees or neural networks.

#### Demonstration

Train logistic regression and a small neural network on the two-moons dataset with scikit-learn and compare their decision boundaries and accuracy.

```python
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split

X, y = make_moons(n_samples=1000, noise=0.2, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0)
print("logistic", LogisticRegression().fit(X_tr, y_tr).score(X_te, y_te))
print("mlp", MLPClassifier(hidden_layer_sizes=(32, 32), max_iter=2000, random_state=0).fit(X_tr, y_tr).score(X_te, y_te))
```

#### Practical exercise

For five described projects, decide whether you would start with gradient-boosted trees or a neural network, and justify each choice in two sentences.

#### Knowledge check

1. Why can a multilayer perceptron learn curved decision boundaries?

2. Why add non-linear activations between layers?

3. When might gradient-boosted trees be preferable to a neural network?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Non-linear activation functions between layers let the network compose transformations that are not linear.
2. Without them, stacked linear layers collapse into a single linear transformation.
3. For small or medium tabular datasets, where trees often match performance with less training effort and better interpretability.

**Competency:** `AI_DL_FOUNDATIONS_01`

**Evidence:** Student compares linear and neural models and justifies model family choices.

### Lesson 02: PyTorch Tensors and Autograd

*Foundation · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Create and manipulate tensors.
- Move tensors between CPU and GPU.
- Use autograd to compute gradients.

#### Narration script

PyTorch's core object is the tensor: an array like NumPy's that can also live on a GPU and track the operations performed on it.

Most NumPy habits carry over: shape, indexing, broadcasting, matrix multiplication with the @ operator. You can convert between NumPy arrays and tensors when needed.

When you create a tensor with requires_grad set to True, PyTorch records every operation on it. Calling backward on a scalar result computes gradients for all such tensors, using the chain rule from AI 02.

Gradients accumulate by default, so training loops must reset them on every step. Forgetting this is one of the most common PyTorch bugs.

#### Visual direction

- Tensor drawn beside a NumPy array with matching shape labels, then moving onto a GPU icon.
- Computational graph recorded as operations run, then gradients flowing back on backward.
- Gradient values growing step by step when zero_grad is forgotten.

#### Demonstration

```python
import torch

x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print(x.shape, x.dtype, (x @ x.T).sum())
device = "cuda" if torch.cuda.is_available() else "cpu"
x = x.to(device)

w = torch.tensor(2.0, requires_grad=True)
for step in range(2):
    loss = (w * 3 - 12) ** 2
    loss.backward()
    print("grad", w.grad.item())      # accumulates without reset: -36, then -72
w.grad = None
```

#### Practical exercise

Reproduce the gradient descent exercise from AI 02 Lesson 07 using tensors and autograd instead of a hand-written gradient, and confirm the same result.

#### Knowledge check

1. What does requires_grad=True do?

2. Why must gradients be reset in each training step?

3. How do you move a tensor to the GPU?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It tells PyTorch to record operations on the tensor so gradients can be computed with backward.
2. PyTorch accumulates gradients across backward calls, so old gradients would be added to new ones.
3. With tensor.to("cuda"), or to a device variable chosen at start-up.

**Competency:** `AI_DL_FOUNDATIONS_01`

**Evidence:** Student implements gradient descent with autograd and explains gradient accumulation.

### Lesson 03: Building a Network with nn.Module

*Foundation · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Define a model as an nn.Module subclass.
- Use nn.Linear, activation layers and nn.Sequential.
- Count parameters and inspect a model.

#### Narration script

PyTorch models are classes that inherit from nn.Module. Layers are created in the constructor, and the forward method describes how data flows through them.

nn.Linear holds a weight matrix and a bias and computes a linear transformation. Activation functions such as ReLU add non-linearity. For simple stacks, nn.Sequential avoids writing a forward method.

Every layer's weights are registered as parameters automatically, which is how optimisers find them. Counting parameters tells you the model's size and helps estimate memory and training time.

A model's output for classification is usually raw scores, logits, one per class. The loss function, not the model, applies softmax.

#### Visual direction

- Class diagram of an nn.Module with constructor layers and a forward arrow.
- Data flowing through Linear, ReLU, Linear layers with shapes annotated at each step.
- Parameter count adding up layer by layer.

#### Demonstration

```python
import torch
from torch import nn

class ChurnNet(nn.Module):
    def __init__(self, n_features: int, n_classes: int = 2):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_features, 64), nn.ReLU(),
            nn.Linear(64, 32), nn.ReLU(),
            nn.Linear(32, n_classes),
        )

    def forward(self, x):
        return self.net(x)           # logits

model = ChurnNet(n_features=12)
print(model)
print(sum(p.numel() for p in model.parameters()))   # 2,978 parameters
print(model(torch.randn(8, 12)).shape)               # torch.Size([8, 2])
```

#### Practical exercise

Define a network for 28 by 28 greyscale images with 10 classes using only linear layers. Calculate its parameter count by hand, then confirm with code.

#### Knowledge check

1. What does the forward method define?

2. Why does a classification model usually output logits rather than probabilities?

3. How many parameters does nn.Linear(100, 10) have?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. How input data flows through the model's layers to produce the output.
2. Loss functions such as CrossEntropyLoss apply the softmax internally in a numerically stable way.
3. 1,010: 100 times 10 weights plus 10 biases.

**Competency:** `AI_DL_FOUNDATIONS_01`

**Evidence:** Student defines a model and calculates its parameter count correctly.

### Lesson 04: The Training Loop

*Foundation · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Write a training loop with forward pass, loss, backward pass and optimiser step.
- Write an evaluation loop with model.eval and torch.no_grad.
- Track training and validation metrics per epoch.

#### Narration script

Unlike scikit-learn, PyTorch does not hide training. You write the loop, which gives you full control and full responsibility.

Each step has five parts: take a batch, run the forward pass, compute the loss, call backward to compute gradients and call the optimiser's step to update the weights, after zeroing the previous gradients.

Evaluation is different. Call model.eval so layers such as dropout behave correctly, and wrap the loop in torch.no_grad so PyTorch does not record operations, which saves memory and time.

Record training and validation loss for every epoch. Their curves tell you whether the model is learning, underfitting or overfitting.

#### Visual direction

- Five-step training loop drawn as a cycle with each step labelled in code.
- Switch from model.train to model.eval with dropout units turning off.
- Training and validation loss curves diverging after a certain epoch, marked as overfitting.

#### Demonstration

```python
import torch
from torch import nn

torch.manual_seed(0)
X = torch.randn(2000, 12)
y = (X[:, 0] + X[:, 1] * X[:, 2] > 0).long()
X_tr, y_tr, X_va, y_va = X[:1600], y[:1600], X[1600:], y[1600:]

model = nn.Sequential(nn.Linear(12, 64), nn.ReLU(), nn.Linear(64, 2))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=1e-2)

for epoch in range(20):
    model.train()
    opt.zero_grad()
    loss = loss_fn(model(X_tr), y_tr)
    loss.backward()
    opt.step()

    model.eval()
    with torch.no_grad():
        val_acc = (model(X_va).argmax(dim=1) == y_va).float().mean().item()
    if epoch % 5 == 4:
        print(f"epoch {epoch + 1}: train loss {loss.item():.3f}, val acc {val_acc:.3f}")
```

#### Practical exercise

Extend the loop to compute validation loss, store both losses per epoch and plot the curves. Introduce a deliberate bug (forget zero_grad) and describe the effect.

#### Knowledge check

1. List the steps of one training iteration in order.

2. Why use torch.no_grad during evaluation?

3. What does model.eval change?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Zero the gradients, run the forward pass, compute the loss, call backward, call the optimiser's step.
2. It stops PyTorch recording operations for gradients, which saves memory and time when no training happens.
3. It switches layers such as dropout and batch normalisation to their evaluation behaviour.

**Competency:** `AI_DL_FOUNDATIONS_01`

**Evidence:** Student writes correct training and evaluation loops and interprets loss curves.

### Lesson 05: Datasets, DataLoaders and Batching

*Data · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Implement a custom Dataset.
- Use DataLoader for batching, shuffling and parallel loading.
- Explain mini-batch training and batch size trade-offs.

#### Narration script

Real datasets do not fit in one tensor. PyTorch separates what a dataset is from how it is loaded.

A Dataset class answers two questions: how many items are there, and what is item number i? It might read an image from disk, apply transformations and return the image tensor and its label.

A DataLoader wraps a dataset and produces shuffled mini-batches, optionally loading them in parallel worker processes so the GPU is never kept waiting.

Batch size is a trade-off. Larger batches use hardware more efficiently but need more memory and may generalise slightly worse. Common choices are 32 to 256. Shuffle training data every epoch, but never shuffle in a way that mixes training and validation data.

#### Visual direction

- Dataset drawn as a numbered shelf of items, DataLoader taking shuffled handfuls as batches.
- Worker processes preparing the next batches while the GPU trains on the current one.
- Memory meter filling as batch size increases.

#### Demonstration

```python
import torch
from torch.utils.data import Dataset, DataLoader

class TabularDataset(Dataset):
    def __init__(self, features, labels):
        self.X = torch.tensor(features, dtype=torch.float32)
        self.y = torch.tensor(labels, dtype=torch.long)

    def __len__(self):
        return len(self.y)

    def __getitem__(self, i):
        return self.X[i], self.y[i]

import numpy as np
ds = TabularDataset(np.random.randn(1000, 12), np.random.randint(0, 2, 1000))
loader = DataLoader(ds, batch_size=64, shuffle=True)
xb, yb = next(iter(loader))
print(xb.shape, yb.shape, len(loader))   # 16 batches per epoch
```

#### Practical exercise

Rewrite the Lesson 04 loop to train in mini-batches with a DataLoader, compare batch sizes 16, 64 and 512 on time per epoch and final validation accuracy.

#### Knowledge check

1. Which two methods must a custom Dataset implement?

2. Why shuffle the training data every epoch?

3. What is a trade-off of very large batch sizes?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. __len__ and __getitem__.
2. So batches differ each epoch, which prevents the model from learning the order and improves gradient estimates.
3. Higher memory use, and sometimes slightly worse generalisation, in exchange for better hardware efficiency.

**Competency:** `AI_DL_FOUNDATIONS_01`

**Evidence:** Student implements mini-batch training and reports batch size trade-offs with measurements.

### Lesson 06: Activation Functions and Initialisation

*Training · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Compare sigmoid, tanh, ReLU and GELU.
- Explain vanishing and exploding gradients.
- Explain why weight initialisation matters.

#### Narration script

Activation functions shape how signals and gradients flow. Sigmoid and tanh squash values into a narrow range, and their gradients become tiny for large inputs. In deep networks, those tiny gradients multiply and vanish, so early layers barely learn.

ReLU outputs zero for negative inputs and passes positive inputs unchanged. Its gradient does not shrink for positive values, which made deep networks much easier to train. GELU, a smooth variant, is standard in transformers.

Initialisation sets the starting weights. If they are too large, activations and gradients explode; if too small, they vanish. Schemes such as Kaiming and Xavier initialisation scale starting weights to keep signals stable, and PyTorch layers use sensible defaults.

When a deep network will not train, activations and initialisation are among the first things to check.

#### Visual direction

- Four activation curves plotted with their derivatives below them.
- Gradient magnitudes shrinking layer by layer with sigmoid and staying steady with ReLU.
- Activation histograms per layer collapsing to zero with poor initialisation.

#### Demonstration

```python
import torch
from torch import nn

def grad_norms(act):
    torch.manual_seed(0)
    layers = []
    for _ in range(20):
        layers += [nn.Linear(64, 64), act()]
    net = nn.Sequential(*layers, nn.Linear(64, 1))
    net(torch.randn(32, 64)).sum().backward()
    return net[0].weight.grad.norm().item()

print("sigmoid first-layer grad", f"{grad_norms(nn.Sigmoid):.2e}")
print("relu first-layer grad", f"{grad_norms(nn.ReLU):.2e}")
```

#### Practical exercise

Train a 10-layer network on the Lesson 04 data with sigmoid, ReLU and GELU. Record first-layer gradient norms and validation accuracy, and explain the differences.

#### Knowledge check

1. What is the vanishing gradient problem?

2. Why did ReLU help deep networks train?

3. What can happen if initial weights are too large?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Gradients shrink as they pass backwards through many layers, so early layers learn very slowly or not at all.
2. Its gradient is 1 for positive inputs, so it does not shrink gradients the way sigmoid and tanh do.
3. Activations and gradients can grow uncontrollably, causing exploding gradients and unstable training.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student demonstrates and explains gradient flow differences between activations.

### Lesson 07: Optimisers and Learning Rate Schedules

*Training · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compare SGD, SGD with momentum, Adam and AdamW.
- Apply learning rate schedules and warm-up.
- Find a workable learning rate quickly.

#### Narration script

The optimiser decides how gradients become weight updates. Plain SGD steps directly down the gradient. Momentum adds a running average of past gradients, which smooths and speeds progress.

Adam adapts the step size for each parameter based on the history of its gradients. It works well with little tuning, which is why it is the common default. AdamW separates weight decay from the gradient update and is standard for transformers.

The learning rate is the most important setting. Schedules change it during training: cosine decay lowers it smoothly, and warm-up starts small for the first steps to avoid early instability.

A practical method: try learning rates spaced by a factor of ten, such as 1e-4, 1e-3 and 1e-2, for a short run, and pick the largest that trains stably.

#### Visual direction

- Paths of SGD, momentum and Adam on the same loss surface.
- Learning rate over training steps for constant, step decay and cosine with warm-up.
- Short runs at different learning rates with diverging and stalling cases labelled.

#### Demonstration

```python
import torch
from torch import nn

model = nn.Linear(10, 2)
opt = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=0.01)
total_steps, warmup = 100, 10
sched = torch.optim.lr_scheduler.LambdaLR(
    opt, lambda s: (s + 1) / warmup if s < warmup else 0.5 * (1 + torch.cos(torch.tensor((s - warmup) / (total_steps - warmup) * 3.14159))).item()
)
lrs = []
for step in range(total_steps):
    opt.step(); sched.step(); lrs.append(opt.param_groups[0]["lr"])
print([round(v, 5) for v in lrs[:3]], round(max(lrs), 5), round(lrs[-1], 6))
```

#### Practical exercise

Train your mini-batch model with SGD, SGD with momentum and AdamW, each at three learning rates. Present a table and recommend a configuration.

#### Knowledge check

1. What does momentum add to SGD?

2. Why use a warm-up period?

3. What is a quick way to find a workable learning rate?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A running average of past gradients, which smooths updates and speeds progress along consistent directions.
2. Starting with a small learning rate avoids large, unstable updates early in training, when gradients can be noisy.
3. Run short trainings at rates spaced by factors of ten and choose the largest that trains stably.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student compares optimisers and learning rates with evidence and recommends a configuration.

### Lesson 08: Regularisation: Dropout, Weight Decay and Early Stopping

*Training · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Apply dropout and weight decay.
- Implement early stopping with checkpointing.
- Diagnose overfitting from learning curves.

#### Narration script

Neural networks have enough capacity to memorise training data. Regularisation pushes them toward patterns that generalise.

Dropout randomly switches off a fraction of units during training, so the network cannot rely on any single unit. At evaluation time, all units are used.

Weight decay penalises large weights, keeping the model simpler. Data augmentation, which you will use for images, creates varied training examples.

Early stopping watches validation loss and stops training when it stops improving for a set number of epochs, called the patience, then restores the best checkpoint. It is simple and effective.

#### Visual direction

- Network with random units greyed out on each training step.
- Learning curves with the early stopping point marked and the best checkpoint saved.
- Before and after curves showing the gap between training and validation loss narrowing.

#### Demonstration

```python
import copy
import torch
from torch import nn

class EarlyStopping:
    def __init__(self, patience=5):
        self.patience, self.best, self.bad, self.state = patience, float("inf"), 0, None

    def step(self, val_loss, model) -> bool:
        if val_loss < self.best - 1e-4:
            self.best, self.bad, self.state = val_loss, 0, copy.deepcopy(model.state_dict())
            return False
        self.bad += 1
        return self.bad >= self.patience

model = nn.Sequential(nn.Linear(12, 128), nn.ReLU(), nn.Dropout(0.3), nn.Linear(128, 2))
stopper = EarlyStopping(patience=3)
for epoch, val_loss in enumerate([0.9, 0.7, 0.6, 0.61, 0.62, 0.63]):
    if stopper.step(val_loss, model):
        print("stopped at epoch", epoch, "best", stopper.best)
        model.load_state_dict(stopper.state)
        break
```

#### Practical exercise

Train an over-sized network on a small dataset until it overfits, then add dropout, weight decay and early stopping one at a time. Show the learning curves for each.

#### Knowledge check

1. What does dropout do during training?

2. What does early stopping's patience control?

3. Which pattern in learning curves indicates overfitting?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It randomly sets a fraction of activations to zero, so the network cannot depend on specific units.
2. How many epochs without validation improvement are allowed before training stops.
3. Training loss keeps falling while validation loss stops falling or rises.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student demonstrates the effect of each regularisation technique with learning curves.

### Lesson 09: Normalisation and Training Stability

*Training · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain batch normalisation and layer normalisation.
- Use gradient clipping.
- Recognise numerical instability such as NaN losses.

#### Narration script

As weights change, the distribution of each layer's inputs shifts, which can slow training. Normalisation layers rescale activations to a stable range.

Batch normalisation normalises across the examples in a batch and is common in convolutional networks. Layer normalisation normalises across the features of each example and is standard in transformers, because it does not depend on batch size.

Gradient clipping caps the size of the gradient before each update, preventing a single bad batch from causing a huge, destructive step. It is routinely used with recurrent networks and transformers.

If the loss becomes NaN, check the learning rate first, then look for division by zero, log of zero, or exploding values. Use anomaly detection mode to find the operation that produced the NaN.

#### Visual direction

- Activation distributions drifting across training steps, then stabilised by normalisation.
- Batch norm and layer norm shown as normalising along different axes of the same tensor.
- Gradient norm spike clipped to the threshold.

#### Demonstration

```python
import torch
from torch import nn

x = torch.randn(4, 6) * 10 + 3
print(nn.BatchNorm1d(6)(x).mean(dim=0).abs().max().item() < 1e-5)   # normalised per feature across batch
print(nn.LayerNorm(6)(x).mean(dim=1).abs().max().item() < 1e-5)     # normalised per example across features

model = nn.Linear(6, 1)
loss = (model(x) * 1000).pow(2).mean()
loss.backward()
total = nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
print("norm before clipping", round(total.item(), 1))
```

#### Practical exercise

Add layer normalisation and gradient clipping to a 12-layer network that fails to train, and show that it now trains. Record the gradient norm per step before and after.

#### Knowledge check

1. What is the difference between batch normalisation and layer normalisation?

2. Why is layer normalisation preferred in transformers?

3. What does gradient clipping prevent?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Batch norm normalises each feature across the batch. Layer norm normalises across the features of each individual example.
2. It does not depend on batch size or other examples, which suits variable-length sequences and small batches.
3. Excessively large updates from exploding gradients that destabilise training.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student stabilises a failing network using normalisation and clipping.

### Lesson 10: Convolutional Neural Networks

*Architectures · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Explain convolution, filters, stride, padding and pooling.
- Build a small CNN for image classification.
- Explain why CNNs suit images better than fully connected networks.

#### Narration script

An image of 224 by 224 pixels with three colour channels has about 150,000 values. Connecting every pixel to every unit would need an enormous number of weights and would ignore the fact that nearby pixels are related.

A convolutional layer slides small filters, such as 3 by 3, across the image. Each filter detects a pattern, like an edge, wherever it appears, using the same weights everywhere. This weight sharing makes CNNs efficient and able to recognise a pattern in any position.

Stride sets how far the filter moves each step, and padding controls the output size at the edges. Pooling layers reduce the spatial size, keeping the strongest responses.

Early layers learn edges and textures. Deeper layers combine them into parts and objects.

#### Visual direction

- A 3 by 3 filter sliding over a grid of pixels and producing a feature map.
- Feature maps from successive layers: edges, textures, parts, objects.
- Shapes annotated through a CNN: 3 by 32 by 32 to 16 by 16 by 16 to 32 by 8 by 8 to class logits.

#### Demonstration

```python
import torch
from torch import nn

class SmallCNN(nn.Module):
    def __init__(self, n_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 16 x 16 x 16
            nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 32 x 8 x 8
        )
        self.head = nn.Linear(32 * 8 * 8, n_classes)

    def forward(self, x):
        return self.head(self.features(x).flatten(1))

model = SmallCNN()
print(model(torch.randn(4, 3, 32, 32)).shape)                 # torch.Size([4, 10])
print(sum(p.numel() for p in model.parameters()))
```

#### Practical exercise

Train SmallCNN on CIFAR-10 for five epochs, compare it with a fully connected network of similar parameter count and explain the difference in accuracy.

#### Knowledge check

1. What is weight sharing in a convolutional layer?

2. What does a max pooling layer do?

3. What output size does a 3 by 3 convolution with padding 1 and stride 1 produce on a 32 by 32 input?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The same filter weights are applied at every position in the image.
2. It reduces spatial size by keeping the maximum value in each small region.
3. 32 by 32, the same spatial size.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student builds and trains a CNN and explains its advantage over a fully connected network.

### Lesson 11: Image Pipelines and Data Augmentation

*Architectures · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Load image folders with torchvision.
- Apply augmentation to training data only.
- Normalise images and handle class imbalance in image datasets.

#### Narration script

Image projects follow a common pattern: images organised in folders by class, a transformation pipeline and a DataLoader.

Data augmentation creates realistic variations of training images: random crops, flips, small rotations and colour changes. The model sees a slightly different version of each image every epoch, which reduces overfitting.

Augmentation must reflect reality. Flipping product photos horizontally is fine. Flipping images of text or road signs may change their meaning. Augment the training set only, never validation or test data.

Normalise pixel values with the mean and standard deviation expected by the model. For pretrained models, use the values they were trained with.

#### Visual direction

- A folder tree with class subfolders mapped to labels.
- One product photo shown in eight augmented variants.
- Separate training and validation transformation pipelines side by side.

#### Demonstration

```python
from torchvision import transforms

MEAN, STD = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]
train_tf = transforms.Compose([
    transforms.RandomResizedCrop(224, scale=(0.7, 1.0)),
    transforms.RandomHorizontalFlip(),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize(MEAN, STD),
])
eval_tf = transforms.Compose([
    transforms.Resize(256), transforms.CenterCrop(224),
    transforms.ToTensor(), transforms.Normalize(MEAN, STD),
])
# datasets.ImageFolder("data/train", transform=train_tf); datasets.ImageFolder("data/val", transform=eval_tf)
```

#### Practical exercise

Build training and validation pipelines for the product image dataset, visualise a grid of augmented images and justify each augmentation you chose or rejected.

#### Knowledge check

1. Why should augmentation be applied only to training data?

2. Give an example of an augmentation that would be harmful.

3. Why normalise with the pretrained model's mean and standard deviation?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Validation and test data must reflect real inputs so that evaluation is accurate.
2. Horizontally flipping images that contain text or direction-dependent signs, which changes their meaning.
3. The model learned its weights on inputs normalised that way, so new inputs must match.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student builds justified augmentation and evaluation pipelines.

### Lesson 12: Transfer Learning with Pretrained Models

*Architectures · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Explain transfer learning and why it works.
- Replace a pretrained model's head and train it.
- Fine-tune deeper layers with a lower learning rate.

#### Narration script

Training a large image model from scratch needs millions of images and a lot of compute. Transfer learning starts from a model already trained on a large dataset, such as ImageNet, and adapts it.

The early layers of a pretrained model detect general features, such as edges and textures, that are useful for almost any image task. Only the final layers are specific to the original classes.

The simplest approach replaces the final classification layer with a new one for your classes, freezes the rest and trains only the new head. Fine-tuning then unfreezes some or all layers and trains them with a small learning rate.

With a few hundred images per class, transfer learning usually beats a model trained from scratch by a wide margin.

#### Visual direction

- A pretrained network with its head swapped for a new, smaller head.
- Frozen layers shown with a lock icon, then selectively unlocked for fine-tuning.
- Accuracy comparison bar: from scratch, head only, fine-tuned.

#### Demonstration

```python
import torch
from torch import nn
from torchvision import models

model = models.resnet18(weights=None)   # use weights=models.ResNet18_Weights.DEFAULT to load pretrained weights
for p in model.parameters():
    p.requires_grad = False
model.fc = nn.Linear(model.fc.in_features, 6)      # six product categories, trainable

head_params = [p for p in model.parameters() if p.requires_grad]
opt = torch.optim.AdamW(head_params, lr=1e-3)
print(sum(p.numel() for p in head_params), "trainable parameters")

for p in model.layer4.parameters():               # later: fine-tune the last block
    p.requires_grad = True
opt = torch.optim.AdamW([
    {"params": model.layer4.parameters(), "lr": 1e-4},
    {"params": model.fc.parameters(), "lr": 1e-3},
])
```

#### Practical exercise

Train the product classifier three ways (from scratch, head only, fine-tuning the last block) and compare accuracy, training time and per-class results.

#### Knowledge check

1. Why does transfer learning work for new image tasks?

2. Why use a smaller learning rate when fine-tuning pretrained layers?

3. What is replaced when adapting a pretrained classifier to new classes?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Early layers of a pretrained model learn general visual features that are useful across many tasks.
2. To adjust useful pretrained weights gently instead of overwriting them.
3. The final classification layer (the head), sized for the new number of classes.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student compares training strategies and shows the benefit of transfer learning.

### Lesson 13: Sequence Models and Recurrent Networks

*Architectures · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain why sequences need special architectures.
- Describe RNNs and LSTMs and their limitations.
- Process a sequence with PyTorch's LSTM layer.

#### Narration script

Text, speech, sensor readings and transactions are sequences: order matters, and lengths vary.

A recurrent neural network reads a sequence one step at a time, carrying a hidden state that summarises what it has seen so far. LSTMs add gates that decide what to remember and forget, which helps with longer sequences.

Recurrent networks have two important limitations. They process steps one after another, so they cannot use parallel hardware fully. And information from early in a long sequence still fades.

These limitations led to attention and the transformer, which you study next. RNNs remain useful for small, streaming tasks, and understanding them makes the transformer's design clearer.

#### Visual direction

- An RNN unrolled over time, the hidden state passing from step to step.
- LSTM cell with forget, input and output gates animated.
- Information fading over a long sequence, contrasted with attention connecting directly to any position.

#### Demonstration

```python
import torch
from torch import nn

lstm = nn.LSTM(input_size=8, hidden_size=32, batch_first=True)
head = nn.Linear(32, 2)
x = torch.randn(4, 50, 8)              # batch of 4 sequences, 50 steps, 8 features
outputs, (h_n, c_n) = lstm(x)
print(outputs.shape, h_n.shape)         # (4, 50, 32), (1, 4, 32)
print(head(h_n[-1]).shape)              # (4, 2): one prediction per sequence
```

#### Practical exercise

Train an LSTM to classify transaction sequences as normal or suspicious on the provided synthetic data, and compare it with a model using only summary statistics of each sequence.

#### Knowledge check

1. What does the hidden state in an RNN represent?

2. What problem do LSTM gates help address?

3. Why are RNNs slow to train on modern hardware?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A running summary of the sequence seen so far.
2. Retaining relevant information over longer sequences, which simple RNNs struggle with.
3. They process each step after the previous one, which limits parallel computation.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student trains a sequence model and compares it with a non-sequential baseline.

### Lesson 14: The Attention Mechanism

*Architectures · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Explain queries, keys and values.
- Implement scaled dot-product attention.
- Explain self-attention and masking.

#### Narration script

Attention lets every position in a sequence look directly at every other position and decide how much each matters.

Each position produces three vectors. The query asks "what am I looking for?", the key says "what do I contain?" and the value carries the information to pass on. Scores come from dot products of queries with keys, scaled and passed through softmax to become weights. The output is a weighted sum of values.

In self-attention, queries, keys and values all come from the same sequence. In the sentence "the bank by the river", the word bank can attend strongly to river and take on the right meaning.

For text generation, a causal mask stops each position attending to future positions, so the model cannot see the answer it is meant to predict. Attention runs in parallel across all positions, which is why transformers train efficiently.

#### Visual direction

- A sentence with attention lines from one word to others, thickness showing the weight.
- Query, key and value matrices multiplying into a score matrix, then softmax, then weighted values.
- Causal mask drawn as a triangular grid with future positions blocked.

#### Demonstration

```python
import math
import torch

def attention(q, k, v, causal=False):
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    if causal:
        n = scores.size(-1)
        mask = torch.triu(torch.ones(n, n, dtype=torch.bool), diagonal=1)
        scores = scores.masked_fill(mask, float("-inf"))
    weights = scores.softmax(dim=-1)
    return weights @ v, weights

torch.manual_seed(0)
x = torch.randn(1, 5, 16)                       # 5 tokens, 16 dimensions
out, w = attention(x, x, x, causal=True)
print(out.shape, w[0].round(decimals=2))        # upper triangle is zero
ref = torch.nn.functional.scaled_dot_product_attention(x, x, x, is_causal=True)
print(torch.allclose(out, ref, atol=1e-6))
```

#### Practical exercise

Add learned query, key and value projections and multiple heads to the attention function, and verify the result against nn.MultiheadAttention with copied weights.

#### Knowledge check

1. What roles do queries, keys and values play?

2. Why are attention scores divided by the square root of the dimension?

3. What does a causal mask do?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Queries are compared with keys to produce attention weights, and the weights are used to combine the values.
2. To keep scores in a range where softmax does not become extremely peaked, which keeps gradients stable.
3. It prevents each position from attending to later positions.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student implements attention and verifies it against PyTorch.

### Lesson 15: Embeddings and Representation Learning

*Architectures · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain embeddings as learned vector representations.
- Use nn.Embedding for categorical and token inputs.
- Explain contrastive learning and how text embedding models are trained.

#### Narration script

An embedding maps a discrete item, such as a word, product or customer, to a dense vector. The values are learned so that items used in similar ways end up close together.

In PyTorch, nn.Embedding is a lookup table: give it an index, and it returns that row of a weight matrix, which is trained like any other weights.

Text embedding models used for search are often trained contrastively: pairs of related texts, such as a question and its answer, are pulled together in vector space, while unrelated texts are pushed apart.

The cosine similarity you computed in AI 02 now has meaning. In AI 07 you will use embeddings to retrieve documents for language models.

#### Visual direction

- Lookup table animation: a product index selecting a row vector.
- Embedding space where similar products cluster after training.
- Contrastive training pulling matching pairs together and pushing others apart.

#### Demonstration

```python
import torch
from torch import nn

emb = nn.Embedding(num_embeddings=1000, embedding_dim=16)   # 1,000 products
ids = torch.tensor([3, 17, 3])
vecs = emb(ids)
print(vecs.shape, torch.equal(vecs[0], vecs[2]))            # same id, same vector

a, b = torch.randn(8, 16), torch.randn(8, 16)
a, b = nn.functional.normalize(a, dim=1), nn.functional.normalize(b, dim=1)
logits = a @ b.T / 0.05                                       # similarity of every pair
loss = nn.functional.cross_entropy(logits, torch.arange(8))   # matching pairs on the diagonal
print(round(loss.item(), 3))
```

#### Practical exercise

Train product embeddings from the provided co-purchase pairs with the contrastive loss, then list the five nearest neighbours for three products and judge whether they make sense.

#### Knowledge check

1. What does nn.Embedding do?

2. How does contrastive training shape an embedding space?

3. Why are embeddings useful for search?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Looks up a learned vector for each integer index, acting as a trainable table.
2. It pulls related pairs closer together and pushes unrelated items apart.
3. Items with similar meaning have nearby vectors, so similarity search finds relevant items even without matching words.

**Competency:** `AI_DL_ARCHITECTURES_01`

**Evidence:** Student trains embeddings and evaluates nearest neighbours.

### Lesson 16: Training on GPUs and Mixed Precision

*Training · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Train on a GPU and check utilisation.
- Use automatic mixed precision.
- Estimate memory needs and handle out-of-memory errors.

#### Narration script

GPUs run thousands of operations in parallel, which can make training many times faster. The model and every batch must be on the same device.

Mixed precision runs most operations in 16-bit formats, such as bfloat16, and keeps sensitive operations in 32-bit. This roughly halves memory and speeds up training on modern GPUs, usually with no loss of accuracy.

When you see an out-of-memory error, reduce the batch size, use mixed precision, use gradient accumulation to simulate larger batches or choose a smaller model.

Check that the GPU is actually busy. If utilisation is low, data loading is usually the bottleneck, and more DataLoader workers or faster storage will help more than a bigger GPU.

#### Visual direction

- CPU and GPU timelines for the same epoch, with the GPU finishing far sooner.
- Memory bar for 32-bit and mixed-precision training.
- Gradient accumulation: four small batches summed before one update.

#### Demonstration

```python
import torch
from torch import nn

device = "cuda" if torch.cuda.is_available() else "cpu"
model = nn.Sequential(nn.Linear(512, 1024), nn.ReLU(), nn.Linear(1024, 10)).to(device)
opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
accum_steps = 4

for i in range(8):
    xb, yb = torch.randn(32, 512, device=device), torch.randint(0, 10, (32,), device=device)
    with torch.autocast(device_type=device, dtype=torch.bfloat16):
        loss = nn.functional.cross_entropy(model(xb), yb) / accum_steps
    loss.backward()
    if (i + 1) % accum_steps == 0:
        opt.step()
        opt.zero_grad()
print("done on", device)
```

#### Practical exercise

Train the transfer learning model from Lesson 12 on a cloud GPU with and without mixed precision. Report time per epoch, peak memory and accuracy.

#### Knowledge check

1. What is mixed precision training?

2. Name two ways to resolve a GPU out-of-memory error.

3. If GPU utilisation is low during training, what is the likely bottleneck?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Running most operations in 16-bit formats and keeping sensitive ones in 32-bit, to save memory and time.
2. Any two of: smaller batch size, mixed precision, gradient accumulation, a smaller model.
3. Data loading or preprocessing on the CPU.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student measures GPU training performance with and without mixed precision.

### Lesson 17: Debugging Neural Networks

*Training · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Apply a systematic debugging checklist.
- Overfit a single batch as a sanity check.
- Use TensorBoard to inspect training.

#### Narration script

Neural networks fail quietly. Code runs without errors, and the model simply does not learn. You need a method.

Start small. Check that the loss at initialisation makes sense: for ten balanced classes it should be about the log of ten, roughly 2.3. Then try to overfit a single small batch. If the model cannot reach near-zero loss on ten examples, there is a bug, not a data problem.

Common bugs include labels misaligned with inputs, forgetting zero_grad or model.eval, applying softmax before CrossEntropyLoss, wrong normalisation and learning rates that are far too high or low.

Log losses, learning rates, gradient norms and sample predictions to TensorBoard, so you can see problems as they happen instead of guessing afterwards.

#### Visual direction

- Debugging checklist with each item ticked during a live investigation.
- Single-batch overfit: loss falling to near zero.
- TensorBoard dashboard with loss, learning rate and gradient norm panels.

#### Demonstration

```python
import math
import torch
from torch import nn

torch.manual_seed(0)
model = nn.Sequential(nn.Linear(20, 64), nn.ReLU(), nn.Linear(64, 10))
xb, yb = torch.randn(10, 20), torch.randint(0, 10, (10,))
loss_fn = nn.CrossEntropyLoss()
print("initial loss", round(loss_fn(model(xb), yb).item(), 2), "expected about", round(math.log(10), 2))

opt = torch.optim.Adam(model.parameters(), lr=1e-2)
for _ in range(300):
    opt.zero_grad(); loss = loss_fn(model(xb), yb); loss.backward(); opt.step()
print("after overfitting one batch", round(loss.item(), 4))
```

#### Practical exercise

Debug the three supplied broken training scripts. For each, record the symptom, the check that revealed the cause, the fix and the evidence that it worked.

#### Knowledge check

1. What initial loss would you expect for a 10-class balanced problem with cross-entropy?

2. What does it mean if a model cannot overfit a single small batch?

3. Why is applying softmax before CrossEntropyLoss a bug?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. About ln(10), roughly 2.3.
2. There is very likely a bug in the model, loss, labels or training loop.
3. CrossEntropyLoss applies log-softmax internally, so applying softmax first distorts the loss and its gradients.

**Competency:** `AI_DL_TRAINING_01`

**Evidence:** Student diagnoses and fixes broken training scripts with evidence.

### Lesson 18: Saving, Loading and Exporting Models

*Deployment · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Save and load state dictionaries and training checkpoints.
- Export a model to ONNX.
- Run inference with ONNX Runtime and verify outputs match.

#### Narration script

Save the model's state dictionary, the learned weights, rather than the whole Python object. Loading then requires the model class, which keeps the code and weights explicit.

For long training, save checkpoints that include the optimiser state, epoch and best metric, so training can resume after interruption.

For deployment, exporting to ONNX, an open format, lets you run the model with ONNX Runtime in Python or other languages, often faster on CPU and without installing PyTorch in production.

After any export, verify that the exported model gives the same outputs as the original on sample inputs, within a small tolerance.

#### Visual direction

- State dictionary shown as a named list of weight tensors.
- Checkpoint file containing model, optimiser, epoch and metric.
- PyTorch model exported to ONNX, loaded in ONNX Runtime, outputs compared.

#### Demonstration

```python
import torch
from torch import nn

model = nn.Sequential(nn.Linear(12, 32), nn.ReLU(), nn.Linear(32, 2)).eval()
torch.save(model.state_dict(), "model_state.pt")

restored = nn.Sequential(nn.Linear(12, 32), nn.ReLU(), nn.Linear(32, 2))
restored.load_state_dict(torch.load("model_state.pt", weights_only=True))
restored.eval()

x = torch.randn(3, 12)
print(torch.allclose(model(x), restored(x)))
# torch.onnx.export(model, (x,), "model.onnx", input_names=["features"], output_names=["logits"], dynamic_shapes=...)
# onnxruntime.InferenceSession("model.onnx").run(None, {"features": x.numpy()})
```

#### Practical exercise

Export your product classifier to ONNX, run it with ONNX Runtime, check that its predictions match PyTorch on 100 images and compare CPU latency.

#### Knowledge check

1. Why save a state dictionary rather than the whole model object?

2. What should a training checkpoint include?

3. Why verify outputs after exporting to ONNX?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It stores only the weights, which is more portable and robust to code changes, with the model class defined explicitly in code.
2. Model weights, optimiser state, the epoch and the best metric so far.
3. Export can change behaviour subtly, so outputs must match the original within a tolerance before deployment.

**Competency:** `AI_DL_DEPLOY_01`

**Evidence:** Student exports a model, verifies output equivalence and measures latency.

### Lesson 19: Efficient Inference: Quantisation and Distillation

*Deployment · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain quantisation, pruning and knowledge distillation.
- Apply dynamic quantisation and measure its effect.
- Balance accuracy, latency, memory and cost.

#### Narration script

A model that is accurate but too slow or too expensive to serve is not useful. Inference efficiency is an engineering requirement.

Quantisation stores weights, and sometimes activations, as 8-bit integers instead of 32-bit floats. Models become about four times smaller and often faster on CPU, with a small loss in accuracy.

Knowledge distillation trains a small student model to imitate a large teacher model's outputs, keeping much of the accuracy at a fraction of the cost. Pruning removes weights that contribute little.

Always measure on your own data and hardware: accuracy, latency at the 50th and 95th percentile, memory and cost per thousand predictions. Then choose the cheapest option that meets the requirements.

#### Visual direction

- A 32-bit weight compressed into an 8-bit integer, with the size reduction shown.
- Teacher and student models, with the student learning from the teacher's soft outputs.
- Trade-off table of accuracy, latency and memory for original, quantised and distilled models.

#### Demonstration

```python
import time
import torch
from torch import nn

model = nn.Sequential(nn.Linear(512, 1024), nn.ReLU(), nn.Linear(1024, 512), nn.ReLU(), nn.Linear(512, 10)).eval()
qmodel = torch.ao.quantization.quantize_dynamic(model, {nn.Linear}, dtype=torch.qint8)
x = torch.randn(64, 512)

def bench(m, n=50):
    with torch.no_grad():
        start = time.perf_counter()
        for _ in range(n):
            m(x)
    return (time.perf_counter() - start) / n * 1000

with torch.no_grad():
    agree = (model(x).argmax(1) == qmodel(x).argmax(1)).float().mean().item()
print(f"fp32 {bench(model):.2f} ms, int8 {bench(qmodel):.2f} ms, prediction agreement {agree:.2f}")
```

#### Practical exercise

Quantise your exported product classifier, then measure accuracy, p50 and p95 latency and file size for the original and quantised models. Recommend one for production.

#### Knowledge check

1. What does quantisation change in a model?

2. What is knowledge distillation?

3. Which measurements should guide the choice of an optimised model?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It stores weights, and sometimes activations, in lower-precision formats such as 8-bit integers.
2. Training a smaller student model to reproduce the outputs of a larger teacher model.
3. Accuracy on your data, latency percentiles, memory and cost per prediction on the target hardware.

**Competency:** `AI_DL_DEPLOY_01`

**Evidence:** Student measures optimisation trade-offs and makes a justified recommendation.

### Lesson 20: Module Project Workshop: Product Image Classifier

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the product image classifier project.
- Apply training, evaluation and deployment practices from the module.
- Prepare the evaluation report and model card.

#### Narration script

In the module project, you build an image classifier that sorts product photos uploaded by sellers on an online marketplace into six categories, and you serve it efficiently on CPU.

The project rewards engineering discipline: clean data pipelines, honest evaluation with a held-out test set, documented experiments and a fast, verified inference service.

The marketplace runs on modest CPU servers, so your model must respond within 150 milliseconds at the 95th percentile on the reference machine.

#### Visual direction

- Project architecture: image folders, training pipeline, experiment logs, exported model, inference API.
- Latency budget bar showing the 150 ms limit.
- Evaluation report structure with per-class results and confusion matrix.

#### Demonstration

Demonstrate the starter repository: dataset download script, training configuration file, evaluation script producing a confusion matrix and a FastAPI inference stub loading an ONNX model.

#### Practical exercise

Download the dataset, run the baseline configuration and submit your training plan with your chosen architecture, augmentation and target metrics.

#### Knowledge check

1. What latency requirement must the deployed model meet?

2. Why must the test set be held out until the end?

3. Which deployment format does the starter service load?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 150 milliseconds or less at the 95th percentile on the reference CPU machine.
2. So the reported accuracy is an unbiased estimate of performance on new images.
3. An ONNX model run with ONNX Runtime.

**Competency:** `AI_DL_DEPLOY_01`

**Evidence:** Student runs the baseline and submits a training plan with target metrics.

## 5. Module project: product image classifier

### Scenario

An online marketplace receives thousands of product photos a day from sellers. Categorising them by hand is slow and inconsistent. The marketplace wants a model that assigns one of six categories (clothing, electronics, furniture, kitchenware, toys, books) and flags low-confidence images for human review.

### Requirements

1. Training pipeline with configuration files, augmentation, transfer learning and early stopping.
2. Experiment log of at least six runs with clear comparisons.
3. Evaluation on a held-out test set: accuracy, per-class precision and recall, confusion matrix and analysis of 20 misclassified images.
4. A confidence threshold below which images go to human review, chosen to keep the error rate among auto-accepted images under 3%.
5. Model exported to ONNX and optionally quantised, verified against PyTorch outputs.
6. FastAPI service accepting an image upload and returning category, confidence, review flag and model version, meeting the latency target.
7. Model card covering data, performance, limitations and the review process.

### Deliverables

- Git repository with README, configuration, code, tests and Dockerfile.
- Evaluation report and model card.
- Recorded demonstration of no more than 5 minutes.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Data pipeline and augmentation choices, justified | 10 |
| Training implementation: correct loop, transfer learning, regularisation, reproducibility | 20 |
| Experiments: systematic comparison and clear conclusions | 10 |
| Evaluation: held-out test, per-class analysis, error analysis, threshold choice | 20 |
| Export, optimisation and verification | 15 |
| Inference service: correctness, validation, tests, latency target | 15 |
| Model card and documentation | 10 |

Total: 100 marks.

## 7. Automated tests

- Training smoke test: one epoch on a 60-image subset completes on CPU without errors.
- Hidden test set: the platform runs the submitted ONNX model on 600 hidden images; accuracy must exceed 85%.
- Export verification: ONNX and PyTorch outputs agree within a tolerance on 50 sample images.
- Review threshold: on the hidden set, the error rate among auto-accepted images must be below 3%.
- API tests: valid image returns the required fields; invalid file types return 415 or 422; `/health` returns 200.
- Latency test: p95 latency under 150 ms over 200 requests on the reference container.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: training loop, architectures, regularisation, attention | 15 |
| B | Short answers and calculations: parameter counts, output shapes, attention weights, optimisation trade-offs | 20 |
| C | Debugging case: read training logs and code excerpts, identify three faults and propose fixes | 25 |

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_DL_FOUNDATIONS_01` | 01, 02, 03, 04, 05 | Student compares linear and neural models and justifies model family choices. Student implements gradient descent with autograd and explains gradient accumulation. Student defines a model and calculates its parameter count correctly. Student writes correct training and evaluation loops and interprets loss curves. Student implements mini-batch training and reports batch size trade-offs with measurements. |
| `AI_DL_TRAINING_01` | 06, 07, 08, 09, 16, 17 | Student demonstrates and explains gradient flow differences between activations. Student compares optimisers and learning rates with evidence and recommends a configuration. Student demonstrates the effect of each regularisation technique with learning curves. Student stabilises a failing network using normalisation and clipping. Student measures GPU training performance with and without mixed precision. Student diagnoses and fixes broken training scripts with evidence. |
| `AI_DL_ARCHITECTURES_01` | 10, 11, 12, 13, 14, 15 | Student builds and trains a CNN and explains its advantage over a fully connected network. Student builds justified augmentation and evaluation pipelines. Student compares training strategies and shows the benefit of transfer learning. Student trains a sequence model and compares it with a non-sequential baseline. Student implements attention and verifies it against PyTorch. Student trains embeddings and evaluates nearest neighbours. |
| `AI_DL_DEPLOY_01` | 18, 19, 20 | Student exports a model, verifies output equivalence and measures latency. Student measures optimisation trade-offs and makes a justified recommendation. Student runs the baseline and submits a training plan with target metrics. |

## 10. AI tutor notes

- **Debug with evidence:** when training fails, the tutor asks for the initial loss, the loss curve and the result of the single-batch overfit test before suggesting changes.
- **Shapes:** the tutor asks students to print tensor shapes at each layer when they report shape errors.
- **Compute awareness:** the tutor suggests small-scale experiments before long GPU runs and reminds students to stop idle cloud GPU instances.
- **Attention lesson:** the tutor can walk through a 3-token attention calculation step by step with real numbers.
- **Project integrity:** the tutor reviews training plans and code, explains errors and suggests experiments, but does not write the training pipeline or the service.

## 11. Production notes

- **Visuals:** convolution sliding windows, attention weight maps and loss curves are generated from real runs of the lesson code, so the numbers on screen match what students will see.
- **Compute in recordings:** training demonstrations are pre-run; video shows the command, a time-skip label and the results, never minutes of waiting.
- **Datasets:** the product image dataset is licensed for educational use or generated; it contains no people's faces.
- **Voice:** pronunciation entries for PyTorch, ResNet, ONNX, AdamW, GELU and bfloat16.
- **GPU access:** students without a GPU use the academy's cloud notebook allocation, capped per student, for Lessons 12, 16 and the project.

## 12. Completion criteria

A student completes AI 04 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 04, 08, 12, 14, 17 and 19.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
