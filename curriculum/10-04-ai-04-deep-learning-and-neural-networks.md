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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the two-moons dataset, two interlocking crescents of coloured points.*

Welcome to AI 04, Deep Learning and Neural Networks. In this module you will build, train, debug and deploy neural networks with PyTorch. We start by asking a simple question: why do we need neural networks at all, when logistic regression and gradient-boosted trees already work so well?

*On screen: logistic regression's straight decision boundary cutting awkwardly through the two crescents.*

Look at this dataset. It is called two moons: two crescent shapes that curl into each other. Logistic regression, which you know well by now, draws a straight boundary between classes. Here, a straight line cannot separate the crescents. However you place it, it cuts through both. The model reaches perhaps eighty-five per cent accuracy and cannot do better.

Now think about a much harder problem: recognising a shoe in a photo. The boundary between "shoe" and "not shoe" in the space of all possible pixel values is unimaginably complicated. No straight line, and no simple curve, can describe it.

*On screen: a multilayer perceptron diagram with input, two hidden layers and output, with activation functions marked between layers.*

A multilayer perceptron, the basic neural network, solves this by stacking layers. Each layer is a linear transformation, a matrix multiplication plus a bias, exactly as you learned in AI 02. Between the layers sit non-linear activation functions, such as ReLU.

Each layer transforms the data into a new representation. The first hidden layer might bend and stretch the space. The next layer works on that transformed version and bends it further. After several layers, the crescents that were tangled together in the original space can be pulled apart so that a simple boundary separates them.

Remember why the activations matter: without them, a stack of linear layers collapses into one linear layer, and you are back to a straight boundary. With them, and with enough layers and units, a network can approximate almost any function you need.

*On screen: the scikit-learn demonstration code, training logistic regression and an MLPClassifier, and plotting both decision boundaries.*

In the demonstration, we use scikit-learn to train both models on the two-moons data. Logistic regression draws its straight line. Then a small neural network, scikit-learn's MLPClassifier, with two hidden layers of sixteen units each. Look at its decision boundary: it curves smoothly between the crescents, following their shape. The accuracy on the test data rises to nearly a hundred per cent.

We will move to PyTorch from the next lesson, because it gives us full control. But scikit-learn shows the core idea in a few lines.

*On screen: two columns, deep learning shines and trees often win, with examples under each.*

So should you use neural networks for everything? No, and this is an important judgement.

Deep learning shines with unstructured data: images, audio, video and text. In these domains, the raw input is a huge array of numbers with no obvious features, and neural networks learn the features themselves. Deep learning also shines when you have large datasets, because big networks need lots of examples to learn well.

For small tabular datasets, the kind with a few thousand rows of customer records in columns, gradient-boosted trees from AI 03 often perform as well as neural networks, or better. They train in seconds, need less tuning and are easier to explain. Many experienced practitioners try boosted trees first on tabular problems and only reach for neural networks if there is a clear reason.

*On screen: the sentence "Choose deep learning because the problem needs it, not because it is fashionable."*

An AI engineer chooses deep learning because the problem needs it, not because it is fashionable. If someone proposes a neural network for a churn model with ten columns and five thousand rows, ask what it would gain over the boosted trees you already have, and measure it.

In this module, you will work mostly with problems where deep learning is the right tool: images, sequences and text. And you will finish by building and deploying an image classifier for an online marketplace.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a NumPy array and a PyTorch tensor side by side, with the tensor marked as able to live on a GPU and track operations.*

PyTorch is the deep learning framework we use throughout this programme. It is the most widely used framework in research and very common in industry. In this lesson you meet its core object, the tensor, and the feature that makes training possible, autograd.

A tensor is an array of numbers, just like a NumPy array. It has a shape, a data type and supports indexing, slicing, broadcasting and maths. If you are comfortable with NumPy, you are already most of the way there.

But a tensor can do two things a NumPy array cannot. It can live on a GPU, where calculations run much faster. And it can track every operation performed on it, so that PyTorch can compute gradients automatically.

*On screen: the demonstration code creating tensors with torch.tensor, torch.zeros and torch.randn, and printing their shapes and data types.*

Let us look at the code. We import torch. We create a tensor from a list with torch.tensor. We create a tensor of zeros with a given shape using torch.zeros, and a tensor of random numbers from a normal distribution with torch.randn.

We print the shape and the data type. Notice the default data type for numbers with decimals: float32, a 32-bit floating point number. Deep learning almost always uses 32-bit or smaller, because it is faster and uses less memory than the 64-bit default of NumPy.

Most of your NumPy habits carry over. Indexing and slicing work the same way. Broadcasting follows the same rules. Matrix multiplication uses the at operator. And you can convert between the two: torch.from_numpy turns an array into a tensor, and the numpy method turns a tensor on the CPU back into an array.

*On screen: a tensor being moved from CPU to GPU with the to method, and an error message when two tensors on different devices are combined.*

Now devices. Every tensor lives on a device: the CPU, or a GPU. You move a tensor with the to method, for example to the device "cuda" for an NVIDIA GPU. A common pattern is to choose the device once at the top of your script: use the GPU if one is available, otherwise the CPU.

Here is the rule to remember: tensors must be on the same device to be combined. If your model is on the GPU and your data is on the CPU, PyTorch raises an error saying it expected all tensors to be on the same device. When you see that message, check where each tensor lives.

*On screen: a small computational graph built as operations run: w times x, plus b, squared.*

Now autograd. When you create a tensor with requires_grad set to true, PyTorch records every operation performed on it, building the computational graph you met in AI 02.

When you compute a single number from those operations, such as a loss, and call backward on it, PyTorch walks back through the graph, applying the chain rule, and stores the gradient of the loss with respect to each tracked tensor in its grad attribute.

In the demonstration, we reproduce the example from AI 02. We create w and b with requires_grad, compute the prediction and the squared error, call backward and print w dot grad and b dot grad. We get exactly the values you calculated by hand.

*On screen: the same backward call run twice, with the gradient doubling the second time.*

Here is something that surprises almost everyone. Gradients accumulate by default. If you call backward a second time without resetting, the new gradients are added to the old ones. In the demonstration, we call backward twice and watch the gradient double.

PyTorch does this on purpose, because accumulating gradients is useful in some advanced situations. But in an ordinary training loop, you must reset the gradients on every step. Forgetting this is one of the most common PyTorch bugs. The model trains, but badly and strangely, because every update uses the sum of all past gradients. You will see how to reset them properly when we write the training loop in lesson 4.

*On screen: a short summary: tensors, devices, requires_grad, backward, grad, and the accumulation warning.*

To recap: tensors are arrays that can live on a GPU and track operations. Keep your tensors on the same device. Set requires_grad on tensors you want gradients for. Call backward on a scalar to compute them. Read them from grad. And reset them on every training step.

In the exercise, you will rewrite the gradient descent example from AI 02 using PyTorch tensors and autograd instead of hand-written gradients.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a class definition for a model, with the constructor and the forward method highlighted.*

In this lesson you build your first neural network in PyTorch. You will learn how models are defined as classes, the building blocks you will use most and how to inspect a model's size.

In PyTorch, a model is a class that inherits from nn.Module. It has two parts.

The constructor, the init method, creates the layers. This is where you say what the model contains: a linear layer of this size, an activation, another linear layer.

The forward method describes how data flows through those layers. It takes the input and returns the output, calling the layers in order.

You never call forward directly. You call the model itself, as if it were a function, and PyTorch calls forward for you, along with some useful bookkeeping.

*On screen: nn.Linear drawn as a weight matrix and a bias vector, with input and output sizes labelled.*

The most basic building block is nn.Linear. It holds a weight matrix and a bias, and computes a linear transformation: input times weights plus bias. You create it with the number of input features and the number of output features. A linear layer from twenty inputs to sixty-four outputs has a weight matrix of sixty-four by twenty and a bias of sixty-four values.

Activation functions add non-linearity. nn.ReLU is the most common. It has no weights. It simply applies the ReLU function to every value.

*On screen: the same model written two ways: as a class with a forward method and as an nn.Sequential stack.*

For a simple stack of layers, where data flows straight through each one in order, nn.Sequential saves you writing a forward method. You pass the layers in order, and the Sequential module runs them one after another. In the demonstration, we define the same two-layer network both ways, a custom class and a Sequential, and show that they behave identically.

Use Sequential for simple stacks. Use a custom class when the data flow is more interesting, such as when an input is used in two places, or a layer's output is added back to its input, which you will meet in transformers.

*On screen: the model printed, followed by a loop over its named parameters showing each shape.*

When you assign a layer as an attribute in the constructor, PyTorch automatically registers its weights as parameters of the model. That is how the optimiser finds them later: it asks the model for its parameters and updates all of them.

