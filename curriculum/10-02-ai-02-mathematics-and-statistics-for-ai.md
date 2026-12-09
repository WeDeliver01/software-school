# AI 02: Mathematics and Statistics for AI

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Intermediate · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Intermediate |
| Estimated duration | 5-6 weeks, 6-8 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, NumPy, Pandas, Matplotlib, SciPy, scikit-learn (for checking results) |
| Prerequisites | AI 01 |
| Module project | A mathematics toolkit: regression models built from scratch and an A/B test analysis |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 02 teaches the mathematics an AI engineer actually uses: vectors and matrices for data and embeddings, derivatives and gradients for training, probability for uncertainty and statistics for honest evaluation. Every idea is taught visually first, then in code. Students implement each method in NumPy and check it against a library, so the mathematics stays connected to working software. Formal proofs are out of scope.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Represent data, embeddings and model parameters as vectors and matrices, and reason about their shapes.
2. Compute dot products, norms, cosine similarity and distances, and explain their use in search and recommendation.
3. Explain derivatives and gradients, and implement gradient descent.
4. Explain backpropagation as repeated use of the chain rule.
5. Apply probability rules, conditional probability and Bayes' theorem to practical problems.
6. Summarise data with descriptive statistics and quantify uncertainty with confidence intervals.
7. Design and analyse an A/B test, and distinguish correlation from causation.
8. Implement linear and logistic regression from first principles and explain their loss functions.
9. Reduce dimensionality with PCA and interpret the result.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | Why Mathematics Matters for AI Engineers | Foundation · 30-40 minutes | `AI_MATHS_LINALG_01` |
| 02 | Vectors and Vector Operations | Linear algebra · 45-55 minutes | `AI_MATHS_LINALG_01` |
| 03 | Dot Product, Similarity and Distance | Linear algebra · 50-60 minutes | `AI_MATHS_LINALG_01` |
| 04 | Matrices and Matrix Multiplication | Linear algebra · 50-60 minutes | `AI_MATHS_LINALG_01` |
| 05 | Linear Transformations and Shapes in Practice | Linear algebra · 45-55 minutes | `AI_MATHS_LINALG_01` |
| 06 | Functions, Rates of Change and Derivatives | Calculus · 45-55 minutes | `AI_MATHS_CALCULUS_01` |
| 07 | Gradients and Gradient Descent | Calculus · 55-65 minutes | `AI_MATHS_CALCULUS_01` |
| 08 | The Chain Rule and Backpropagation | Calculus · 50-60 minutes | `AI_MATHS_CALCULUS_01` |
| 09 | Probability Fundamentals | Probability · 45-55 minutes | `AI_MATHS_PROB_01` |
| 10 | Conditional Probability and Bayes' Theorem | Probability · 55-65 minutes | `AI_MATHS_PROB_01` |
| 11 | Probability Distributions | Probability · 50-60 minutes | `AI_MATHS_PROB_01` |
| 12 | Descriptive Statistics | Statistics · 45-55 minutes | `AI_MATHS_STATS_01` |
| 13 | Sampling, Estimation and Confidence Intervals | Statistics · 55-65 minutes | `AI_MATHS_STATS_01` |
| 14 | Hypothesis Testing and A/B Tests | Statistics · 55-65 minutes | `AI_MATHS_STATS_01` |
| 15 | Correlation and Causation | Statistics · 40-50 minutes | `AI_MATHS_STATS_01` |
| 16 | Linear Regression from First Principles | Models · 60-75 minutes | `AI_MATHS_MODELS_01` |
| 17 | Logistic Regression and the Sigmoid | Models · 60-75 minutes | `AI_MATHS_MODELS_01` |
| 18 | Loss Functions and Maximum Likelihood | Models · 45-55 minutes | `AI_MATHS_MODELS_01` |
| 19 | Dimensionality Reduction with PCA | Linear algebra in practice · 50-60 minutes | `AI_MATHS_LINALG_01` |
| 20 | Module Project Workshop: Mathematics Toolkit | Project · 90 minutes plus independent work | `AI_MATHS_MODELS_01` |

## 4. Detailed instructional design

### Lesson 01: Why Mathematics Matters for AI Engineers

*Foundation · 30-40 minutes*

#### Learning objectives

Students should be able to:

- Explain where linear algebra, calculus, probability and statistics appear in AI systems.
- Set realistic expectations for the level of mathematics required.
- Connect each branch of mathematics to a later module.

#### Narration script

You do not need to be a mathematician to be an AI engineer. You do need enough mathematics to understand what your tools are doing, to debug them and to evaluate them honestly.

Linear algebra is the language of data. A customer is a vector of features, a dataset is a matrix and a text embedding is a vector with hundreds of numbers.

Calculus is how models learn. Training adjusts parameters in the direction that reduces error, and that direction comes from derivatives.

Probability describes uncertainty. A classifier outputs probabilities, and a language model chooses tokens from a probability distribution.

Statistics keeps you honest. It tells you whether an improvement is real or just noise in a small sample.

In this module, every concept is shown visually, then in code. If you can write it in NumPy and explain it in plain words, you understand it well enough.

#### Visual direction

- Four quadrants labelled linear algebra, calculus, probability and statistics, each with an AI example animating inside it.
- A customer record turning into a vector of numbers, then many records stacking into a matrix.
- Programme map linking each branch to AI 03 to AI 09.

#### Demonstration

Show three short code snippets from later modules, cosine similarity search, a gradient descent step and a confidence interval for an evaluation score, and point out the mathematics in each.

#### Practical exercise

Write a short reflection identifying which of the four areas you feel least confident in and one question you want this module to answer.

#### Knowledge check

1. Which branch of mathematics describes how a model's parameters are adjusted during training?

2. Why does statistics matter when comparing two prompts or models?

3. How is a text embedding represented?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Calculus, through derivatives and gradients.
2. It shows whether a difference in results is likely to be real or could be explained by chance in a small sample.
3. As a vector of numbers.

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student connects each branch of mathematics to a concrete AI use.

### Lesson 02: Vectors and Vector Operations

*Linear algebra · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Represent data points as vectors.
- Add, subtract and scale vectors.
- Compute vector length (norm) and normalise a vector.

#### Narration script

A vector is an ordered list of numbers. Geometrically, it is an arrow from the origin to a point.

A customer described by age, annual spend and visits per month is a vector with three components. A word embedding might have 1,024 components. We cannot picture 1,024 dimensions, but the same rules apply as in two.