You can inspect them. Printing the model shows its structure. Looping over named_parameters shows each weight and bias with its shape.

*On screen: a parameter count computed with a one-line sum, then an estimate of memory in megabytes.*

Counting parameters is a useful habit. Sum the number of elements in every parameter, and you get the model's size. Our small network has a few thousand parameters. Image models have millions. Large language models have billions.

The count helps you estimate memory and training time. Each parameter in float32 takes four bytes. A model with ten million parameters needs about forty megabytes just for its weights, and several times that during training, because the gradients and optimiser state also need memory. You will use this in lesson 16 when we discuss GPU memory.

*On screen: a model's output for a batch of three examples and four classes: raw numbers, some negative, not summing to one.*

One last important point. For classification, a model's output is usually raw scores, called logits, one per class. They are not probabilities. They can be negative, and they do not sum to one.

The loss function, not the model, applies softmax. PyTorch's CrossEntropyLoss expects raw logits and applies softmax internally, in a way that is numerically stable. If you add a softmax at the end of your model and then use CrossEntropyLoss, softmax is applied twice, and the model trains poorly without any error message. This is a classic bug, and you will see it again in lesson 17.

When you need probabilities for a user, apply softmax to the logits at prediction time.

In the exercise, you will define a network for the two-moons data, print its structure, count its parameters and pass a batch through it to check the output shape.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a loop diagram with five steps arranged in a circle: batch, forward, loss, backward and step.*

This lesson is the heart of the module. You will write a training loop. Unlike scikit-learn, where fit hides everything, PyTorch makes you write the loop yourself. That gives you full control, and full responsibility.

Once you understand this loop, you understand how every neural network is trained, from the smallest classifier to the largest language model. The details change. The loop does not.

*On screen: the training loop code with each of the five parts highlighted in turn.*

Each training step has five parts.

First, take a batch of training data: some inputs and their labels.

Second, run the forward pass. Call the model on the inputs to get its predictions, the logits.

Third, compute the loss by comparing the predictions with the labels, using a loss function such as CrossEntropyLoss.

Fourth, call backward on the loss to compute the gradients of the loss with respect to every parameter.

Fifth, call the optimiser's step method to update the weights using those gradients.

And before the backward call, zero the previous gradients with the optimiser's zero_grad method. Remember lesson 2: gradients accumulate. If you forget zero_grad, every step uses the sum of all previous gradients.

One pass through the whole training set, batch by batch, is called an epoch. Training usually runs for many epochs.

*On screen: the evaluation loop code, with model.eval and torch.no_grad highlighted.*

Evaluation is different, and there are two details you must get right.

Call model.eval before evaluating. Some layers behave differently during training and evaluation. Dropout, which you will meet in lesson 8, switches off random units during training and must use all units during evaluation. Batch normalisation uses batch statistics during training and stored statistics during evaluation. model.eval switches them to evaluation behaviour. Then call model.train before training again.

Wrap the evaluation loop in torch.no_grad. This tells PyTorch not to record operations for gradients, because you are not going to call backward. It saves memory and time, often a great deal.

Inside the evaluation loop, run the forward pass, compute the loss and any metrics you care about, such as accuracy, and accumulate them over all batches.

*On screen: two loss curves plotted over epochs: training loss and validation loss.*

Record the training loss and the validation loss for every epoch, and plot them. These curves are your main window into what the model is doing.

If both curves fall and level off together, the model is learning well.

If both stay high, the model is underfitting: it is too simple, or the learning rate is wrong, or there is a bug.

If the training loss keeps falling but the validation loss starts rising, the model is overfitting: it has started memorising the training data. The point where validation loss is lowest is where the model generalises best. You will learn to stop there automatically in lesson 8.

*On screen: the complete demonstration script training the two-moons network, printing losses and accuracy per epoch.*

In the demonstration, we write the complete script for the two-moons network from the last lesson. We create the model, the CrossEntropyLoss and an Adam optimiser. We write the training loop and the evaluation loop as two small functions. Then we run twenty epochs, printing the training loss, validation loss and validation accuracy after each.

Watch the numbers. The training loss falls quickly. The validation accuracy climbs to nearly a hundred per cent. Then we plot the two loss curves, and they fall together.

*On screen: the same script with zero_grad deliberately removed, and the resulting erratic loss curve.*

Finally, we deliberately break it. We remove the zero_grad call and run again. The loss jumps around erratically and does not settle. There is no error message. That is exactly why you need to know what correct training looks like: PyTorch will not tell you when your loop is wrong.

In the exercise, you will write the training and evaluation loops yourself for a small tabular dataset, plot the curves and describe what they show.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a folder containing ten thousand product images, too many to load into memory at once.*

In the last lesson, the whole dataset fitted in a single tensor. Real datasets rarely do. Ten thousand high-resolution images will not fit in memory, and they may need resizing and other processing before use. In this lesson you learn how PyTorch separates what a dataset is from how it is loaded.

*On screen: a Dataset class with two methods highlighted: len and getitem.*

A Dataset class answers two questions. How many items are there? And what is item number i?

You answer the first with a len method, which returns the number of items. You answer the second with a getitem method, which takes an index and returns that item, usually as a pair: the input tensor and its label.

For an image dataset, getitem might look up the file path for item i, read the image from disk, apply transformations such as resizing and conversion to a tensor and return the image tensor and its label. The image is only read when it is needed, so the whole dataset never has to be in memory at once.

*On screen: the demonstration code for a custom Dataset that reads a CSV of image paths and labels.*

In the demonstration, we write a custom Dataset for product images. The constructor reads a CSV file listing each image's path and category, and stores the list. The len method returns the length of the list. The getitem method opens the image at position i, applies a transformation pipeline and returns the tensor and the category number.

We test it by asking for item zero and printing the shape of the image tensor and the label. Always test a dataset like this before training with it. A dataset that returns the wrong label for some items will train a bad model, and nothing will warn you.

*On screen: a DataLoader drawing shuffled batches of 64 from the dataset, with worker processes loading the next batches in parallel.*

A DataLoader wraps a dataset and does the work of producing batches. You give it the dataset, a batch size and whether to shuffle. When you loop over the DataLoader, it gives you one batch at a time: a tensor of inputs with the batch as its first dimension, and a tensor of labels.

The DataLoader can also load batches in parallel using worker processes, set with the num_workers argument. While the GPU is training on one batch, the workers are already reading and preparing the next ones from disk. This matters, because a GPU kept waiting for data is an expensive GPU doing nothing.

*On screen: a gradient estimated from a single example, a mini-batch and the whole dataset, with their noise levels shown.*

Why mini-batches at all? This is the stochastic gradient descent idea from AI 02. Using the whole dataset for every step is slow. Using one example at a time gives a very noisy gradient and uses the hardware poorly. A mini-batch of tens or hundreds of examples is a good compromise: a reasonably accurate gradient, computed efficiently in parallel.

*On screen: a table of batch size trade-offs: memory, hardware efficiency and generalisation.*

Batch size is a trade-off. Larger batches use the hardware more efficiently, because GPUs are designed to process many examples in parallel. But they need more memory, and very large batches can generalise slightly worse, sometimes needing adjustments to the learning rate. Smaller batches use less memory and add useful noise to training, but take longer per epoch.

Common choices are between thirty-two and two hundred and fifty-six. If you run out of memory, reduce the batch size.

*On screen: a training DataLoader with shuffle set to true and a validation DataLoader with shuffle set to false, built from separate datasets.*

Two rules about shuffling. Shuffle the training data every epoch, so the model does not see the examples in the same order each time and cannot learn anything from the order. The DataLoader does this when shuffle is true.

And never shuffle in a way that mixes training and validation data. Create separate datasets for training and validation, split before any loading, and give each its own DataLoader. The validation loader does not need shuffling at all.

In the exercise, you will write a Dataset for a CSV of tabular data, wrap it in DataLoaders and update your training loop from the last lesson to use them.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the sigmoid, tanh, ReLU and GELU curves drawn side by side, with their gradients drawn beneath.*

Activation functions do more than add non-linearity. They shape how signals flow forward through a network and how gradients flow backward during training. In this lesson you compare the main activation functions, learn why deep networks were once so hard to train and see why the starting values of the weights matter.

*On screen: the sigmoid curve with its flat regions at both ends shaded, and its gradient peaking at only 0.25.*

Start with sigmoid, which you met in logistic regression, and its close relative tanh. Both squash their inputs into a narrow range: zero to one for sigmoid, minus one to one for tanh.

Look at their gradients. For inputs near zero, the gradient is reasonable. But for large positive or negative inputs, the curves are almost flat, and the gradient is almost zero. Even at its best, the gradient of sigmoid is only a quarter.

*On screen: a deep network with ten layers, and the gradient shrinking as it flows back through each layer towards the input.*

Now recall the chain rule from AI 02. In a deep network, the gradient for an early layer is a product of factors from every layer it passes back through. If each factor is a quarter or less, multiplying ten of them gives a number around one millionth. The gradient vanishes. The early layers barely learn, while the later layers do all the work.

This vanishing gradient problem is a major reason why deep networks were so hard to train for many years.

*On screen: the ReLU function, flat at zero for negative inputs and a straight line with slope one for positive inputs.*

ReLU changed this. ReLU outputs zero for negative inputs and passes positive inputs through unchanged. Its gradient is zero for negative inputs and exactly one for positive inputs.

That one is the key. For units that are active, the gradient passes back without shrinking. Deep networks with ReLU are much easier to train than deep networks with sigmoid, and ReLU became the standard choice for hidden layers.

ReLU has a weakness: a unit whose inputs are always negative outputs zero and gets zero gradient, so it can stop learning entirely. These are sometimes called dead units. Variants such as leaky ReLU, which allows a small slope for negative inputs, address this.

*On screen: the GELU curve, a smooth version of ReLU with a slight dip below zero.*

GELU is a smooth variant of ReLU. Instead of a sharp corner at zero, it curves gently, with a slight dip below zero for small negative inputs. GELU is the standard activation in transformers, including the language models you will study in AI 05.

Sigmoid has not disappeared. It is still used at the output when you need a value between zero and one, and inside certain gates in recurrent networks. But for hidden layers, use ReLU or GELU.

*On screen: activation histograms through ten layers, first shrinking to zero with small initial weights, then exploding with large initial weights, then stable with Kaiming initialisation.*

Now initialisation. Before training starts, every weight needs a value. Those starting values matter more than you might expect.

If the starting weights are too large, the values flowing through the network grow larger at every layer, and so do the gradients flowing back. They explode. If the starting weights are too small, values shrink at every layer and vanish.

Initialisation schemes such as Kaiming initialisation, designed for ReLU, and Xavier initialisation, designed for tanh, choose the scale of the random starting weights based on the size of each layer, so that signals keep a stable size as they pass through. PyTorch's layers use sensible default initialisations, so you rarely need to change them for ordinary networks.

*On screen: the demonstration, training the same ten-layer network with sigmoid and with ReLU and plotting the gradient size at each layer.*

In the demonstration, we build a ten-layer network twice, once with sigmoid activations and once with ReLU, and train each for a few steps. We plot the size of the gradient at each layer. With sigmoid, the gradients at the early layers are tiny. With ReLU, they stay a reasonable size all the way back. Then we look at the training curves: the ReLU network learns, and the sigmoid network barely moves.

When a deep network will not train, activations and initialisation are among the first things to check. You will add them to a debugging checklist in lesson 17.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a loss landscape with three paths down it: plain SGD zigzagging, momentum gliding and Adam taking an adaptive route.*

The optimiser decides how gradients become weight updates. Your choice of optimiser and learning rate can make the difference between a model that trains in an hour and one that never trains at all. In this lesson you compare the main optimisers, learn how to change the learning rate during training and learn a quick method for finding a good one.

*On screen: plain SGD steps zigzagging across a narrow valley.*

Start with plain stochastic gradient descent, SGD, which you implemented in AI 02. It steps directly against the gradient, scaled by the learning rate.

Plain SGD has a weakness. In a long, narrow valley, the gradient points mostly across the valley rather than along it, so SGD zigzags from side to side and makes slow progress towards the bottom.

*On screen: momentum building up speed along the valley floor, like a ball rolling downhill.*

Momentum fixes this. Instead of using only the current gradient, it keeps a running average of past gradients and steps in that direction. The zigzag components cancel out, because they keep changing sign. The component along the valley adds up, because it keeps pointing the same way. Like a ball rolling downhill, the optimiser builds up speed in consistent directions. SGD with momentum is still widely used, especially for image models.

*On screen: Adam adjusting a separate step size for each parameter, shown as arrows of different lengths.*

Adam goes further. It adapts the step size for each parameter separately, based on the history of that parameter's gradients. Parameters with consistently large gradients get smaller steps. Parameters with small or rare gradients get larger steps. It also includes a form of momentum.

The great practical advantage of Adam is that it works well with little tuning, across a very wide range of problems. That is why it is the common default, and the one you have used so far in this module.

AdamW is a variant that handles weight decay, a regularisation technique you will meet in the next lesson, in a better way, separating it from the gradient update. AdamW is the standard choice for transformers and language models.

*On screen: the learning rate drawn as a dial, labelled "the most important setting".*

Whichever optimiser you use, the learning rate is the most important setting. Too small and training crawls. Too large and the loss bounces around or explodes. Everything you learned about this in AI 02 applies here.

*On screen: a learning rate schedule chart: a short linear warm-up rising to a peak, then a smooth cosine decay down towards zero.*

The learning rate does not have to stay fixed. Learning rate schedules change it during training.

Cosine decay lowers the learning rate smoothly over the course of training, following the shape of a cosine curve. Early on, large steps make fast progress. Later, smaller steps let the model settle precisely into a good minimum.

Warm-up starts with a very small learning rate for the first few hundred steps, then increases it to the full value. At the start of training, the weights are random and the gradients can be large and unreliable. A full-size step at that moment can push the model into a bad region it never recovers from. Warm-up avoids this, and it is especially important for transformers.

A common combination is a short linear warm-up followed by cosine decay. PyTorch provides schedulers in its optim module, and you call the scheduler's step method once per step or epoch, after the optimiser step.

*On screen: three short training runs with learning rates of 1e-4, 1e-3 and 1e-2, and their loss curves after 200 steps.*

Now a practical method for finding a workable learning rate quickly. Try a few learning rates spaced by a factor of ten, such as ten to the minus four, ten to the minus three and ten to the minus two, each for a short run of a few hundred steps. Plot the loss curves.

The smallest learning rate falls slowly but steadily. The largest might fall fast and then become unstable or explode. Pick the largest learning rate that trains stably. Then, if you have time, refine with values in between.

In the demonstration, we do this for the two-moons network with Adam, then train fully with the chosen value and a cosine schedule with warm-up. We compare the final loss with a run using a fixed learning rate. In the exercise, you will compare SGD, SGD with momentum and Adam on the same problem and plot their loss curves together.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a training loss curve falling to almost zero while the validation loss curve rises after epoch eight.*

Neural networks have enormous capacity. Given enough training, a network can memorise its training data almost perfectly, including the noise and the odd cases. That is overfitting, and you can see it in these curves: training loss keeps falling, while validation loss turns and starts rising. In this lesson you learn the main regularisation techniques that push networks towards patterns that generalise.

*On screen: a network with a random selection of units greyed out, and a different random selection on the next batch.*

The first technique is dropout. During training, dropout randomly switches off a fraction of the units in a layer on every batch, for example half of them. Their outputs are set to zero for that batch. On the next batch, a different random set is switched off.

Why does this help? Because the network can never rely on any single unit always being there. It has to spread what it learns across many units, which makes its representations more robust and less likely to depend on quirks of the training data. You can think of it as training a large number of slightly different networks that share weights.

At evaluation time, all units are used. PyTorch scales the values during training so that the expected output is the same in both modes. This is exactly why model.eval matters, as you learned in lesson 4. If you forget it, dropout stays active during evaluation, and your predictions are noisy and worse than they should be.

In PyTorch, you add nn.Dropout layers, usually after activations, with the probability of dropping as the argument.

*On screen: weights being gently pulled towards zero on every update.*

The second technique is weight decay. Weight decay penalises large weights, pulling every weight slightly towards zero on each update. This is the same idea as the L2 regularisation of logistic regression in AI 03. Large weights let a network create sharp, complicated functions that fit noise. Keeping weights small keeps the function smoother and simpler.

With AdamW, you set weight decay directly as an argument to the optimiser. Typical values are small, such as 0.01.

*On screen: one product photo turning into several variations: cropped, flipped and with slightly different colours.*

The third technique, for images, is data augmentation: creating realistic variations of training images, such as crops, flips and colour changes. The model sees a slightly different version of each image every epoch, which makes memorisation much harder. You will learn it properly in lesson 11.

*On screen: a validation loss curve with a marker at its lowest point, the patience window shown after it and an arrow back to the best checkpoint.*

The fourth technique is early stopping, and it is simple and very effective. Watch the validation loss at the end of every epoch. Whenever it reaches a new best value, save a checkpoint of the model's weights. If it fails to improve for a set number of epochs, called the patience, stop training and restore the best checkpoint.