Adding vectors combines them component by component. Multiplying by a number, a scalar, stretches or shrinks the arrow.

The length of a vector, called its norm, is the square root of the sum of its squared components. Dividing a vector by its norm gives a unit vector, which points the same way with length one. Normalising is common before comparing embeddings.

#### Visual direction

- 2D grid with arrows for two vectors, their sum drawn head to tail.
- A vector being scaled by 2 and by negative 1.
- Norm shown as the hypotenuse of a right-angled triangle, then the vector shrinking to unit length.

#### Demonstration

```python
import numpy as np

a = np.array([3.0, 4.0])
b = np.array([1.0, 2.0])
print(a + b, a - b, 2 * a)
norm = np.linalg.norm(a)          # 5.0
unit = a / norm                   # [0.6, 0.8]
print(norm, unit, np.linalg.norm(unit))
```

#### Practical exercise

Write a function normalise(v) that returns the unit vector and raises a ValueError for the zero vector. Test it on five vectors, including one with 300 dimensions.

#### Knowledge check

1. What is the norm of the vector [3, 4]?

2. What does normalising a vector do?

3. Why can the zero vector not be normalised?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 5, because the square root of 9 plus 16 is 5.
2. Divides it by its norm so it has length one while keeping its direction.
3. Its norm is zero, and division by zero is undefined.

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student implements and tests vector normalisation correctly.

### Lesson 03: Dot Product, Similarity and Distance

*Linear algebra · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Compute the dot product and explain its geometric meaning.
- Compute cosine similarity and Euclidean distance.
- Explain why cosine similarity is used for embeddings.

#### Narration script

The dot product multiplies matching components and adds the results. Geometrically, it measures how much two vectors point in the same direction, scaled by their lengths.

Cosine similarity divides the dot product by both lengths. The result ranges from minus one, pointing in opposite directions, through zero, unrelated, to one, pointing the same way.

Embedding models place texts with similar meanings in similar directions. To find documents related to a question, we embed the question and rank documents by cosine similarity. This is the basis of semantic search and of retrieval in AI 07.

Euclidean distance measures the straight-line distance between two points. For normalised vectors, ranking by Euclidean distance and ranking by cosine similarity give the same order.

#### Visual direction

- Two arrows with the angle between them; as the angle narrows, a cosine similarity meter rises toward 1.
- Three sentences plotted as arrows, two about refunds close together and one about weather far away.
- Distance drawn as a straight line between two points, beside the angle view.

#### Demonstration

```python
import numpy as np

def cosine_similarity(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

refund_1 = np.array([0.9, 0.1, 0.3])
refund_2 = np.array([0.8, 0.2, 0.35])
weather = np.array([0.05, 0.95, 0.1])
print(cosine_similarity(refund_1, refund_2))  # high
print(cosine_similarity(refund_1, weather))   # low
print(np.linalg.norm(refund_1 - refund_2))    # Euclidean distance
```

#### Practical exercise

Given a matrix of ten product vectors and a query vector, return the three most similar products using a single vectorised calculation, without a Python loop.

#### Knowledge check

1. What is the range of cosine similarity?

2. Why is cosine similarity useful for comparing text embeddings?

3. What is the dot product of [1, 2, 3] and [4, 5, 6]?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. From -1 (opposite directions) to 1 (the same direction), with 0 meaning orthogonal or unrelated.
2. It compares direction, which captures meaning, and is not affected by differences in vector length.
3. 32 (4 + 10 + 18).

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student implements vectorised similarity search and returns the correct nearest items.

### Lesson 04: Matrices and Matrix Multiplication

*Linear algebra · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Represent datasets and model weights as matrices.
- Multiply matrices and predict the result's shape.
- Use the transpose and the identity matrix.

#### Narration script

A matrix is a rectangular grid of numbers. A dataset with 500 rows and 8 features is a 500 by 8 matrix.

Matrix multiplication combines rows of the first matrix with columns of the second using dot products. The inner dimensions must match: a 500 by 8 matrix can be multiplied by an 8 by 3 matrix, giving 500 by 3.

This single operation is what a neural network layer does: it multiplies the input matrix by a weight matrix. Most of the compute in modern AI is matrix multiplication, which is why GPUs, built for this operation, matter so much.

The transpose flips a matrix over its diagonal, turning rows into columns. The identity matrix leaves any matrix unchanged when multiplied, like multiplying a number by one.

#### Visual direction

- Row of the first matrix sliding across a column of the second, producing one cell of the result.
- Shape rule animation: (500, 8) times (8, 3) with the inner 8s cancelling to give (500, 3).
- A neural network layer redrawn as one matrix multiplication.

#### Demonstration

```python
import numpy as np

X = np.random.default_rng(0).normal(size=(500, 8))   # 500 samples, 8 features
W = np.random.default_rng(1).normal(size=(8, 3))     # weights for 3 outputs
out = X @ W
print(out.shape)          # (500, 3)
print(X.T.shape)          # (8, 500)
print(np.allclose(np.eye(8) @ W, W))
```

#### Practical exercise

Predict the result shape of eight matrix products before running them, then verify. Explain each error raised by the invalid ones.

#### Knowledge check

1. Can a (4, 3) matrix be multiplied by a (4, 2) matrix?

2. What shape results from multiplying (32, 10) by (10, 64)?

3. Why are GPUs important for AI?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. No. The inner dimensions, 3 and 4, do not match.
2. (32, 64).
3. They perform the large numbers of parallel multiplications in matrix operations very quickly.

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student predicts matrix product shapes correctly and explains invalid cases.

### Lesson 05: Linear Transformations and Shapes in Practice

*Linear algebra · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Interpret matrix multiplication as transforming space.
- Use reshape, stacking and broadcasting correctly.
- Debug shape errors in real code.

#### Narration script

Multiplying a vector by a matrix transforms it: rotating, stretching or projecting it. Neural networks chain many such transformations, with activation functions between them, to turn raw input into useful representations.

In practice, most mathematics bugs in AI code are shape bugs. An image batch might be shaped batch by height by width by channels, while a library expects batch by channels by height by width.

Build habits: print shapes at each step, name dimensions in comments and add assertions. An assert that checks a shape costs nothing and catches errors at the line where they occur, not ten steps later.

#### Visual direction

- A grid of points being rotated and stretched by a 2 by 2 matrix.
- An image tensor drawn as a stack of colour channels, then reordered from height, width, channels to channels, height, width.
- A failing line of code with the shape mismatch traced back to the reshape that caused it.

#### Demonstration

```python
import numpy as np

images = np.zeros((16, 64, 64, 3))           # batch, height, width, channels
chw = images.transpose(0, 3, 1, 2)           # batch, channels, height, width
assert chw.shape == (16, 3, 64, 64)

flat = images.reshape(16, -1)                # one row per image
assert flat.shape == (16, 64 * 64 * 3)

theta = np.pi / 4
R = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
print(R @ np.array([1.0, 0.0]))              # rotated 45 degrees
```

#### Practical exercise

Fix five provided functions that fail with shape errors. For each, write the cause in one sentence and add an assertion that would have caught it.

#### Knowledge check

1. What does reshape(16, -1) do?

2. Why add shape assertions to AI code?

3. What does a 2 by 2 rotation matrix do to a vector?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Reshapes the array to 16 rows and lets NumPy calculate the number of columns from the total size.
2. They catch shape mismatches at the point where they occur, which makes bugs much easier to find.
3. Rotates it about the origin by the given angle without changing its length.

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student fixes shape bugs and adds assertions that would detect them.

### Lesson 06: Functions, Rates of Change and Derivatives

*Calculus · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain a derivative as an instantaneous rate of change.
- Compute simple derivatives with basic rules.
- Approximate derivatives numerically.

#### Narration script

A derivative tells you how fast a function's output changes as its input changes. On a graph, it is the slope of the curve at a point.

If the derivative is positive, increasing the input increases the output. If it is negative, increasing the input decreases the output. At a minimum or maximum, the slope is zero.

A few rules cover most cases. The derivative of x squared is 2x. The derivative of a constant is zero. The derivative of a sum is the sum of the derivatives.

You can also estimate a derivative numerically: nudge the input by a tiny amount and measure how much the output changes. This finite difference is how we check that analytic gradients in code are correct.

#### Visual direction

- A curve with a tangent line sliding along it while the slope value updates.
- Slope signs coloured: positive uphill, negative downhill, zero at the bottom of a bowl.
- Secant line shrinking into the tangent as the step size decreases.

#### Demonstration

```python
def f(x):
    return x**2 - 4*x + 5

def df(x):                       # analytic derivative
    return 2*x - 4

def numeric_derivative(func, x, h=1e-5):
    return (func(x + h) - func(x - h)) / (2 * h)

for x in [0, 2, 5]:
    print(x, df(x), round(numeric_derivative(f, x), 6))
```

#### Practical exercise

For four given functions, derive the derivative by hand, implement it and check it against the numeric derivative at five points.

#### Knowledge check

1. What does a derivative of zero indicate on a smooth curve?

2. What is the derivative of 3x squared plus 2x?

3. Why compute numeric derivatives if analytic ones exist?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A flat point, such as a minimum or maximum, where the function is momentarily not changing.
2. 6x + 2.
3. To verify that an analytic gradient in code is correct, a technique called gradient checking.

**Competency:** `AI_MATHS_CALCULUS_01`

**Evidence:** Student derives, implements and numerically verifies derivatives.

### Lesson 07: Gradients and Gradient Descent

*Calculus · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Explain partial derivatives and the gradient vector.
- Implement gradient descent.
- Explain the effect of the learning rate.

#### Narration script

Most models have many parameters, so the loss depends on many variables. A partial derivative measures how the loss changes when one parameter changes and the others stay fixed. The gradient is the vector of all partial derivatives.

The gradient points uphill, in the direction of steepest increase. To reduce the loss, we step in the opposite direction. Repeating this is gradient descent.

The learning rate sets the step size. Too small, and training is very slow. Too large, and the steps overshoot the minimum and the loss can explode.

In practice, we compute the gradient on small random batches of data rather than the whole dataset. This is stochastic gradient descent, and variants of it train almost every neural network.

#### Visual direction

- A loss surface shaped like a bowl, with a ball rolling down in steps following the negative gradient.
- Three runs side by side with small, good and too-large learning rates.
- Contour plot with gradient arrows perpendicular to the contour lines.

#### Demonstration

```python
import numpy as np

def loss(w):
    return (w[0] - 3)**2 + 2 * (w[1] + 1)**2

def grad(w):
    return np.array([2 * (w[0] - 3), 4 * (w[1] + 1)])

w = np.array([0.0, 0.0])
lr = 0.1
for step in range(50):
    w = w - lr * grad(w)
print(w.round(4), round(loss(w), 6))   # approaches [3, -1]
```

#### Practical exercise

Run the demonstration with learning rates 0.01, 0.1, 0.4 and 0.6. Plot the loss per step for each and explain the behaviour you see.

#### Knowledge check

1. In which direction does gradient descent move the parameters?

2. What happens if the learning rate is too large?

3. What is stochastic gradient descent?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. In the direction opposite to the gradient, which decreases the loss most quickly.
2. The steps overshoot the minimum, so the loss oscillates or diverges.
3. Gradient descent that estimates the gradient from small random batches of data at each step.

**Competency:** `AI_MATHS_CALCULUS_01`

**Evidence:** Student implements gradient descent and explains learning rate effects with plotted evidence.

### Lesson 08: The Chain Rule and Backpropagation

*Calculus · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Apply the chain rule to composed functions.
- Explain backpropagation as the chain rule applied through a network.
- Read a simple computational graph.

#### Narration script

Neural networks are functions inside functions. The input passes through a layer, then an activation, then another layer, and so on, until the loss is computed.

The chain rule says that the derivative of a composed function is the product of the derivatives of each step. If y depends on u, and u depends on x, then dy by dx equals dy by du times du by dx.

Backpropagation applies the chain rule from the loss backwards through every operation, reusing intermediate results so that the gradient for millions of parameters is computed efficiently.

Frameworks such as PyTorch build a computational graph as your code runs and compute these gradients automatically. Understanding the chain rule lets you reason about problems such as vanishing gradients, which you will meet in AI 04.

#### Visual direction

- Computational graph of x passing through multiply, add and square nodes to the loss.
- Forward pass values flowing left to right, then gradients flowing right to left, multiplying at each node.
- Gradient magnitude shrinking through many layers as a preview of vanishing gradients.

#### Demonstration

Compute the gradient of loss = (w * x + b - y) squared by hand with the chain rule, then confirm it with PyTorch autograd.