The result is the model from the point where it generalised best, before overfitting set in. A patience of five to ten epochs is common. Too short, and a temporary plateau stops training too early. Too long, and you waste time.

*On screen: the early stopping code, with the best loss, the counter and the checkpoint save highlighted.*

In the demonstration, we write early stopping in a few lines. We keep track of the best validation loss and a counter. After each epoch, if the validation loss improved, we save the model's state dictionary and reset the counter. If not, we increase the counter. If the counter reaches the patience, we stop. Finally, we load the best saved weights.

*On screen: four pairs of learning curves, each labelled with its diagnosis.*

Finally, learn to diagnose problems from learning curves.

Training and validation loss both high and flat: underfitting. The model is too small, the learning rate is wrong or there is a bug. Regularisation will make this worse.

Training loss low, validation loss high and rising: overfitting. Add dropout, weight decay or augmentation, collect more data or stop earlier.

Both falling together and levelling off close to each other: a good fit.

Validation loss jumping around wildly: the validation set may be too small, or the learning rate too high.

In the exercise, you will train an overfitting network, then add dropout, weight decay and early stopping one at a time, plotting the curves after each change.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the distribution of a layer's inputs shifting and spreading out as training progresses.*

As a network trains, every weight keeps changing. That means the inputs to each layer keep shifting, because they are the outputs of the layers before. Each layer is trying to learn while the ground moves beneath it. In this lesson you learn how normalisation layers stabilise training, how gradient clipping prevents destructive updates and what to do when the loss suddenly becomes NaN.

*On screen: activations rescaled to a mean of zero and a standard deviation of one, then adjusted by a learned scale and shift.*

Normalisation layers rescale activations to a stable range. The idea is the same as standardising features, which you did in AI 02 and AI 03: subtract the mean and divide by the standard deviation. Then the layer applies a learned scale and shift, so the network can still choose the range that works best.

The difference between the two main types is what they compute the mean and standard deviation over.

*On screen: a batch of examples drawn as a grid, with batch normalisation computing statistics down each column and layer normalisation computing statistics across each row.*

Batch normalisation normalises each feature across the examples in a batch. It is common in convolutional networks for images, where it made very deep networks much easier to train.

But because it depends on the other examples in the batch, it behaves poorly with very small batches, and it behaves differently in training and evaluation. During training it uses the current batch's statistics. During evaluation it uses running averages collected during training. That is another reason model.eval matters.

Layer normalisation normalises across the features of each single example. It does not depend on the batch at all, so it works the same with any batch size and the same in training and evaluation. That makes it well suited to sequences of varying length, and it is standard in transformers.

*On screen: one bad batch producing a huge gradient, causing a giant step that throws the weights far from where they were.*

Now gradient clipping. Occasionally, a single unusual batch produces a very large gradient. Without protection, the optimiser takes a huge step, which can undo hours of progress or push the weights into a region where the loss explodes.

Gradient clipping caps the size of the gradient before each update. The most common form, clipping by norm, computes the overall length of the gradient vector across all parameters. If it exceeds a maximum, such as one, the whole gradient is scaled down to that length. The direction stays the same, and only the size is limited.

In PyTorch, you call clip_grad_norm_ after backward and before the optimiser step. It returns the original norm, which is worth logging: a sudden spike in the gradient norm is an early warning of instability. Clipping is routinely used with recurrent networks and transformers.

*On screen: a training log showing normal losses and then the letters NaN appearing and never going away.*

Finally, NaN losses. NaN stands for "not a number". It appears when a calculation produces an undefined result, and once it appears, it spreads through every calculation it touches. The loss becomes NaN and stays NaN. Training is ruined.

When this happens, work through a short list.

Check the learning rate first. Far too high a learning rate is the most common cause. Try a value ten times smaller.

Look for division by zero, for example normalising by a standard deviation that is zero.

Look for the log of zero, for example computing a log of probabilities that underflowed to zero. This is one reason to use PyTorch's built-in loss functions, which are designed to avoid it.

Look for exploding values, which gradient clipping and normalisation help prevent.

And check the data: a single NaN or infinite value in the input data will poison everything downstream.

*On screen: anomaly detection mode enabled, with an error message pointing to the exact operation that produced the NaN.*

If you still cannot find it, PyTorch has an anomaly detection mode. With it enabled, PyTorch checks every operation during the backward pass and raises an error at the exact operation that produced the NaN, with a traceback. It slows training down considerably, so use it only while debugging.

In the demonstration, we add layer normalisation and gradient clipping to a small network trained with a deliberately high learning rate. Without them, the loss becomes NaN within a few dozen steps. With them, it trains stably. Then we plant a NaN in the input data and use anomaly detection to find it.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a 224 by 224 colour image, with the number of input values, about 150,000, shown beside it.*

In this lesson you learn convolutional neural networks, usually called CNNs, the architecture that transformed computer vision. You will understand why ordinary fully connected networks are a poor fit for images and how convolution solves the problem.

Start with the problem. A colour image of 224 by 224 pixels has three colour channels, so it contains about one hundred and fifty thousand values. If you connected every one of those values to every unit in a first layer of a thousand units, that single layer would need about a hundred and fifty million weights.

That is enormously wasteful. And worse, it ignores the structure of images. In a fully connected layer, every pixel is treated as unrelated to its neighbours, and a pattern learned in the top left corner tells the network nothing about the same pattern in the bottom right.

*On screen: a small 3 by 3 filter sliding across an image, producing a feature map that lights up wherever vertical edges appear.*

A convolutional layer takes a completely different approach. It slides a small filter, such as three by three pixels, across the image. At each position, it computes a weighted sum of the pixels under the filter. The result, across all positions, is a new grid called a feature map.

A filter acts as a pattern detector. One filter might respond strongly to vertical edges, wherever they occur. Another responds to horizontal edges, another to a particular texture. A convolutional layer has many filters, each producing its own feature map.

*On screen: the same filter weights used at every position in the image, labelled weight sharing.*

The key idea is weight sharing. The same filter weights are used at every position in the image. A three by three filter across three colour channels has only twenty-seven weights, plus a bias, however big the image is.

Weight sharing gives CNNs two great advantages. They are efficient: far fewer weights than a fully connected layer. And they recognise a pattern in any position: an edge detector learned from edges in one part of the image works everywhere.

*On screen: stride shown as the filter jumping two pixels at a time, padding shown as a border of zeros around the image and pooling shown as a 2 by 2 window keeping its maximum.*

Three more terms.

Stride sets how far the filter moves at each step. A stride of one moves one pixel at a time. A stride of two skips every other position and roughly halves the size of the output.

Padding adds a border, usually of zeros, around the image so the filter can be centred on edge pixels. With the right padding, the output keeps the same height and width as the input.

Pooling layers reduce the spatial size. Max pooling takes each small window, such as two by two, and keeps only the largest value. This halves the height and width, keeping the strongest responses while making the network more tolerant of small shifts in position.

*On screen: visualisations of what each depth of a CNN responds to: edges, then textures, then parts such as wheels and eyes, then whole objects.*

A CNN stacks these layers: convolution, activation, sometimes pooling, repeated several times. As the image passes through, the spatial size shrinks and the number of feature maps grows.

What the layers learn follows a striking pattern. Early layers learn edges and colour patches. Middle layers combine them into textures and simple shapes. Deeper layers combine those into parts, such as a wheel, an eye or a shoe heel, and finally into whole objects. Nobody programs these. They emerge from training.

*On screen: the demonstration code for a small CNN with two convolutional blocks and a final linear layer, with the tensor shape printed after each block.*

In the demonstration, we build a small CNN for classifying small clothing images into ten categories. It has two blocks, each a convolution, a ReLU and a max pooling layer, followed by a flatten step and a linear layer that produces ten logits.

We pass a batch through and print the shape after each block, practising the habit from AI 02. The height and width halve after each pooling layer, while the number of channels grows. Then we count the parameters and compare with a fully connected network that reaches similar accuracy. The CNN has far fewer parameters and reaches better accuracy.

In the exercise, you will calculate the output shape of several convolution layers by hand, then check your answers in PyTorch.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a folder named train with six subfolders, one per product category, each full of images.*

Image projects follow a common pattern, and once you know it, you can set up a new image classification project in minutes. In this lesson you learn to load image folders, build transformation pipelines, use data augmentation correctly and handle a few practical issues specific to images.

*On screen: the ImageFolder code pointing at the train directory, and the class names it discovered printed out.*

The usual way to organise image data is one folder per class. A folder named train contains a subfolder for shoes, one for bags, one for watches and so on, each full of images. A separate folder named val has the same structure for validation.