```python
import torch

x, y = torch.tensor(2.0), torch.tensor(7.0)
w = torch.tensor(1.5, requires_grad=True)
b = torch.tensor(0.5, requires_grad=True)

loss = (w * x + b - y) ** 2
loss.backward()
print(w.grad, b.grad)   # by hand: wx+b-y = -3.5, so dL/dw = 2(-3.5)(2) = -14 and dL/db = -7
```

#### Practical exercise

For a two-step network y = relu(w2 * relu(w1 * x)), compute the gradients by hand for given values and verify them with autograd.

#### Knowledge check

1. State the chain rule in words.

2. What does backpropagation compute?

3. Why might gradients become very small in deep networks?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The derivative of a composed function is the product of the derivatives of each function in the chain, each evaluated at the right point.
2. The gradient of the loss with respect to every parameter, by applying the chain rule backwards through the network.
3. Multiplying many derivatives smaller than one through many layers shrinks the product toward zero.

**Competency:** `AI_MATHS_CALCULUS_01`

**Evidence:** Student computes gradients by hand and confirms them with autograd.

### Lesson 09: Probability Fundamentals

*Probability · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Define probability, events and sample spaces.
- Apply the addition and multiplication rules.
- Estimate probabilities by simulation.

#### Narration script

Probability measures how likely an event is, on a scale from zero, impossible, to one, certain.

For events that cannot happen together, the probability that one or the other happens is the sum of their probabilities. For independent events, the probability that both happen is the product.

Many AI outputs are probabilities. A fraud model might say a transaction has a 0.92 probability of being fraudulent. That does not mean it is fraudulent. It means that among many similar transactions, about 92% would be.

When the mathematics gets hard, simulate. Running an experiment thousands of times in code gives a reliable estimate and is an excellent way to check your reasoning.

#### Visual direction

- Dice and card examples with the sample space drawn as a grid.
- Two overlapping circles illustrating "or" and "and" for events.
- Simulation counter converging toward the true probability as trials increase.

#### Demonstration

```python
import numpy as np

rng = np.random.default_rng(7)
rolls = rng.integers(1, 7, size=(100_000, 2))
p_sum_seven = np.mean(rolls.sum(axis=1) == 7)
p_double_six = np.mean((rolls[:, 0] == 6) & (rolls[:, 1] == 6))
print(round(p_sum_seven, 4), 1/6)
print(round(p_double_six, 4), 1/36)
```

#### Practical exercise

Estimate by simulation the probability that, in a group of 30 people, at least two share a birthday. Compare it with the exact value.

#### Knowledge check

1. What is the probability of rolling two sixes with two fair dice?

2. What does a model output of 0.92 for fraud mean?

3. Why is simulation useful in probability?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 1/36, because the rolls are independent: 1/6 times 1/6.
2. Among many similar cases, about 92% would be fraudulent if the model is well calibrated. It is not a certainty for this case.
3. It estimates probabilities that are hard to calculate and checks whether calculations are correct.

**Competency:** `AI_MATHS_PROB_01`

**Evidence:** Student estimates probabilities by simulation and compares them with exact values.

### Lesson 10: Conditional Probability and Bayes' Theorem

*Probability · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Compute conditional probabilities.
- Apply Bayes' theorem.
- Explain the base rate fallacy.

#### Narration script

Conditional probability is the probability of an event given that another has occurred, written P of A given B.

Bayes' theorem lets us reverse a conditional: from the probability of a positive test given fraud, to the probability of fraud given a positive test.

Here is why it matters. Suppose fraud occurs in 1 in 1,000 transactions, and a detector catches 99% of fraud but also flags 2% of legitimate transactions. Of all flagged transactions, only about 5% are actually fraud. Most alarms are false, because legitimate transactions vastly outnumber fraudulent ones.

Ignoring the base rate is a common and costly mistake. It affects how you set thresholds, staff review teams and explain alerts to users.

#### Visual direction

- Natural frequency tree: 100,000 transactions splitting into fraud and legitimate, then into flagged and not flagged.
- Bayes' theorem written with each term colour-matched to the tree.
- Bar showing flagged transactions, with the small fraud portion highlighted.

#### Demonstration

```python
p_fraud = 0.001
p_flag_given_fraud = 0.99
p_flag_given_legit = 0.02

p_flag = p_flag_given_fraud * p_fraud + p_flag_given_legit * (1 - p_fraud)
p_fraud_given_flag = p_flag_given_fraud * p_fraud / p_flag
print(round(p_fraud_given_flag, 4))   # about 0.047
```

#### Practical exercise

A support classifier flags urgent tickets. Urgent tickets are 5% of volume, the classifier catches 90% of them and wrongly flags 8% of others. Compute the share of flagged tickets that are truly urgent and recommend whether to auto-escalate.

#### Knowledge check

1. What does P(A | B) mean?

2. Why can a detector with 99% sensitivity produce mostly false alarms?

3. What is the base rate fallacy?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The probability that A occurs given that B has occurred.
2. When the event is rare, even a small false-positive rate on the large number of negative cases outnumbers the true positives.
3. Ignoring how common an event is overall when interpreting a test or prediction.

**Competency:** `AI_MATHS_PROB_01`

**Evidence:** Student applies Bayes' theorem to a business case and draws a correct operational conclusion.

### Lesson 11: Probability Distributions

*Probability · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Describe the Bernoulli, binomial, normal and uniform distributions.
- Explain expected value and variance.
- Explain softmax as turning scores into a probability distribution.

#### Narration script

A probability distribution describes how likely each possible outcome is.

A Bernoulli distribution has two outcomes, such as click or no click. A binomial distribution counts successes in a fixed number of trials, such as clicks out of 1,000 impressions. The normal distribution is the bell curve, which describes many measurements and averages. The uniform distribution gives every outcome in a range equal probability.

The expected value is the long-run average outcome. Variance, and its square root, the standard deviation, measure spread.

Classifiers and language models produce raw scores called logits. The softmax function converts them into probabilities that are positive and sum to one. A language model samples its next token from this distribution.

#### Visual direction

- Four distribution shapes drawn side by side with a real example under each.
- Bell curve with one, two and three standard deviations shaded.
- Bar chart of logits transforming into a softmax probability bar chart.

#### Demonstration

```python
import numpy as np

def softmax(logits):
    z = logits - logits.max()        # for numerical stability
    e = np.exp(z)
    return e / e.sum()

logits = np.array([2.0, 1.0, 0.1])
p = softmax(logits)
print(p.round(3), p.sum())

clicks = np.random.default_rng(1).binomial(n=1000, p=0.03, size=10_000)
print(clicks.mean(), clicks.std())   # about 30 and 5.4
```

#### Practical exercise

Explain why the softmax implementation subtracts the maximum logit. Demonstrate the problem with logits of 1000, 999 and 998 with and without the subtraction.

#### Knowledge check

1. Which distribution counts successes in a fixed number of independent yes or no trials?

2. What does softmax produce?

3. What does the standard deviation measure?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The binomial distribution.
2. A probability distribution: positive values that sum to one, derived from raw scores.
3. The typical spread of values around the mean.

**Competency:** `AI_MATHS_PROB_01`

**Evidence:** Student implements a numerically stable softmax and explains the stability issue.

### Lesson 12: Descriptive Statistics

*Statistics · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compute and interpret mean, median, mode, variance and percentiles.
- Choose robust statistics for skewed data.
- Detect outliers using the interquartile range.

#### Narration script

Descriptive statistics summarise data. The mean is the average. The median is the middle value. The mode is the most common value.

For skewed data, such as customer spend or response times, the mean is pulled by extreme values. The median, or a percentile such as the 95th, often describes the typical case better. This is why latency targets are usually stated as percentiles.

The interquartile range is the spread of the middle half of the data. Values more than 1.5 interquartile ranges beyond the quartiles are commonly flagged as possible outliers.

Always look at the distribution, not only the summary. Very different datasets can share the same mean and standard deviation.

#### Visual direction

- Skewed histogram of spend with mean and median marked, the mean pulled to the right.
- Box plot anatomy: median, quartiles, whiskers and outlier points.
- Four very different scatter plots revealed to share the same summary statistics.

#### Demonstration

```python
import numpy as np

latency_ms = np.random.default_rng(3).lognormal(mean=5, sigma=0.6, size=5000)
print("mean", latency_ms.mean().round(1), "median", np.median(latency_ms).round(1))
print("p95", np.percentile(latency_ms, 95).round(1))
q1, q3 = np.percentile(latency_ms, [25, 75])
iqr = q3 - q1
outliers = latency_ms[(latency_ms < q1 - 1.5 * iqr) | (latency_ms > q3 + 1.5 * iqr)]
print("outliers", len(outliers))
```

#### Practical exercise

Summarise the response-time log for an AI endpoint: report mean, median, p95 and p99, plot the distribution and recommend which statistic to use in a service level objective.

#### Knowledge check

1. Why is the median often better than the mean for response times?

2. What does p95 latency mean?

3. How is the interquartile range calculated?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Response times are skewed by a few slow requests, which pull the mean up. The median reflects the typical request.
2. 95% of requests completed within that time.
3. The third quartile minus the first quartile.

**Competency:** `AI_MATHS_STATS_01`

**Evidence:** Student produces a correct statistical summary and justifies the choice of statistic.

### Lesson 13: Sampling, Estimation and Confidence Intervals

*Statistics · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Explain samples, populations and sampling error.
- Compute a confidence interval with the bootstrap.
- Report evaluation results with uncertainty.

#### Narration script

We rarely measure everything. We measure a sample and estimate what is true for the population.

Different samples give different results. This sampling error means that an accuracy of 85% on 40 test examples could easily be 75% or 95% on a fresh set.

A confidence interval expresses this uncertainty. A 95% interval is produced by a method that captures the true value in about 95% of repeated samples.

The bootstrap is a practical way to compute intervals for almost any metric. Resample your evaluation results with replacement thousands of times, compute the metric each time and take the 2.5th and 97.5th percentiles.

Report evaluation scores with intervals. "85% accuracy, 95% interval 73% to 94%, on 40 examples" is honest. "85% accuracy" alone is not.

#### Visual direction

- Population drawn as a large crowd with several small samples taken, each giving a slightly different average.
- Bootstrap animation: results resampled, metric recomputed, a histogram of metrics building up.
- Two models' scores with overlapping intervals, labelled "not clearly different".

#### Demonstration

```python
import numpy as np

correct = np.array([1] * 34 + [0] * 6)        # 34 of 40 correct
rng = np.random.default_rng(0)
boot = [rng.choice(correct, size=len(correct), replace=True).mean() for _ in range(10_000)]
low, high = np.percentile(boot, [2.5, 97.5])
print(f"accuracy {correct.mean():.2f}, 95% CI {low:.2f} to {high:.2f}")
```

#### Practical exercise

Compute bootstrap confidence intervals for accuracy with 20, 100 and 1,000 evaluation examples at the same underlying accuracy. Plot the interval widths and state how many examples you would recommend for a release decision.

#### Knowledge check

1. What is sampling error?

2. How does the bootstrap estimate a confidence interval?

3. What happens to the confidence interval as the evaluation set grows?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The difference between a sample's statistic and the true population value, caused by which items happen to be in the sample.
2. By repeatedly resampling the data with replacement, recomputing the metric each time and taking percentiles of the resulting distribution.
3. It becomes narrower, roughly in proportion to one over the square root of the sample size.

**Competency:** `AI_MATHS_STATS_01`

**Evidence:** Student reports metrics with bootstrap intervals and relates interval width to sample size.

### Lesson 14: Hypothesis Testing and A/B Tests

*Statistics · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Explain null hypotheses, p-values and significance.
- Design an A/B test with a sample size estimate.
- Avoid common testing mistakes.

#### Narration script

An A/B test compares two versions, for example the current product recommendation model and a new one, by randomly assigning users to each.

The null hypothesis says there is no real difference. The p-value is the probability of seeing a difference at least as large as the one observed if the null hypothesis were true. A small p-value, commonly below 0.05, suggests the difference is unlikely to be chance alone.

A p-value is not the probability that the new version is better, and statistical significance is not the same as business importance. A tiny improvement can be significant with enough users and still not be worth the cost.

Decide the metric, the minimum effect worth detecting and the sample size before the test starts. Checking results every day and stopping when the p-value dips below 0.05 inflates false positives.

#### Visual direction

- Users randomly split into two groups, each shown a different version.
- Null distribution of differences with the observed difference marked and the tail area shaded as the p-value.
- A daily-peeking chart where the p-value crosses 0.05 by chance and then rises again.

#### Demonstration