torchvision, PyTorch's companion library for vision, provides ImageFolder, which reads this structure automatically. Point it at the train folder, and it finds the class names from the subfolder names, assigns each class a number and creates a Dataset of every image with its label. Then you wrap it in a DataLoader, exactly as in lesson 5.

*On screen: a transformation pipeline built with Compose: resize, convert to tensor and normalise.*

Each image passes through a transformation pipeline before it reaches the model. You build it with transforms.Compose, listing the steps in order. A minimal pipeline resizes the image to a fixed size, converts it to a tensor with values between zero and one and normalises it.

*On screen: one product photo turning into eight augmented versions: different crops, a horizontal flip, a slight rotation and small changes in brightness.*

Now data augmentation. Augmentation creates realistic variations of each training image as it is loaded: a random crop, a horizontal flip, a small rotation, a slight change in brightness or colour. Because the transformations are random, the model sees a slightly different version of each image every epoch.

That makes memorisation much harder. The model cannot learn that "the shoe is always exactly here, at exactly this brightness". It has to learn what a shoe actually looks like. Augmentation is one of the most effective ways to reduce overfitting on image tasks, especially with small datasets.

*On screen: two examples: a flipped handbag that still looks like a handbag, and a flipped road sign whose arrow now points the wrong way.*

But augmentation must reflect reality. Ask yourself: could this variation genuinely appear in the real data, without changing the label?

Flipping a product photo horizontally is fine. A handbag photographed from the other side is still a handbag. But flipping an image of text makes it unreadable. Flipping a road sign with an arrow changes its meaning. Rotating a photo of a digit six by a hundred and eighty degrees turns it into a nine. Large colour changes would be wrong if colour is what distinguishes the classes, for example ripe and unripe fruit.

Choose augmentations that match how the real images vary.

*On screen: two pipelines side by side: a training pipeline with augmentation and a validation pipeline with only resize, centre crop and normalise.*

And here is a strict rule: augment the training set only, never validation or test data. The validation and test sets must represent the real images the model will see, so their pipeline is fixed and deterministic: resize, centre crop, convert and normalise. If you augment validation images, your scores measure performance on distorted images, not real ones.

In practice, this means two separate pipelines: one for training with augmentation, and one for validation and testing without.

*On screen: the normalisation step showing the mean and standard deviation values for each colour channel used by pretrained models.*

Normalisation deserves a note. You subtract a mean and divide by a standard deviation for each colour channel. For a model you train from scratch, you can compute these from your training images. But for pretrained models, which you will use in the next lesson, you must use the values the model was trained with. Most pretrained image models in torchvision expect specific ImageNet values, and the model's documentation gives them. Using different values means the model receives inputs that look strange to it, and its accuracy drops.

*On screen: a bar chart of images per class, with one class far smaller than the others.*

Finally, class imbalance. Image datasets are often imbalanced: thousands of shoe photos, a few hundred watches. Everything you learned in AI 03 applies. Use per-class metrics, not only overall accuracy. Consider class weights in the loss function. And look at the confusion matrix to see which classes are confused with each other.

In the demonstration, we set up the full pipeline for the marketplace product images you will use in the module project, display a grid of augmented training images to check the augmentations look realistic and check the class counts. Always look at your augmented images. It is the quickest way to catch an augmentation that destroys the information the model needs.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a large pretrained model drawn as a stack of layers, with the final layer labelled "1,000 ImageNet classes".*

Training a large image model from scratch needs millions of labelled images and a great deal of compute. Most teams have neither. Transfer learning solves this, and it is one of the most practically important techniques in this module. In this lesson you learn why it works and how to use it.

Transfer learning starts from a model that someone has already trained on a large dataset, such as ImageNet, a collection of over a million images in a thousand categories. You take that model and adapt it to your own task.

*On screen: the layers of the pretrained model with their learned features: general edges and textures at the start, ImageNet-specific objects at the end.*

Why does this work? Remember from lesson 10 what the layers of a CNN learn. The early layers detect general features: edges, corners, colours, textures. Those are useful for almost any image task. Edges in a photo of a handbag are much like edges in a photo of a dog.

Only the final layers are specific to the original thousand classes. So most of what the pretrained model learned is reusable. You only need to teach it the last step: how to combine those general features into your own categories.

*On screen: the final classification layer being removed and replaced with a new layer with six outputs, while the rest of the model is shown locked.*

The simplest approach has three steps.

Load a pretrained model, for example a ResNet or an EfficientNet from torchvision, with its pretrained weights.

Replace the final classification layer. The original has a thousand outputs. Replace it with a new linear layer with one output per class in your task, six for the marketplace.

Freeze the rest. Set requires_grad to false on all the original layers, so their weights do not change. Then train only the new head.

Training only the head is fast, because only a small number of weights are learning, and it needs few images. With a few hundred images per class, you can often get good results in minutes.

*On screen: the frozen layers gradually unlocking from the top down, with a small learning rate labelled on the unlocked layers.*

The next step is fine-tuning. Once the head has trained, unfreeze some or all of the pretrained layers and continue training them together with the head, using a small learning rate, often ten to a hundred times smaller than you used for the head.

Why small? The pretrained weights are already good. You want to adjust them gently to suit your images, not overwrite what they learned. A large learning rate would quickly destroy the useful features, a problem sometimes called catastrophic forgetting. A common refinement is to use an even smaller learning rate for the earliest layers, which hold the most general features, than for the later ones.

*On screen: a results table: a CNN trained from scratch, a frozen pretrained model with a new head and a fine-tuned pretrained model, with validation accuracy for each.*

In the demonstration, we compare three approaches on the marketplace product images, with a few hundred images per class.

A small CNN trained from scratch, like the one from lesson 10, reaches modest accuracy and overfits quickly.

A pretrained ResNet with a new head and frozen layers reaches much higher accuracy after a few epochs.

The same model fine-tuned with a small learning rate improves a little further.

That pattern is typical. With limited data, transfer learning usually beats a model trained from scratch by a wide margin. It is the default starting point for almost every practical image task.

*On screen: a checklist: use the pretrained model's normalisation values, match its expected input size, start with the head, then fine-tune gently.*

A few practical points. Use the normalisation values and input size the pretrained model expects, as you learned in the last lesson. Start by training only the head, then fine-tune. Check that the frozen layers really are frozen, by counting the trainable parameters before and after freezing. And remember that the pretrained model is in training mode by default, so call model.eval for evaluation, particularly because these models contain batch normalisation layers.

Transfer learning is not only for images. The same idea, start from a model trained on a large general dataset and adapt it, is how almost all modern language models are used. You will see it again in AI 05, where pretrained language models are fine-tuned for specific tasks.

In the exercise, you will train the head of a pretrained model on a new image dataset, then fine-tune it, and report the accuracy of each stage with a confusion matrix.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: four kinds of sequence: a sentence, a sound wave, a line of sensor readings and a list of card transactions.*

So far, our networks have processed fixed-size inputs: a row of features or an image. But much of the world comes in sequences, where order matters and lengths vary. Sentences. Speech. Sensor readings from a machine. A customer's transactions over time. In this lesson you learn the classic architecture for sequences, the recurrent network, and its limitations, which explain why the transformer was invented.

*On screen: the sentences "the dog bit the man" and "the man bit the dog", with the same words in a different order.*

Why do sequences need special treatment? Because order carries meaning. "The dog bit the man" and "the man bit the dog" contain exactly the same words. A model that just counts words, like TF-IDF from AI 03, cannot tell them apart. And sequences vary in length: one review has five words, another has five hundred. A fixed-size input layer cannot handle that directly.

*On screen: a recurrent network unrolled over time, reading one word per step and passing a hidden state arrow from each step to the next.*

A recurrent neural network, or RNN, reads a sequence one step at a time. At each step, it takes two inputs: the current item, such as a word's embedding, and a hidden state, a vector that summarises everything it has seen so far. It combines them to produce a new hidden state, which it passes to the next step.

Think of it like reading a sentence while keeping a running mental summary. After the last word, the final hidden state is a summary of the whole sequence, which can be passed to a linear layer to classify it, for example as a positive or negative review.

Because the same weights are used at every step, an RNN can handle sequences of any length.

*On screen: an LSTM cell with three gates labelled forget, input and output, and a separate cell state line running straight through.*

Plain RNNs struggle with long sequences. The gradient must flow back through every step, and you know from lesson 6 what happens to products of many small factors: they vanish. Plain RNNs effectively forget what they saw more than a few dozen steps ago.

The LSTM, short for long short-term memory, was designed to fix this. It adds a separate memory, the cell state, and three gates that learn to control it. The forget gate decides what to remove from memory. The input gate decides what new information to store. The output gate decides what to reveal as the hidden state. Information can flow along the cell state across many steps with little change, which helps the network remember over longer sequences.