```python
import numpy as np
from scipy import stats

control = np.array([1] * 480 + [0] * 9520)      # 4.8% conversion
variant = np.array([1] * 560 + [0] * 9440)      # 5.6% conversion
table = [[control.sum(), len(control) - control.sum()],
         [variant.sum(), len(variant) - variant.sum()]]
chi2, p, _, _ = stats.chi2_contingency(table)
print(f"lift {variant.mean() - control.mean():.4f}, p-value {p:.4f}")
```

#### Practical exercise

Analyse the supplied A/B test of two support chatbot prompts (resolution rate per conversation). Report the difference, a confidence interval and a p-value, and write a recommendation that considers cost per conversation.

#### Knowledge check

1. What does a p-value of 0.03 mean?

2. Why should the sample size be fixed before an A/B test starts?

3. Is a statistically significant result always worth acting on?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. If there were truly no difference, a result at least this extreme would occur about 3% of the time.
2. Repeatedly checking and stopping early when results look significant greatly increases the chance of a false positive.
3. No. The effect may be too small to matter commercially or may not justify its cost.

**Competency:** `AI_MATHS_STATS_01`

**Evidence:** Student analyses an A/B test correctly and makes a recommendation that weighs significance and business value.

### Lesson 15: Correlation and Causation

*Statistics · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Compute and interpret correlation coefficients.
- Explain confounding variables.
- Explain why randomised experiments establish causation.

#### Narration script

Correlation measures how strongly two variables move together, from minus one to one. It captures linear relationships only.

Correlation does not prove causation. Ice cream sales and drowning incidents both rise in summer, because hot weather drives both. Hot weather is a confounding variable.

Machine learning models learn correlations. A model that predicts loan default from postcode may be using postcode as a proxy for income or for protected characteristics. The prediction may be accurate and still unfair or unstable when circumstances change.

Randomised experiments, such as A/B tests, establish causation because random assignment balances confounders between groups.

#### Visual direction

- Scatter plots for correlations of -0.9, 0, 0.5 and 0.9.
- Causal diagram with weather pointing to both ice cream sales and drownings.
- A curved relationship with a correlation near zero, labelled "strong but non-linear".

#### Demonstration

```python
import numpy as np

rng = np.random.default_rng(5)
temperature = rng.normal(25, 5, 365)
ice_cream = 50 + 8 * temperature + rng.normal(0, 20, 365)
drownings = 1 + 0.2 * temperature + rng.normal(0, 1, 365)
print(np.corrcoef(ice_cream, drownings)[0, 1].round(2))   # strongly correlated, not causal
```

#### Practical exercise

For five given claims drawn from business dashboards, identify a plausible confounder for each and describe an experiment that would test the causal claim.

#### Knowledge check

1. What range can a correlation coefficient take?

2. What is a confounding variable?

3. Why do randomised experiments support causal conclusions?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. From -1 to 1.
2. A variable that influences both of the variables being compared, creating a correlation that is not a direct causal effect.
3. Random assignment balances known and unknown confounders across groups, so differences in outcome can be attributed to the treatment.

**Competency:** `AI_MATHS_STATS_01`

**Evidence:** Student identifies confounders and proposes valid experiments.

### Lesson 16: Linear Regression from First Principles

*Models · 60-75 minutes*

#### Learning objectives

Students should be able to:

- Express linear regression in matrix form.
- Implement mean squared error and its gradient.
- Train linear regression with gradient descent and compare with scikit-learn.

#### Narration script

Linear regression predicts a number as a weighted sum of features plus a bias. In matrix form, predictions equal X times w plus b.

We measure error with mean squared error: the average of the squared differences between predictions and true values. Squaring penalises large errors heavily and makes the loss smooth.

The gradient of the mean squared error with respect to the weights is two over n times X transposed times the errors. With that, gradient descent trains the model, exactly as in Lesson 07.

Features on very different scales, such as floor area in square metres and number of bedrooms, slow gradient descent down. Standardising features to mean zero and unit variance fixes this.

#### Visual direction

- Scatter plot with a regression line adjusting itself as the loss curve falls.
- Matrix form diagram: X times w equals predictions, with shapes labelled.
- Elongated and round loss contours showing the effect of feature scaling.

#### Demonstration

```python
import numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(0)
X = rng.normal(size=(300, 3))
true_w, true_b = np.array([4.0, -2.0, 0.5]), 10.0
y = X @ true_w + true_b + rng.normal(0, 0.5, 300)

w, b, lr = np.zeros(3), 0.0, 0.05
for _ in range(1000):
    err = X @ w + b - y
    w -= lr * (2 / len(y)) * (X.T @ err)
    b -= lr * (2 / len(y)) * err.sum()

ref = LinearRegression().fit(X, y)
print(w.round(3), round(b, 3))
print(ref.coef_.round(3), round(ref.intercept_, 3))
```

#### Practical exercise

Extend the implementation to standardise features, record the loss each epoch and stop early when the improvement falls below a tolerance. Show that the result matches scikit-learn on the provided housing data.

#### Knowledge check

1. What is mean squared error?

2. Why standardise features before gradient descent?

3. What is the gradient of MSE with respect to w in matrix form?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The average of the squared differences between predicted and true values.
2. Features on different scales make the loss surface elongated, which slows or destabilises gradient descent.
3. (2/n) times X transposed times (Xw + b - y).

**Competency:** `AI_MATHS_MODELS_01`

**Evidence:** Student's from-scratch implementation matches the library result within a stated tolerance.

### Lesson 17: Logistic Regression and the Sigmoid

*Models · 60-75 minutes*

#### Learning objectives

Students should be able to:

- Explain how the sigmoid turns a score into a probability.
- Implement binary cross-entropy loss and its gradient.
- Choose a decision threshold based on costs.

#### Narration script

Logistic regression is a classification model. It computes a weighted sum like linear regression, then passes it through the sigmoid function, which squeezes any number into the range zero to one, interpreted as a probability.

The loss is binary cross-entropy. It heavily penalises confident wrong predictions, such as predicting 0.99 for something that is actually false.

Conveniently, the gradient has the same simple form as linear regression: X transposed times the errors, divided by n, where the errors are the predicted probabilities minus the true labels.

The model outputs a probability. Turning it into a decision needs a threshold. The default of 0.5 is rarely right for business problems: if missing fraud costs far more than reviewing a false alarm, lower the threshold.

#### Visual direction

- Sigmoid curve with scores mapped to probabilities.
- Cross-entropy loss plotted against predicted probability for true and false labels.
- Threshold slider moving along a probability axis, with true and false positives updating in a table.

#### Demonstration

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def bce(p, y, eps=1e-12):
    p = np.clip(p, eps, 1 - eps)
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))

rng = np.random.default_rng(1)
X = rng.normal(size=(500, 2))
y = (X[:, 0] + 0.5 * X[:, 1] + rng.normal(0, 0.5, 500) > 0).astype(float)

w, b = np.zeros(2), 0.0
for _ in range(2000):
    p = sigmoid(X @ w + b)
    w -= 0.1 * X.T @ (p - y) / len(y)
    b -= 0.1 * (p - y).mean()
print(w.round(2), round(b, 2), round(bce(sigmoid(X @ w + b), y), 4))
```

#### Practical exercise

Train the model on the churn dataset, then choose a threshold that minimises total cost when a missed churner costs R1,500 and an unnecessary retention offer costs R200. Report the threshold and the expected cost.

#### Knowledge check

1. What does the sigmoid function output?

2. Why does binary cross-entropy suit classification?

3. Why might a threshold other than 0.5 be better?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A value between 0 and 1, interpreted as a probability.
2. It strongly penalises confident wrong predictions and its gradient trains probabilistic outputs effectively.
3. Different errors have different costs. The threshold should minimise the overall cost of false positives and false negatives.

**Competency:** `AI_MATHS_MODELS_01`

**Evidence:** Student trains logistic regression from scratch and selects a cost-based threshold.

### Lesson 18: Loss Functions and Maximum Likelihood

*Models · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compare common loss functions and when to use them.
- Explain maximum likelihood estimation in plain terms.
- Connect cross-entropy to how language models are trained.

#### Narration script

A loss function defines what "wrong" means. The choice shapes what the model learns.

Mean squared error suits regression with roughly normal errors. Mean absolute error is less sensitive to outliers. Cross-entropy suits classification.

Many loss functions come from one idea, maximum likelihood: choose the parameters that make the observed data most probable. For classification, maximising likelihood is the same as minimising cross-entropy.

Language models are trained the same way. At every position in the training text, the model predicts a distribution over the next token, and the loss is the cross-entropy against the token that actually came next.

#### Visual direction

- MSE and MAE plotted against error size, with an outlier's effect highlighted.
- Likelihood surface for a coin's bias peaking at the observed proportion of heads.
- A sentence with each next token's predicted probability and its loss contribution.

#### Demonstration

```python
import numpy as np

heads, flips = 7, 10
p_grid = np.linspace(0.01, 0.99, 99)
log_likelihood = heads * np.log(p_grid) + (flips - heads) * np.log(1 - p_grid)
print(p_grid[np.argmax(log_likelihood)])   # 0.7
```

#### Practical exercise

Fit a regression model with MSE and with MAE on data containing outliers. Plot both fitted lines and explain which you would use for delivery-time prediction and why.

#### Knowledge check

1. When is mean absolute error preferable to mean squared error?

2. What is maximum likelihood estimation?

3. What loss is used to train language models on next-token prediction?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. When the data contains outliers that should not dominate the fit.
2. Choosing the parameters under which the observed data is most probable.
3. Cross-entropy between the predicted token distribution and the actual next token.

**Competency:** `AI_MATHS_MODELS_01`

**Evidence:** Student compares loss functions on data with outliers and justifies a choice.

### Lesson 19: Dimensionality Reduction with PCA

*Linear algebra in practice · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Explain why high-dimensional data is hard to work with.
- Apply PCA and interpret explained variance.
- Visualise embeddings in two dimensions.

#### Narration script

Data with many features is hard to visualise, slow to process and can make models overfit. Dimensionality reduction finds a smaller set of features that keeps most of the information.

Principal component analysis, PCA, finds the directions along which the data varies most. The first principal component captures the most variance, the second the next most, and so on, each at right angles to the others.

The explained variance ratio tells you how much information each component keeps. If three components keep 95% of the variance of 50 features, you can often work with three.

PCA is also a quick way to look at embeddings. Projecting 1,024-dimensional text embeddings to two dimensions lets you see whether similar texts cluster together, as a sanity check.

#### Visual direction

- A tilted cloud of points with the first and second principal component axes drawn.
- Points projected onto the first component, collapsing 2D to 1D.
- Scree plot of explained variance per component with a cumulative line.

#### Demonstration

```python
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

digits = load_digits()                 # 64 features per image
pca = PCA(n_components=10).fit(digits.data)
print(pca.explained_variance_ratio_.cumsum().round(3))
coords = PCA(n_components=2).fit_transform(digits.data)
print(coords.shape)                    # (1797, 2), ready to scatter plot by digit label
```

#### Practical exercise

Embed 60 short product reviews with the provided embedding file, reduce them to two dimensions with PCA, plot them coloured by sentiment and describe what you see.

#### Knowledge check

1. What does the first principal component represent?

2. What does an explained variance ratio of 0.95 for the first three components mean?

3. Why is PCA useful for inspecting embeddings?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The direction in which the data varies the most.
2. Those three components together capture 95% of the variance in the original features.
3. It projects high-dimensional vectors into two or three dimensions so clusters and outliers can be seen.

**Competency:** `AI_MATHS_LINALG_01`

**Evidence:** Student applies PCA, interprets explained variance and visualises embeddings.

### Lesson 20: Module Project Workshop: Mathematics Toolkit

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the module project.
- Apply testing practices to numerical code.
- Present quantitative results with uncertainty.

#### Narration script

In the module project, you build a small, tested Python package called mathkit that implements core methods from this module, then use it on a real analysis.

Numerical code needs careful testing. Compare results with trusted libraries using tolerances, test edge cases such as empty arrays and zero vectors, and use gradient checks for every gradient you implement.

The analysis part of the project asks you to decide, using statistics, whether a new support chatbot prompt is better than the current one. Your report must state the uncertainty in every number you give.

#### Visual direction

- Project brief with the package modules and the analysis task highlighted.
- Test output showing tolerance-based comparisons passing.
- Example results table with confidence intervals.

#### Demonstration

Demonstrate the starter repository, a test comparing a from-scratch function with NumPy using numpy.testing.assert_allclose and a gradient check test.

```python
import numpy as np
from numpy.testing import assert_allclose
from mathkit.similarity import cosine_similarity