*On screen: the demonstration code using nn.LSTM on a batch of padded sequences, with the output shapes printed.*

In the demonstration, we use PyTorch's nn.LSTM layer to classify short customer messages. Each message is converted to a sequence of token embeddings. Because messages have different lengths, we pad the shorter ones with a special padding value so they can form a batch. We pass the batch through the LSTM, take the final hidden state for each message and feed it to a linear layer.

We print the shapes at each step: the input is batch by sequence length by embedding size, and the final hidden state is batch by hidden size. Then we train it briefly and check its accuracy.

*On screen: two limitations listed: a strictly sequential chain of steps, and early words fading in a long passage.*

Recurrent networks have two important limitations.

First, they process steps one after another. Step ten cannot be computed until step nine is finished. That means they cannot use parallel hardware fully. A GPU can do thousands of calculations at once, but an RNN can only work on one step of a sequence at a time. Training on long sequences and large datasets is slow.

Second, even with LSTMs, information from early in a long sequence still fades. Everything about the first paragraph of a document must be squeezed through a single hidden state vector, step by step, to reach the end. For long documents, that bottleneck loses information.

*On screen: an arrow from the RNN to the word "attention", and then to "transformer".*

These two limitations led directly to attention and the transformer, which you study next. Attention lets every position look directly at every other position, instead of passing information along a chain, and it processes all positions in parallel.

Recurrent networks are not obsolete. They remain useful for small, streaming tasks, where data arrives one step at a time and you need an updated prediction after each step, such as monitoring a sensor. And understanding them makes the design of the transformer much clearer.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the sentence "The bank by the river was flooded", with lines drawn from "bank" to every other word, the line to "river" thickest.*

This lesson covers the attention mechanism, the idea at the heart of the transformer and of every modern large language model. It is worth understanding properly, so we will go slowly, then implement it in a few lines of code.

Attention lets every position in a sequence look directly at every other position and decide how much each one matters to it.

Consider the sentence "The bank by the river was flooded." The word "bank" is ambiguous on its own: it could be a financial institution or the edge of a river. To understand it, you look at the other words, and "river" settles the question. Attention gives a network a way to do exactly this: when computing a new representation for "bank", it can draw strongly on "river" and only weakly on "the".

*On screen: one word's embedding turning into three vectors labelled query, key and value.*

Here is how it works. Each position produces three vectors, each computed by multiplying its embedding by a learned weight matrix.

The query asks: what am I looking for?

The key says: what do I contain?

The value carries the information to pass on if someone attends to me.

A helpful analogy is a library search. Your query is what you type into the search box. Each book has a key, its catalogue description. You compare your query with every key to see how well they match. Then you take information, the values, mostly from the books that matched best.

*On screen: the query for "bank" compared with the keys of every word by dot product, producing a row of scores.*

Step one: scores. For the position we are computing, take its query and compute the dot product with the key of every position. Recall from AI 02 that a dot product is large when two vectors point in similar directions. So a high score means "this key matches what I am looking for".

Step two: scale. Divide every score by the square root of the key dimension. With large vectors, dot products can become very large, which would push softmax towards giving almost all the weight to one position and make gradients tiny. Scaling keeps the scores in a sensible range. That is why the method is called scaled dot-product attention.

Step three: softmax. Pass the scaled scores through softmax, from AI 02, turning them into weights that are positive and sum to one.

Step four: weighted sum. Multiply each position's value by its weight and add them up. The result is the new representation for this position: a blend of information from the whole sequence, weighted by relevance.

*On screen: the whole calculation for every position at once, as matrices: Q times K transposed, scaled, softmax, times V.*

And here is the elegant part. We do not have to do this one position at a time. Stack all the queries into a matrix Q, all the keys into K and all the values into V. Then the whole calculation for every position at once is: Q times K transposed, divided by the square root of the dimension, softmax across each row, times V.

That is a couple of matrix multiplications. GPUs are built for exactly this, so attention runs in parallel across all positions. That is why transformers train so much more efficiently than the recurrent networks of the last lesson.

*On screen: the attention weight matrix as a grid, with the upper triangle greyed out by a causal mask.*

In self-attention, the queries, keys and values all come from the same sequence, so each word attends to the other words in its own sentence. This is the kind used inside language models.

For text generation, there is one more detail. A language model is trained to predict the next token. If each position could attend to future positions, it could simply look at the answer. So a causal mask is applied before the softmax: scores for future positions are set to minus infinity, which softmax turns into weights of exactly zero. Each position can only attend to itself and earlier positions.

*On screen: the demonstration code implementing scaled dot-product attention in a few lines, then comparing with PyTorch's built-in function.*

In the demonstration, we implement scaled dot-product attention from scratch in about five lines of PyTorch: matrix multiply, scale, optional mask, softmax, matrix multiply. We print the attention weights for a short example and check that each row sums to one. With the causal mask, we check that every weight above the diagonal is zero.

Then we compare our output with PyTorch's built-in scaled_dot_product_attention function. They match. In AI 05 you will see how transformers combine many attention heads with the other components you already know: linear layers, GELU, layer normalisation and residual connections.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: words floating in a space, with "cat", "dog" and "kitten" grouped together and "invoice", "payment" and "receipt" grouped elsewhere.*

You have already used embeddings in this programme. You computed cosine similarity between them in AI 02, and you used them for words in the LSTM demonstration. In this lesson you learn what embeddings really are, how to use them in PyTorch and how the text embedding models used for search are trained.

An embedding maps a discrete item, such as a word, a product or a customer, to a dense vector of numbers. Dense means every value is meaningful, unlike a one-hot vector, which is almost all zeros.

The values are not chosen by hand. They are learned during training, so that items used in similar ways end up close together in the vector space. Words that appear in similar contexts, such as "cat" and "kitten", end up near each other. Products bought by similar customers end up near each other.

*On screen: an nn.Embedding weight matrix with one row per item, and an index selecting row 42.*

In PyTorch, nn.Embedding is a lookup table. You create it with the number of items and the size of each vector, say ten thousand words and a hundred and twenty-eight dimensions. Internally, it is a weight matrix with ten thousand rows of a hundred and twenty-eight numbers.

Give it an index, such as forty-two, and it returns row forty-two. That is all it does. But because the rows are ordinary weights, they are trained by backpropagation like any other weights. As the model learns its task, the embeddings are adjusted to be useful for that task.

*On screen: a tabular model with a product category column feeding into an embedding layer, alongside numeric features.*

Embeddings are not only for words. They are a good way to handle categorical features with many values, which you met as a problem in AI 03. Instead of one-hot encoding a product code with five thousand values, give it an embedding of sixteen dimensions. The model learns which products behave similarly. This is common in recommendation systems and in neural networks for tabular data.

*On screen: a question and its correct answer pulled together in vector space, while unrelated texts are pushed apart.*

Now, how are the text embedding models used for search trained? Most of them use contrastive learning.

The training data consists of pairs of related texts: a question and its answer, a search query and the page a user clicked, a title and its article. The model embeds both texts. Training pulls the embeddings of each related pair closer together, raising their cosine similarity, and pushes them away from the embeddings of unrelated texts in the same batch.

After training on hundreds of millions of such pairs, the model places texts with related meanings close together in vector space, even when they share no words. "How do I get my money back?" ends up close to "Refund policy: returns within thirty days".

*On screen: a contrastive loss shown as a similarity matrix for a batch, with high values on the diagonal for matching pairs and low values elsewhere.*

In the demonstration, we look at a simplified version of the contrastive loss. For a batch of eight question and answer pairs, we compute the similarity between every question and every answer, giving an eight by eight matrix. The correct pairs are on the diagonal. The loss is cross-entropy that treats each row as a classification problem: for this question, which of the eight answers is the right one? Training raises the diagonal and lowers everything else.

Then we use a small pretrained sentence embedding model to embed a handful of customer questions and help articles, compute cosine similarities and rank the articles for each question. The cosine similarity you computed in AI 02 now has real meaning: it measures how related two texts are.

*On screen: the AI 07 retrieval diagram, with a question embedding being compared with document embeddings in a vector database.*

This is the foundation of everything you will build in AI 07. Retrieval-augmented generation embeds a question, finds the most similar document chunks by cosine similarity and gives them to a language model. Knowing how embeddings are trained also tells you their limits: they capture topical similarity well, but they can miss precise details such as product codes or negations, which is why you will combine them with keyword search later.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a CPU with a few large cores next to a GPU with thousands of small cores.*

GPUs can make training many times faster. But using them well involves more than adding a line that moves the model to the device. In this lesson you learn to train on a GPU, to use mixed precision to save memory and time, to handle out-of-memory errors and to check whether the GPU is actually busy.

*On screen: the device selection code at the top of a script, and the model and each batch moved to it.*