def test_cosine_matches_definition():
    a, b = np.array([1.0, 2.0, 3.0]), np.array([4.0, 5.0, 6.0])
    expected = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    assert_allclose(cosine_similarity(a, b), expected, rtol=1e-9)
```

#### Practical exercise

Set up the starter repository, make the provided failing test pass and submit your project plan listing the functions you will implement first.

#### Knowledge check

1. Why compare numerical results using a tolerance rather than exact equality?

2. What is a gradient check?

3. What must every reported number in the analysis include?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Floating point arithmetic introduces tiny rounding differences, so exact equality would fail for correct code.
2. Comparing an implemented analytic gradient with a numeric finite-difference estimate.
3. An indication of uncertainty, such as a confidence interval, and the sample size.

**Competency:** `AI_MATHS_MODELS_01`

**Evidence:** Student's repository passes the starter tests and contains a project plan.

## 5. Module project: mathkit and the chatbot prompt decision

### Part A: mathkit package

Implement a small Python package with these modules, each with tests:

| Module | Functions |
|---|---|
| `mathkit.vectors` | `norm`, `normalise`, `dot` |
| `mathkit.similarity` | `cosine_similarity`, `top_k_similar` (vectorised) |
| `mathkit.optim` | `gradient_descent(loss, grad, x0, lr, steps, tol)`, `numeric_gradient` |
| `mathkit.stats` | `bootstrap_ci(values, metric, n, alpha)`, `describe(values)` returning mean, median, p95, IQR |
| `mathkit.models` | `LinearRegressionGD`, `LogisticRegressionGD` with `fit`, `predict`, `predict_proba` and loss history |
| `mathkit.reduce` | `pca(X, k)` using the covariance matrix or SVD, returning components and explained variance ratio |

### Part B: analysis

A support team ran an A/B test of two chatbot prompts for two weeks. The dataset contains conversation ID, variant, resolved (yes or no), customer rating and tokens used.

1. Describe the data and check the randomisation (variant sizes, time balance).
2. Compare resolution rates with a confidence interval and a significance test.
3. Compare cost per resolved conversation using token usage at the supplied price per token.
4. Recommend which prompt to keep, stating the uncertainty and any risks.

### Deliverables

- Repository with package, tests (at least 30), notebook for Part B and README.
- A report of at most 1,200 words.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Correctness of mathkit functions, verified against libraries and gradient checks | 30 |
| Test quality: tolerances, edge cases, gradient checks | 15 |
| Code quality: vectorisation, shape assertions, clear structure, type hints | 10 |
| Part B statistical analysis: correct methods, uncertainty reported, randomisation checked | 25 |
| Recommendation: weighs significance, effect size and cost; clearly communicated | 20 |

Total: 100 marks.

## 7. Automated tests

- Hidden tests compare each mathkit function with NumPy, SciPy or scikit-learn on random inputs, using relative tolerances.
- Edge-case tests: zero vectors, single-row inputs, empty arrays, mismatched shapes (must raise clear errors).
- Performance test: `top_k_similar` over 100,000 vectors of 384 dimensions completes within a time limit, which rules out Python loops.
- `LinearRegressionGD` and `LogisticRegressionGD` must reach a loss within 1% of the library solution on hidden datasets.
- The Part B notebook must execute top to bottom and produce the summary table in the required format.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored, with a Python environment available.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions on concepts and notation | 15 |
| B | Calculations: shapes, dot products, derivatives, a Bayes problem, a confidence interval | 25 |
| C | Applied: implement and debug a short gradient descent or similarity function, and interpret an A/B test result | 20 |

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_MATHS_LINALG_01` | 01, 02, 03, 04, 05, 19 | Student connects each branch of mathematics to a concrete AI use. Student implements and tests vector normalisation correctly. Student implements vectorised similarity search and returns the correct nearest items. Student predicts matrix product shapes correctly and explains invalid cases. Student fixes shape bugs and adds assertions that would detect them. Student applies PCA, interprets explained variance and visualises embeddings. |
| `AI_MATHS_CALCULUS_01` | 06, 07, 08 | Student derives, implements and numerically verifies derivatives. Student implements gradient descent and explains learning rate effects with plotted evidence. Student computes gradients by hand and confirms them with autograd. |
| `AI_MATHS_PROB_01` | 09, 10, 11 | Student estimates probabilities by simulation and compares them with exact values. Student applies Bayes' theorem to a business case and draws a correct operational conclusion. Student implements a numerically stable softmax and explains the stability issue. |
| `AI_MATHS_STATS_01` | 12, 13, 14, 15 | Student produces a correct statistical summary and justifies the choice of statistic. Student reports metrics with bootstrap intervals and relates interval width to sample size. Student analyses an A/B test correctly and makes a recommendation that weighs significance and business value. Student identifies confounders and proposes valid experiments. |
| `AI_MATHS_MODELS_01` | 16, 17, 18, 20 | Student's from-scratch implementation matches the library result within a stated tolerance. Student trains logistic regression from scratch and selects a cost-based threshold. Student compares loss functions on data with outliers and justifies a choice. Student's repository passes the starter tests and contains a project plan. |

## 10. AI tutor notes

- **Visual first:** when a student is stuck on a concept, the tutor offers a small numeric example and a plot before any formula.
- **Check understanding with numbers:** the tutor asks students to predict a result, such as the shape of a product or the sign of a derivative, then run code to confirm it.
- **Bayes problems:** the tutor encourages natural frequencies ("out of 100,000 transactions") rather than formula substitution, and checks for the base rate fallacy.
- **Statistics integrity:** the tutor challenges claims made without uncertainty and asks how many examples a result is based on.
- **No answer dumping:** for project functions, the tutor can explain the mathematics and review a student's attempt, but does not supply complete implementations.

## 11. Production notes

- **Visuals:** this module relies heavily on animated diagrams: vectors, loss surfaces, distributions and PCA projections. Build them as reusable Remotion components (vector plot, surface descent, distribution, contour plot) driven by the same parameters as the lesson code, so visuals and code always agree.
- **Notation:** on-screen formulas use consistent notation across lessons: bold lowercase for vectors, uppercase for matrices, n for sample size.
- **Voice:** add pronunciation entries for sigma, softmax, logit, eigenvector and Bayes.
- **Datasets:** housing, churn, A/B test and review embedding datasets are synthetic and versioned with the course assets.

## 12. Completion criteria

A student completes AI 02 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 03, 07, 10, 13, 16 and 17.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