A GPU runs thousands of simple operations in parallel. Matrix multiplication, the heart of neural networks, splits naturally into thousands of independent multiplications, so it runs far faster on a GPU than on a CPU.

To use one, the model and every batch must be on the same device. Choose the device once. Move the model with the to method after creating it. Then, in the training loop, move each batch of inputs and labels to the device as it comes out of the DataLoader. If you forget either, PyTorch raises the device mismatch error you met in lesson 2.

*On screen: a 32-bit number and a 16-bit number drawn as bit patterns, with the 16-bit version half the size.*

Now mixed precision. By default, PyTorch uses 32-bit floating point numbers. Mixed precision runs most operations in 16-bit formats instead, and keeps the operations that are sensitive to precision, such as sums over many values and the loss, in 32-bit.

There are two common 16-bit formats. Float16 has more precision but a small range, which can cause tiny gradients to underflow to zero, so it needs a technique called loss scaling. Bfloat16 has less precision but the same range as 32-bit, so it rarely needs loss scaling and is the common choice on modern GPUs.

The benefits are substantial. Memory for activations roughly halves, so you can use larger batches or larger models. And modern GPUs have special hardware for 16-bit matrix multiplication, which can make training much faster. Usually there is no meaningful loss of accuracy.

*On screen: the training loop with the forward pass and loss wrapped in an autocast block.*

In PyTorch, automatic mixed precision is a few lines. Wrap the forward pass and the loss calculation in torch.autocast, naming the device type and the 16-bit data type. PyTorch chooses the precision for each operation automatically. If you use float16, add a gradient scaler, which handles loss scaling for you.

*On screen: an out-of-memory error message, followed by a list of four remedies.*

Sooner or later, you will see an out-of-memory error. The GPU has run out of memory for the model, the activations, the gradients and the optimiser state. Here are your options, roughly in order.

Reduce the batch size. Activations scale with the batch size, so halving it roughly halves their memory.

Use mixed precision, if you are not already.

Use gradient accumulation to simulate a larger batch. Run several small batches, calling backward on each without stepping the optimiser, so the gradients add up. Then call the optimiser step once and zero the gradients. Four batches of sixteen behave much like one batch of sixty-four, with a quarter of the activation memory. Here, the accumulation of gradients that caused bugs in lesson 2 becomes a useful tool.

Choose a smaller model.

*On screen: a GPU monitoring display showing utilisation at 25 per cent, with the data loading time highlighted as the bottleneck.*

Finally, check that the GPU is actually busy. Tools such as nvidia-smi show GPU utilisation. If it sits at twenty or thirty per cent during training, the GPU is mostly waiting.

The usual culprit is data loading. If each batch takes longer to read from disk, decode and augment than the GPU takes to train on it, the GPU waits. More DataLoader workers, from lesson 5, often help a great deal. So does faster storage, or resizing images in advance rather than on every load. In this situation, a bigger GPU would not help at all.

*On screen: a timing comparison table: CPU, GPU in 32-bit and GPU with mixed precision, with time per epoch and peak memory.*

In the demonstration, we train the same image classifier three ways: on the CPU, on a GPU in 32-bit and on a GPU with bfloat16 mixed precision. We record time per epoch and peak GPU memory for each, and check that validation accuracy is essentially the same. Then we increase the number of DataLoader workers and watch GPU utilisation rise and the epoch time fall further.

If you do not have a local GPU, the lesson notes explain how to use a free or low-cost cloud notebook with a GPU for these exercises.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a training loss curve that stays completely flat, with no error messages anywhere.*

Neural networks fail quietly. The code runs without errors, the loss prints every epoch and the model simply does not learn, or learns far worse than it should. There is no stack trace to read. In this lesson you learn a systematic method for finding the problem, because guessing wastes days.

*On screen: a checklist beginning with "Check the loss at initialisation".*

Start small, and check your assumptions one at a time.

Check the loss at initialisation. Before any training, a randomly initialised classifier should be roughly equally unsure about every class. For ten balanced classes, it assigns each a probability of about a tenth, and the cross-entropy loss is the log of ten, roughly 2.3. If your initial loss is 15, or 0.01, something is wrong before training has even started: perhaps the labels are wrong, the final layer is wrong or the loss is applied to the wrong outputs.

*On screen: a model being trained repeatedly on a single batch of ten examples, with the loss falling towards zero.*

Then try to overfit a single small batch. Take one batch of about ten examples and train on it repeatedly, a few hundred steps, with no regularisation.

A working network can always memorise ten examples. The loss should fall close to zero. If it cannot, there is a bug, not a data problem and not a model capacity problem. This single test eliminates a huge range of possibilities and is the most useful debugging step you will learn in this module.

*On screen: a list of common bugs, each with a small icon.*

When something is wrong, check the common bugs first.

Labels misaligned with inputs. If the Dataset returns the label of the wrong image, the model learns nothing. Display a few images with their labels and look.

Forgetting zero_grad, from lesson 4, or forgetting model.eval and model.train, from lessons 4 and 8.

Applying softmax before CrossEntropyLoss. You met this in lesson 3. CrossEntropyLoss expects raw logits. Softmax applied twice flattens the outputs and training crawls.

Wrong normalisation. Images normalised with the wrong mean and standard deviation, or not normalised at all, or normalised twice.

And learning rates that are far too high or too low. Try values a factor of ten either side.

*On screen: the TensorBoard interface with charts for training loss, validation loss, learning rate and gradient norm, plus a panel of sample predictions.*

Debugging is much easier when you can see what is happening as training runs, instead of guessing afterwards. TensorBoard is a tool for exactly this. In your training loop, you log values with a SummaryWriter, and TensorBoard displays them as live charts in your browser.

Log at least these: training and validation loss, the learning rate, so you can confirm your schedule works, and the gradient norm, which clip_grad_norm_ returns for free. A gradient norm that collapses to zero suggests vanishing gradients or dead units. One that spikes suggests instability.

Also log sample predictions: a few validation images with their true and predicted labels. Looking at what the model gets wrong often tells you more than any number.

*On screen: the demonstration, a buggy training script, the checklist applied step by step and three bugs found.*

In the demonstration, we take a training script that contains three planted bugs. The loss curve is almost flat. We work through the checklist.

The initial loss is not 2.3, it is much lower. That leads us to the first bug: a softmax at the end of the model before CrossEntropyLoss. We remove it, and the initial loss is now 2.3.

We try to overfit a single batch, and it still fails. We display the images with their labels, and the labels are shifted by one: the Dataset used the wrong index. We fix it, and the single batch now overfits.

Training on the full data improves, but the validation loss is noisy and worse than expected. TensorBoard shows the learning rate never changes after the first epoch, because the scheduler was stepped in the wrong place. We fix that, and the model trains properly.

Three bugs, none of which produced an error message. In the exercise, you will debug a different broken script using the same checklist and write down which step revealed each bug.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a trained model in memory, with arrows to two kinds of saved file: a state dictionary and a full checkpoint.*

Training a model can take hours or days. You need to save the result safely, be able to resume interrupted training and deploy the model efficiently, sometimes without PyTorch at all. In this lesson you learn to save and load models correctly and to export them to ONNX for deployment.

*On screen: a state dictionary printed as a mapping of layer names to weight tensors.*

The recommended way to save a PyTorch model is to save its state dictionary, the learned weights, rather than the whole Python object.

A state dictionary is a mapping from each parameter's name to its tensor. You get it with model.state_dict and save it with torch.save. To load it, you first create the model from its class, then call load_state_dict with the saved weights.

Why not save the whole model object? Because saving the whole object ties the file to your exact code structure and file locations. If you rename a file or move a class, the saved model may fail to load. Saving the state dictionary keeps the code and the weights explicit and separate: the code says what the model is, and the file holds the learned numbers. And as you learned in AI 03, only load saved files from sources you trust, because loading some file formats can run code.

*On screen: a checkpoint dictionary containing the model state, optimiser state, epoch number, best validation metric and configuration.*

For long training runs, save checkpoints. A checkpoint contains more than the model weights: the optimiser's state, such as Adam's running averages, the current epoch, the best validation metric so far and the configuration used.

If training is interrupted by a crash, a power cut or a cloud machine being reclaimed, you can load the checkpoint and continue from where you stopped. Without the optimiser state, resuming would effectively restart the optimiser from scratch and disturb training. The early stopping you built in lesson 8 should save its best checkpoint this way.

*On screen: the ONNX logo, with a PyTorch model exported to a single .onnx file and then running in Python, C sharp and JavaScript.*

Now deployment. In production, you often do not want to install the whole of PyTorch, which is large, and you want inference to be as fast as possible on the target hardware.

ONNX, the Open Neural Network Exchange, is an open format for neural networks. You export the trained model to a single ONNX file that contains both its structure and its weights. Then ONNX Runtime, a fast inference engine, can run it in Python, or in other languages such as C sharp, Java or JavaScript, often faster on CPU than PyTorch itself, and without PyTorch installed.

*On screen: the export code with the example input and the dynamic axis for batch size highlighted.*

To export, you call PyTorch's ONNX export function with the model in evaluation mode, an example input with the right shape and the output file name. The exporter runs the example input through the model and records the operations.

One detail matters: dynamic axes. By default, the exported model expects exactly the input shape you gave it. If you exported with a batch of one, it may only accept a batch of one. Mark the batch dimension as dynamic, so the model accepts any batch size.

*On screen: a comparison of PyTorch outputs and ONNX Runtime outputs for ten sample inputs, with the maximum difference printed.*

Here is the rule you must never skip: after any export, verify that the exported model gives the same outputs as the original on sample inputs, within a small tolerance.

Exports can go wrong in subtle ways. A layer can be exported in a slightly different form, a preprocessing step can be left out or the model can be exported in training mode with dropout still active. The exported model runs without errors and gives slightly, or very, different answers.

In the demonstration, we export the product image classifier to ONNX, load it with ONNX Runtime, run the same ten validation images through both and compare the outputs with numpy.testing.assert_allclose, as in AI 02. The maximum difference is tiny. Then we deliberately export without calling model.eval first, and the comparison fails clearly.

Put this comparison in your test suite, so every new export is checked automatically. In the module project, your API will load the ONNX model, and this test is part of the assessment.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: an accurate model with a response time of 900 milliseconds and a monthly server bill, next to the requirement of 150 milliseconds.*

A model that is accurate but too slow or too expensive to serve is not useful. If the marketplace requires a response within a hundred and fifty milliseconds and your model takes nine hundred, it does not matter how accurate it is. Inference efficiency is an engineering requirement, not an afterthought. In this lesson you learn three techniques for making models smaller and faster, and a disciplined way to choose between them.

*On screen: a 32-bit floating point weight being mapped to an 8-bit integer, with the model file shrinking to a quarter of its size.*

The first technique is quantisation. Quantisation stores weights, and sometimes activations, as 8-bit integers instead of 32-bit floating point numbers. Each weight takes a quarter of the space, so the model becomes about four times smaller. And integer arithmetic is often faster on CPUs, so inference can speed up too.

The cost is a small loss of precision, which usually means a small loss of accuracy. For many models, the loss is a fraction of a percentage point.

There are several kinds. Dynamic quantisation converts the weights to integers ahead of time and quantises activations on the fly during inference. It is the simplest to apply, needs no extra data and works well for models dominated by linear layers, such as transformers and simple networks. Static quantisation also quantises activations ahead of time, using a small calibration dataset, and often gives more speed for convolutional networks. ONNX Runtime and PyTorch both provide tools for these.

*On screen: a large teacher model and a small student model, with the student learning from the teacher's probability outputs.*

The second technique is knowledge distillation. You train a small student model to imitate a large teacher model.

The clever part is what the student learns from. Instead of learning only from the hard labels, "this is a shoe", it learns from the teacher's full probability distribution: "eighty per cent shoe, fifteen per cent sandal, five per cent boot". Those soft probabilities carry extra information about which classes are similar, which helps the small model learn more from the same data.

The student often keeps much of the teacher's accuracy at a fraction of the size and cost. Many of the small, fast language models you will meet in AI 05 were trained partly through distillation.

*On screen: a network with many weights faded out, labelled pruning.*

The third technique is pruning: removing weights that contribute little, for example those closest to zero. Unstructured pruning removes individual weights. It makes the model sparse, but standard hardware does not always run sparse models faster. Structured pruning removes whole units, filters or layers, which more reliably reduces the computation. Pruned models usually need some fine-tuning afterwards to recover accuracy.

*On screen: a results table with columns for accuracy, latency at the 50th and 95th percentile, memory and cost per thousand predictions, for the original, quantised and distilled models.*

Now the discipline. Do not assume a technique will help. Always measure on your own data and your own target hardware. Measure four things.

Accuracy, on your held-out test set, including per-class results, because quantisation sometimes hurts one class much more than others.

Latency at the fiftieth and ninety-fifth percentiles. Recall from AI 02 why percentiles matter: users notice the slow responses.

Memory, which determines what size of server you need.

And cost per thousand predictions, which combines everything into the number the business cares about.

Then choose the cheapest option that meets the requirements. Not the most accurate, and not the fastest: the cheapest one that is accurate enough and fast enough.

*On screen: the demonstration benchmark script running each model variant 1,000 times and printing the results table.*

In the demonstration, we start with the fine-tuned product classifier exported to ONNX. We apply dynamic quantisation with ONNX Runtime's tools, verify its outputs as in the last lesson, but now with a looser tolerance, and then run a benchmark: a thousand single-image predictions on the CPU, recording the time of each.

We print the table. The quantised model is about four times smaller, noticeably faster at the ninety-fifth percentile, and its accuracy has dropped by a fraction of a percentage point. For the marketplace, that trade is clearly worth it.

We also compare a smaller pretrained architecture fine-tuned on the same data. It is faster still, and slightly less accurate. Which one to choose depends on the exact requirements, and the table makes the decision clear and defensible.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the module project title, Product Image Classifier, over a grid of marketplace product photos.*

This is the workshop for your module project. You will build an image classifier that sorts product photos uploaded by sellers on an online marketplace into six categories, and serve it efficiently on CPU. In this session I explain the brief, the requirements and how you will be assessed, and walk you through the starter repository.

*On screen: a seller uploading a photo, the classifier suggesting a category and the seller confirming it.*

Here is the scenario. Sellers on the marketplace upload photos of the products they want to sell. At the moment, they choose a category by hand, and many choose the wrong one, which makes products hard to find. The marketplace wants a model that suggests the right category as soon as the photo is uploaded. The seller can still change it.

You will train the model, evaluate it honestly and deploy it as a fast inference service.

*On screen: the requirement in large type: 150 milliseconds at the 95th percentile, on CPU.*

There is a hard requirement. The marketplace runs on modest CPU servers, with no GPU. Your model must respond within a hundred and fifty milliseconds at the ninety-fifth percentile on the reference machine described in the brief.

That requirement shapes your choices. A huge model may be accurate but too slow. You will need the techniques from lessons 18 and 19: export to ONNX, verify the export, consider quantisation or a smaller architecture and benchmark properly.

*On screen: the rubric headings: data pipeline, evaluation, experiments, inference service and documentation.*

The project rewards engineering discipline. Read the rubric in full, but here is what matters most.

Clean data pipelines: a Dataset and DataLoaders, separate training and validation transformations, augmentation only on training data and augmentations that make sense for product photos.

Honest evaluation with a held-out test set: used once, at the end, with per-class metrics and a confusion matrix. If two categories are often confused, say so and suggest why.

Documented experiments: every training run recorded, with its settings and results, so you can show how you reached your final model. You may use MLflow, as in AI 03, or TensorBoard.

A fast, verified inference service: a FastAPI application that loads the ONNX model once at startup, validates uploads, returns the top categories with probabilities and the model version, and passes a test comparing its outputs with the PyTorch model.

*On screen: the starter repository folder tree.*

Let me show you the starter repository. Clone it now and follow along.

The scripts folder has a dataset download script. It fetches the product images, which are licensed for teaching use, and arranges them into train, validation and test folders. Run it first.

The configs folder has a training configuration file. It holds the settings for a run: the architecture, the image size, the batch size, the learning rate and the number of epochs. Keeping settings in a configuration file, rather than scattered through code, makes experiments easy to repeat and compare.

The evaluation script loads a trained model, runs it on a chosen split and produces per-class metrics and a confusion matrix image.

And the service folder has a FastAPI inference stub that loads an ONNX model. It works with a placeholder model, so you can see the structure. Your job is to connect your own exported model, add input validation and write the tests.

*On screen: the model card and evaluation report templates.*

You will also submit an evaluation report and a model card, using the templates in the docs folder. The model card should state the intended use, the data, the results by category, the latency benchmark and the limitations, such as product types the model has never seen, or photos taken in poor light.

*On screen: a suggested plan: baseline, transfer learning, export and benchmark, then documentation.*

A sensible plan is to start with a pretrained model and a trained head, get it working end to end through to the API early, and only then improve accuracy and speed. Teams that spend all their time tuning accuracy and leave deployment to the last day usually discover the latency problem too late.

Your AI tutor can help you understand concepts, read error messages and work through the debugging checklist, but the code and the decisions must be your own. Good luck.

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
