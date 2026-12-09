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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: four labelled panels: linear algebra, calculus, probability and statistics, each with a small icon.*

Welcome to AI 02, Mathematics and Statistics for AI. If the word mathematics makes you a little nervous, this lesson is for you. I want to set realistic expectations about how much mathematics you need, and show you exactly where each part of it appears in real AI systems.

Here is the honest position. You do not need to be a mathematician to be an AI engineer. You will not be asked to prove theorems. But you do need enough mathematics to understand what your tools are doing, to debug them when they behave strangely and to evaluate them honestly. Engineers who skip this end up treating models as magic boxes, and magic boxes are very hard to fix.

The mathematics you need falls into four areas.

*On screen: a customer shown as a row of three numbers, then a whole table of customers, then a long list of numbers labelled embedding.*

Linear algebra is the language of data. A customer described by their age, annual spend and visits per month is a vector: a list of three numbers. A dataset of a thousand customers is a matrix: a table of numbers. And when a modern model turns a sentence into an embedding, the result is a vector with hundreds or thousands of numbers. Almost everything a model touches is a vector or a matrix.

*On screen: a curve with a ball rolling down it towards the lowest point.*

Calculus is how models learn. Training a model means adjusting its parameters so that its errors get smaller. But which way should each parameter move, and by how much? The answer comes from derivatives, which measure how the error changes when a parameter changes. Every neural network you will train is trained this way.

*On screen: a bar chart of probabilities over possible next words.*

Probability describes uncertainty. A fraud classifier does not say "fraud" or "not fraud" with certainty. It outputs a probability. A language model does not know what the next word must be. It produces a probability for every possible next token and chooses from that distribution. Reading those numbers correctly is a core engineering skill.

*On screen: two accuracy numbers, 84 and 87 per cent, with a question mark between them.*

Statistics keeps you honest. Suppose your new prompt scores 87 per cent on a test set and the old one scored 84. Is the new prompt better, or is that difference just noise from a small sample? Statistics answers that question. Without it, teams ship changes that make no real difference and abandon changes that would have helped.

*On screen: three code snippets from later modules, each with a highlight on the mathematics inside it.*

Let me make this concrete with three short snippets from later in the programme.

The first is from AI 07, on retrieval. It finds documents related to a question by computing cosine similarity between vectors. That is linear algebra. You will learn it in lessons 2 and 3.

The second is a single gradient descent step from AI 04. The weights are updated by subtracting the learning rate times the gradient. That is calculus. You will implement it yourself in lesson 7.

The third is a confidence interval around an evaluation score from AI 09. It tells you the range in which the true score probably lies. That is statistics, and you will compute one in lesson 13.

You do not need to understand these snippets yet. By the end of this module, you will be able to read each line and explain it.

*On screen: the module's three-step teaching pattern: picture, code, plain words.*

Here is how this module teaches. Every concept is shown visually first, so you have a picture of what it means. Then it is written in code, usually with NumPy. Then you explain it in plain words.

That gives you a practical test of understanding. If you can write it in NumPy and explain it in plain words to a colleague, you understand it well enough for AI engineering. You do not need to memorise formulas. You can always look them up. What you need is to know what they mean and when to use them.

The module ends with a project in which you build a small, tested library of these methods and use it to make a real decision with evidence. Let us start with vectors.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a two-dimensional grid with an arrow drawn from the origin to the point three, two.*

In this lesson you meet the most basic object in AI mathematics: the vector. You will learn what vectors are, how to combine them and how to measure their length.

A vector is an ordered list of numbers. That is the whole definition. The list three, two is a vector with two components. The list thirty-five, twelve thousand, four is a vector with three components.

Geometrically, you can picture a two-component vector as an arrow from the origin, the point zero, zero, to the point it describes. The vector three, two is an arrow that goes three steps right and two steps up. That picture is useful, because many vector operations have a clear meaning when you think of arrows.

*On screen: a customer card showing age 35, annual spend 12,000 and visits per month 4, turning into a vector.*

In AI, vectors represent things. A customer described by age, annual spend in rand and visits per month is a vector with three components: thirty-five, twelve thousand, four. Every customer in your dataset is a point in a three-dimensional space.

A word or sentence embedding is also a vector, but with many more components, often 1,024 or more. We cannot picture 1,024 dimensions. Nobody can. But here is the reassuring part: the same rules apply in 1,024 dimensions as in two. If you understand an operation with two-dimensional arrows, you understand it for embeddings.

*On screen: two arrows placed head to tail, with the resulting sum drawn as a third arrow.*

Let us look at the operations. Adding two vectors combines them component by component. The vector one, two plus the vector three, one is four, three. Geometrically, you place the second arrow at the tip of the first, and the sum is the arrow from the start to the end.

Subtracting works the same way, component by component. Subtraction is very useful: the difference between two vectors is the arrow from one point to the other. When you want to know how two customers differ, you subtract their vectors.

*On screen: an arrow stretched to twice its length, then shrunk to half, then flipped by a negative number.*

Multiplying a vector by a single number, called a scalar, multiplies every component. Two times the vector three, two is six, four. Geometrically, it stretches the arrow to twice its length without changing its direction. Multiplying by a half shrinks it. Multiplying by a negative number flips it to point the opposite way.

*On screen: a right-angled triangle formed by the components three and two, with the arrow as its long side.*

Now length. The length of a vector is called its norm. For the vector three, four, picture a right-angled triangle with sides three and four. The arrow is the long side. By Pythagoras, its length is the square root of three squared plus four squared, which is the square root of twenty-five, which is five.

The same formula works in any number of dimensions: square every component, add them up and take the square root. In NumPy, np.linalg.norm does this for you.

*On screen: several arrows of different lengths all scaled to touch a circle of radius one.*

Dividing a vector by its norm gives a unit vector. A unit vector points in the same direction as the original but has a length of exactly one. This is called normalising.

Why does this matter? When we compare embeddings, we usually care about direction, which captures meaning, and not about length, which can vary for reasons that have nothing to do with meaning. Normalising every vector to length one removes length from the comparison. You will see in the next lesson that it also makes similarity calculations simpler and faster.

*On screen: the NumPy demonstration code with vectors, addition, scaling, norm and normalisation.*

In the demonstration code, we create two vectors with np.array, add them, subtract them and scale them. Then we compute the norm with np.linalg.norm and normalise by dividing the vector by its norm. Finally, we check that the norm of the normalised vector is one.

That last step is a habit worth building. Whenever you implement a mathematical operation, check a property you know must be true. A normalised vector must have length one. If it does not, there is a bug.

*On screen: a warning box showing a zero vector and the words "division by zero".*

One edge case to watch for. The zero vector, where every component is zero, has a norm of zero, and you cannot divide by zero. In real systems this happens more often than you might expect, for example an empty document that produces an all-zero vector. Your code should check for it and handle it rather than producing a result full of errors. In the exercise, you will write a normalise function that does exactly that.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: two arrows from the origin with a small angle between them, then two arrows at right angles, then two pointing in opposite directions.*

In this lesson you learn how to measure whether two vectors are similar. This is one of the most used ideas in modern AI. Every time a system finds documents related to a question, recommends a similar product or groups similar support tickets, it is measuring similarity between vectors.

*On screen: two vectors, one, two, three and four, five, six, with matching components multiplied and the products added.*

Start with the dot product. To compute it, multiply matching components and add the results. For the vectors one, two, three and four, five, six, that is one times four, plus two times five, plus three times six, which is four plus ten plus eighteen, which is thirty-two.

What does that number mean? Geometrically, the dot product measures how much two vectors point in the same direction, scaled by their lengths. If two vectors point the same way, the dot product is large and positive. If they are at right angles, it is zero. If they point in opposite directions, it is negative.

*On screen: the cosine similarity formula, the dot product divided by the product of the two lengths, with a scale from minus one to one.*

The problem with the raw dot product is that it depends on length. A very long vector gives a large dot product with almost anything. To measure direction alone, we divide the dot product by both lengths. The result is called cosine similarity, because it equals the cosine of the angle between the vectors.

Cosine similarity always falls between minus one and one. One means the vectors point exactly the same way. Zero means they are unrelated, at right angles. Minus one means they point in opposite directions.

*On screen: a two-dimensional map of sentences, with "How do I return an item?" close to "What is your refund policy?" and far from "What time do you open?".*

Here is why this matters so much. Embedding models convert text into vectors in such a way that texts with similar meanings point in similar directions. "How do I return an item?" and "What is your refund policy?" use different words, but their embeddings have a high cosine similarity. "What time do you open?" points somewhere quite different.

So to find documents related to a question, we embed the question, embed every document, compute the cosine similarity between the question and each document, and rank the documents from highest to lowest. That is semantic search, and it is the foundation of retrieval-augmented generation, which you will build in AI 07.

*On screen: two points with a straight line drawn between them, labelled Euclidean distance.*

There is another way to compare vectors: Euclidean distance. This is the straight-line distance between the two points, the same idea as measuring with a ruler. You compute it by subtracting the vectors and taking the norm of the difference. Smaller distance means more similar.

So which should you use? For embeddings, cosine similarity is the usual choice, because it ignores length and focuses on direction. But here is a useful fact: if your vectors are normalised to length one, ranking by Euclidean distance and ranking by cosine similarity give exactly the same order. The closest vectors by distance are also the most similar by angle.

*On screen: the line "for unit vectors, cosine similarity equals the dot product".*

There is one more shortcut. For unit vectors, the lengths are both one, so cosine similarity is simply the dot product. That is why many vector databases ask you to normalise your embeddings first. A dot product is very fast to compute, and with normalised vectors it gives you cosine similarity directly.

*On screen: the demonstration code, computing similarities between a question and five short documents and printing them ranked.*

In the demonstration, we have small example vectors standing in for the embeddings of a question and five documents. We write a cosine similarity function using np.dot and np.linalg.norm. We compute the similarity of the question to each document, sort the results and print them in order.

Then we normalise every vector and compute plain dot products instead. The ranking is identical. Finally, we compute Euclidean distances on the normalised vectors and rank from smallest to largest. Again, the same order.

That is worth seeing with your own eyes, because it means you can choose whichever measure your tools support without changing the results.

*On screen: a reminder box: "high similarity means similar direction, not correct answer".*

One caution before we finish. High similarity means the texts are about similar things. It does not mean a document answers the question correctly, or that it is up to date. Retrieval finds candidates. Later in the programme, you will learn to check whether what was retrieved actually supports the answer.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a spreadsheet of 500 customers and 8 features, which transforms into a grid of numbers labelled 500 by 8.*

In this lesson we move from vectors to matrices. Matrices are how we represent whole datasets and the weights inside models, and matrix multiplication is the single most important operation in modern AI.

A matrix is a rectangular grid of numbers, arranged in rows and columns. We describe its size as rows by columns. A dataset with 500 customers and 8 features is a 500 by 8 matrix. Each row is one customer, a vector of 8 numbers. Each column is one feature across all customers.

*On screen: a row of the first matrix and a column of the second highlighted, with their dot product filling one cell of the result.*

Now matrix multiplication. To multiply two matrices, you take each row of the first matrix and each column of the second, and compute their dot product. That dot product becomes one entry in the result. The entry in row i, column j of the result is the dot product of row i of the first matrix with column j of the second.

That means the rows of the first matrix and the columns of the second must have the same length. In other words, the inner dimensions must match.

*On screen: the shapes 500 by 8 and 8 by 3 written side by side, with the two inner 8s circled and the outer numbers forming 500 by 3.*

Here is the shape rule, and I want you to remember it. Write the two shapes side by side. A 500 by 8 matrix times an 8 by 3 matrix. The inner numbers, 8 and 8, must match. The outer numbers give the shape of the result: 500 by 3.

If the inner numbers do not match, for example 500 by 8 times 3 by 8, the multiplication is not defined, and NumPy will raise an error. When you see that error, write the shapes down side by side and you will usually spot the problem immediately.

*On screen: a neural network layer drawn as a box, with an input matrix entering and an output matrix leaving, and a weight matrix inside.*

Why does this matter so much? Because this single operation is what a neural network layer does. The input is a matrix: a batch of examples, each a row of features. The layer holds a weight matrix. The layer multiplies the input by the weights, adds a bias and applies an activation function.

If you feed 500 customers with 8 features into a layer with 3 outputs, the weight matrix is 8 by 3, and the output is 500 by 3: three new numbers for every customer, all computed in one multiplication.

Most of the computation in modern AI, including in large language models, is matrix multiplication. That is why graphics processors matter so much. They were designed to do huge numbers of these multiplications in parallel, and they are vastly faster at it than an ordinary processor.

*On screen: a matrix flipping over its diagonal, with rows becoming columns.*

Two more ideas. The transpose of a matrix flips it over its diagonal, turning rows into columns. A 500 by 8 matrix becomes 8 by 500. In NumPy, you write a dot T.

Transposes appear constantly, often to make shapes line up. If you have two matrices that are both 500 by 8 and you need to multiply them, you can multiply the transpose of the first by the second, 8 by 500 times 500 by 8, giving an 8 by 8 result. You will see exactly this shape in the formula for regression in lesson 16.

*On screen: an identity matrix with ones on the diagonal and zeros elsewhere, multiplied by another matrix that comes out unchanged.*

The identity matrix is a square matrix with ones along the diagonal and zeros everywhere else. Multiplying any matrix by the identity leaves it unchanged, just as multiplying a number by one leaves it unchanged. It is useful as a starting point and in formulas, and np.eye creates one.

*On screen: the demonstration code, with a manual loop version and the at operator version side by side, and a timing comparison.*

In the demonstration, we first implement matrix multiplication with three nested Python loops, exactly following the definition: for each row, for each column, compute the dot product. Then we use NumPy's at operator, which is the matrix multiplication symbol in Python. We check that both give the same answer with np.allclose.

Then we time them on larger matrices. The NumPy version is many times faster. That is the same lesson you learned in AI 01 about vectorisation, and it is why you should never write your own loops for matrix operations in real code. Write the loop once to understand the idea, then use the library.

In the exercise, you will predict the shape of the result for a series of multiplications before running them, then check your predictions in NumPy. Practise until predicting shapes is automatic.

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

*Full lecture script, about 6 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a square grid of points that rotates, then stretches, then flattens onto a line, as a matrix is applied.*

In this lesson we look at matrix multiplication in a different way, as a transformation of space. Then we turn to something entirely practical: how to stop shape errors from eating your time.

When you multiply a vector by a matrix, you get a new vector. Geometrically, the matrix has moved the point somewhere else. And if you apply the same matrix to every point in a grid, you see that it transforms the whole space. Depending on the numbers in the matrix, it can rotate the space, stretch it along some directions, squash it, or project it down into fewer dimensions.

*On screen: two clusters of points that overlap in the original space, then separate after a transformation.*

This is a helpful way to think about what neural networks do. A network is a chain of transformations: multiply by a weight matrix, apply an activation function, multiply by the next weight matrix, apply another activation, and so on.

Each transformation reshapes the space a little. Training chooses the weights so that, by the end of the chain, the data is arranged in a way that makes the task easy. For example, points representing spam and points representing genuine email might be tangled together in the original space, but after several learned transformations they sit on clearly separate sides. The network has learned a useful representation.

The activation functions between the layers matter. Without them, a chain of matrix multiplications collapses into a single matrix multiplication, which can only rotate, stretch and project. The activations add the bends that let networks learn curved boundaries.

*On screen: two different shape conventions for an image batch: batch, height, width, channels and batch, channels, height, width.*

Now the practical part. In real AI code, most mathematics bugs are shape bugs. The maths is usually right. The arrays are simply arranged differently from what the code expects.

Here is a classic example. A batch of colour images can be stored with the shape batch, height, width, channels. That is how many image libraries load them. But PyTorch expects batch, channels, height, width. The numbers are identical. Only the order of the dimensions differs. If you pass the wrong one, you either get an error or, worse, the code runs and produces nonsense.

*On screen: reshape, stack and concatenate each shown with a small diagram of the shapes before and after.*

You need a few tools to rearrange arrays confidently.

Reshape changes the shape without changing the data, as long as the total number of elements stays the same. A vector of twelve numbers can become a 3 by 4 matrix or a 4 by 3 matrix. You can write minus one for one dimension, and NumPy will work it out.

Stacking combines several arrays along a new dimension. Stack ten vectors of length five and you get a 10 by 5 matrix.

Concatenation joins arrays along an existing dimension. Join a 10 by 5 matrix and a 20 by 5 matrix along the rows and you get 30 by 5.

Transpose, or the more general np.transpose with an order of axes, reorders dimensions. That is how you fix the image example: move the channels dimension from the end to position one.

*On screen: broadcasting a vector of column means across a matrix, with the vector stretched down every row.*

And remember broadcasting from AI 01. When you subtract a vector of eight column means from a 500 by 8 matrix, NumPy stretches the vector down all 500 rows. Broadcasting is powerful, but it can also hide bugs. If you accidentally have a vector shaped 500 by 1 instead of 1 by 8, broadcasting may still succeed and produce a 500 by 8 result that is completely wrong.

*On screen: three habits listed: print shapes, name dimensions in comments, assert shapes.*

So build three habits.

First, print shapes at each step while you are developing. It takes seconds and shows you exactly where things go wrong.

Second, name dimensions in comments. Next to a line of code, write a short comment such as "shape: batch, features". Anyone reading the code, including you next month, can then check each operation.

Third, add assertions. An assert statement that checks a shape, such as asserting that X dot shape at position one equals eight, costs nothing to run. If the shape is wrong, the program stops at that exact line with a clear message, instead of failing ten steps later with a confusing error, or not failing at all.

*On screen: a buggy script with an error several lines away from the real cause, then the same script with an assertion catching it at the source.*

In the demonstration, we take a short script that standardises a dataset and multiplies it by a weight matrix. It contains a bug: the means were computed along the wrong axis. Without assertions, the error appears much later, at the matrix multiplication, and the message is hard to connect to the real cause. With one assertion after computing the means, the program stops at the right line, and the fix is obvious: change axis one to axis zero.

In the exercise, you will be given five short scripts with shape bugs. For each one, find the bug, fix it and add an assertion that would have caught it.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a curve with a tangent line touching it at a point, and the slope of the tangent labelled derivative.*

We now begin the calculus part of the module. Calculus can seem intimidating, but the idea you need is simple and very visual. In this lesson you learn what a derivative is, how to compute a few simple ones and how to estimate any derivative numerically with code.

A derivative tells you how fast a function's output changes as its input changes. On a graph, it is the slope of the curve at a particular point.

Think of driving. Your position changes over time. Your speed is the rate at which your position changes. Speed is the derivative of position with respect to time. If the speedometer says eighty kilometres an hour, that is the rate of change at this instant, not the average over the whole trip.

*On screen: a curve with tangent lines at three points: one sloping up, one sloping down and one flat at the bottom.*

The sign of the derivative tells you the direction.

If the derivative is positive, increasing the input increases the output. The curve is going uphill.

If the derivative is negative, increasing the input decreases the output. The curve is going downhill.

At a minimum or a maximum, the curve is momentarily flat, so the derivative is zero.

That last point is the key to machine learning. Training a model means finding parameter values where the loss is as small as possible. At a minimum, the slope is zero. And away from the minimum, the slope tells you which way to go to get there.

*On screen: three rules written out: the derivative of x squared is 2x, the derivative of a constant is zero and the derivative of a sum is the sum of the derivatives.*

You can compute many derivatives with a few rules.

The derivative of x squared is two x. At x equals three, the slope of x squared is six. At x equals zero, it is zero, which is where the bowl-shaped curve has its minimum.

More generally, the derivative of x to the power n is n times x to the power n minus one. So the derivative of x cubed is three x squared.

The derivative of a constant is zero, because a constant does not change.

A constant multiplied by a function keeps the constant. The derivative of five x squared is ten x.

And the derivative of a sum is the sum of the derivatives. So the derivative of x squared plus three x plus seven is two x plus three.

Those rules cover most of what you will do by hand in this module. For complicated functions, frameworks such as PyTorch compute derivatives automatically.

*On screen: a curve zoomed in very closely at one point until it looks like a straight line.*

Now a very practical technique. You can estimate a derivative numerically, without any rules at all.

Here is the idea. Pick the point x. Nudge it by a tiny amount, h, such as one millionth. Compute the function at x plus h and at x minus h. The difference in outputs, divided by the difference in inputs, two h, is approximately the slope.

This is called a finite difference. It works because if you zoom in far enough on a smooth curve, it looks like a straight line, and the slope of a straight line is easy to measure.

*On screen: the demonstration code, comparing the rule-based derivative of a function with the finite difference estimate at several points.*

In the demonstration, we define a function, f of x equals x squared plus three x. We write its derivative using the rules: two x plus three. Then we write a general function that estimates the derivative of any function at any point using finite differences.

We compare the two at several points. At x equals two, the rule gives seven, and the finite difference gives a number extremely close to seven. The tiny difference is rounding error from working with very small numbers.

*On screen: the phrase "gradient check" with a tick mark.*

Why is this useful, when we have the rules? Because it gives you a way to test your code. When you implement a derivative by hand in a model, you can check it against the finite difference estimate. If they agree closely, your implementation is probably right. If they disagree, you have a bug. This is called a gradient check, and you will use it in the module project to test every gradient you write.

A small warning: do not make h too small. If you use something like ten to the power minus twenty, rounding errors in the computer's arithmetic overwhelm the calculation. Values around ten to the power minus five or minus six work well for most checks.

In the exercise, you will compute derivatives of five functions by hand and verify each one with a finite difference check.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a three-dimensional surface shaped like a bowl, with a point on its side and an arrow pointing downhill.*

In this lesson you learn how models are actually trained. We extend the derivative from the last lesson to functions with many inputs, then use it to build gradient descent, the algorithm that trains almost every model you will meet.

Most models have many parameters. A simple linear model might have ten weights. A neural network might have millions. The loss depends on all of them at once. So we need a way to talk about how the loss changes when we adjust one particular parameter.

*On screen: the bowl surface sliced along one direction, showing a single curve and its slope.*

That is a partial derivative. A partial derivative measures how the loss changes when one parameter changes and all the others stay fixed. Imagine standing on a hillside. The partial derivative with respect to east tells you how steep the ground is if you walk directly east. The partial derivative with respect to north tells you how steep it is if you walk directly north.

You compute a partial derivative with the same rules as before, treating every other parameter as a constant.

*On screen: the partial derivatives collected into a vector, drawn as an arrow pointing uphill.*

Collect all the partial derivatives into a single vector, and you have the gradient. For a model with three parameters, the gradient has three components. For a model with a million parameters, it has a million.

The gradient has a beautiful property. It points uphill, in the direction where the loss increases fastest. And its length tells you how steep the slope is.

So, to reduce the loss, we step in the opposite direction. That is gradient descent. Compute the gradient. Take a small step against it. Compute the gradient again at the new position. Take another step. Repeat until the loss stops decreasing.

The update rule is short: new parameters equal old parameters minus the learning rate times the gradient.

*On screen: three animations side by side: tiny steps creeping down the bowl, well-sized steps reaching the bottom and huge steps bouncing wildly up the sides.*

The learning rate sets the size of each step, and choosing it well matters a great deal.

If the learning rate is too small, each step barely moves. Training works, but it is very slow. You might need millions of steps.

If it is too large, each step overshoots the minimum and lands on the other side of the valley, possibly higher than where it started. The loss can bounce around or grow larger and larger until it explodes into enormous numbers. If you ever see your loss suddenly become infinity, or the letters NaN, which means not a number, a learning rate that is too large is the first thing to check.

A good learning rate is large enough to make progress quickly and small enough to settle into the minimum.

*On screen: the demonstration code, minimising a simple two-parameter function, with the loss printed every few steps.*

In the demonstration, we minimise a simple function of two parameters: a bowl whose lowest point is at three, minus one. We write the function and its gradient using the rules from the last lesson. We start at zero, zero, choose a learning rate of 0.1 and run a hundred steps, printing the loss and the parameters every ten steps.

Watch the numbers. The loss drops quickly at first, then more slowly as we approach the bottom, where the slope flattens. The parameters converge towards three and minus one.

Then we run it again with a learning rate of 0.001. After a hundred steps, we have barely moved. And then with a learning rate of 1.1. The parameters jump further from the minimum with every step, and the loss grows. That is divergence, and seeing it once will help you recognise it in real training.

*On screen: a large dataset split into small random batches, with one batch at a time feeding a gradient calculation.*

One more idea before we finish. For a real model, the loss is an average over the whole training dataset. Computing the exact gradient means going through every example, which is slow when you have millions of them.

So in practice, we compute the gradient on a small random batch, perhaps thirty-two or a few hundred examples, take a step, then pick another batch. Each step uses a noisy estimate of the true gradient, but the estimates are good on average, and we can take far more steps in the same time.

This is stochastic gradient descent. Stochastic just means random. Variants of it, with names such as Adam, train almost every neural network, including the largest language models. When you see an optimiser in AI 04, remember that underneath, it is doing what you did in this lesson: compute a gradient, step downhill, repeat.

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

*Full lecture script, about 6 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a chain of boxes: input, multiply by weight, add bias, subtract target, square, loss.*

In this lesson you learn the chain rule, and with it you will understand backpropagation, the method every neural network uses to compute its gradients. We will work through one example by hand and then confirm it with PyTorch.

A neural network is a function inside a function inside a function. The input goes through a layer, then an activation, then another layer, and so on, until finally the loss is computed. To train the network, we need the derivative of the loss with respect to every weight, even weights buried deep inside that chain.

*On screen: a gear train with three gears of different sizes, showing how turning the first changes the speed of the last.*

The chain rule tells us how to do it. It says that the derivative of a composed function is the product of the derivatives of each step.

Here is a picture. Imagine three gears connected together. If the second gear turns three times for each turn of the first, and the third gear turns twice for each turn of the second, then the third gear turns six times for each turn of the first. You multiply the rates.

In symbols: if y depends on u, and u depends on x, then the derivative of y with respect to x equals the derivative of y with respect to u, times the derivative of u with respect to x.

*On screen: the loss written as w times x plus b minus y, all squared, broken into named steps.*

Let us apply it to a small example, a model with one weight. The prediction is w times x plus b. The loss is the prediction minus the true value y, squared.

Break it into steps. First, the prediction, p, equals w times x plus b. Second, the error, e, equals p minus y. Third, the loss equals e squared.

Now we go backwards from the loss.

The derivative of the loss with respect to e is two e, from the rule for squares.

The derivative of e with respect to p is one, because e is p minus a constant.

The derivative of p with respect to w is x, because p is w times x plus a constant.

Multiply them along the chain. The derivative of the loss with respect to w is two e, times one, times x. That is two times x times the error.

And for the bias b: the derivative of p with respect to b is one. So the derivative of the loss with respect to b is two times the error.

*On screen: numbers plugged in: w equals 2, x equals 3, b equals 1, y equals 10, with each step computed.*

Let us put in numbers. Say w is two, x is three, b is one and the true value y is ten. The prediction is two times three plus one, which is seven. The error is seven minus ten, minus three. The loss is nine.

The gradient for w is two times three times minus three, which is minus eighteen. The gradient for b is two times minus three, which is minus six.

Both gradients are negative. That means increasing w and b would reduce the loss. And that makes sense: our prediction of seven is too low, so the weight and bias should go up.

*On screen: the PyTorch demonstration code, with requires_grad, the loss calculation, backward and the printed gradients.*

Now let us confirm it with PyTorch. We create tensors for w and b with requires_grad set to true. That tells PyTorch to track every operation involving them. We compute the prediction and the loss with ordinary arithmetic. Then we call loss dot backward.

PyTorch fills in w dot grad and b dot grad. We print them: minus eighteen and minus six. Exactly what we computed by hand.

*On screen: a computational graph growing as the code runs, with nodes for each operation, then gradients flowing backward along the edges.*

What happened inside PyTorch? As your code ran, it built a computational graph: a record of every operation and how the results depend on each other. When you called backward, it walked through that graph from the loss to the parameters, applying the chain rule at each step.

That is backpropagation. In a real network with millions of parameters, many weights share parts of the same chain. Backpropagation computes each shared piece once and reuses it, which makes calculating millions of gradients only a few times more expensive than computing the loss itself. Without that efficiency, training modern networks would be impossible.

*On screen: a long chain of multiplications by small numbers, with the product shrinking towards zero.*

Why do you need to understand this if PyTorch does it for you? Because it helps you reason about problems.

Here is one you will meet in AI 04. In a very deep network, the gradient for an early layer is a product of many factors, one for each layer it passes back through. If those factors are often smaller than one, multiplying many of them together gives a number very close to zero. The early layers receive almost no gradient and barely learn. This is the vanishing gradient problem. Knowing that gradients are products along a chain tells you immediately why it happens, and why the fixes in AI 04, such as different activation functions and skip connections, work.

In the exercise, you will compute gradients by hand for two more small models and confirm each one with autograd.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a number line from zero to one, with impossible at zero, certain at one and a coin toss at one half.*

We now begin the probability part of the module. Probability is how AI systems express uncertainty, and reading those numbers correctly is essential. In this lesson you learn the basic rules and a technique that will rescue you whenever the mathematics gets difficult: simulation.

Probability measures how likely an event is, on a scale from zero to one. Zero means impossible. One means certain. A fair coin landing heads has a probability of one half.

*On screen: a die with its six faces listed as the sample space, and the event "an even number" highlighted.*

A few words to know. The sample space is the set of all possible outcomes. For a six-sided die, it is the numbers one to six. An event is any set of outcomes you care about. Rolling an even number is an event made of the outcomes two, four and six. If every outcome is equally likely, the probability of an event is the number of outcomes in it divided by the total. So the probability of an even number is three sixths, a half.

*On screen: two non-overlapping circles labelled A and B, with their probabilities added.*

Now the two most important rules.

The addition rule. For events that cannot happen together, the probability that one or the other happens is the sum of their probabilities. The probability of rolling a one or a two is one sixth plus one sixth, one third.

If the events can happen together, you must subtract the overlap, so you do not count it twice. But the simple version covers many cases.

*On screen: two coin tosses shown as a tree, with the four outcomes and the probability of two heads.*

The multiplication rule. For independent events, meaning one does not affect the other, the probability that both happen is the product of their probabilities. The probability of two heads in two tosses is a half times a half, a quarter.

Be careful with the word independent. Many events in the real world are not independent. If a customer complained last month, the probability that they complain this month is probably higher. Multiplying probabilities as if events were independent, when they are not, is a common and serious mistake.

*On screen: a fraud model output reading 0.92, with a crowd of a hundred similar transactions, ninety-two of them marked fraud.*

Many AI outputs are probabilities, and you need to read them correctly.

Suppose a fraud model says a transaction has a probability of 0.92 of being fraudulent. Does that mean it is fraudulent? No. It means that among many transactions that look like this one, about ninety-two per cent would turn out to be fraud. This particular one might well be in the other eight per cent.

And that interpretation only holds if the model is well calibrated, meaning its probabilities match reality. Many models are not. A model that says 0.92 might, in practice, be right only seventy per cent of the time at that score. You will learn to measure calibration in AI 03.

*On screen: the phrase "When the mathematics gets hard, simulate."*

Now the technique. When the mathematics gets hard, simulate.

Instead of working out a probability with formulas, write code that runs the experiment many thousands of times and counts how often the event happens. With enough repetitions, the proportion gets very close to the true probability. This is called Monte Carlo simulation.

*On screen: the demonstration code, simulating dice rolls and the birthday problem with NumPy.*

In the demonstration, we start with something we already know. We simulate a hundred thousand rolls of a die with NumPy's random number generator and count how many are even. The answer is very close to a half. That confirms the simulation works.

Then we try something less obvious: the birthday problem. In a group of twenty-three people, what is the probability that at least two share a birthday? Most people guess something small. We simulate it: generate twenty-three random birthdays, check for a match, and repeat a hundred thousand times. The answer is just over a half. That surprises almost everyone.

The formula for the birthday problem exists, but it is easy to get wrong. The simulation takes five lines and is easy to check.

*On screen: a formula answer and a simulated answer side by side, agreeing to two decimal places.*

This is the habit I want you to build. Whenever you work out a probability by reasoning, check it with a quick simulation. If the two agree, you can be confident. If they disagree, one of them has a mistake, and finding it will teach you something.

Simulation is also how engineers answer questions that have no neat formula at all, such as how likely a system is to exceed its budget given random traffic. You will use it again in the statistics lessons, where the bootstrap is a kind of simulation.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a population of 100,000 transactions shown as small dots, with 100 of them coloured as fraud.*

This lesson covers conditional probability and Bayes' theorem. The ideas are simple, but they lead to one of the most important and most frequently misunderstood results in applied AI. Understanding it will change how you set thresholds, staff review teams and explain alerts to users.

Conditional probability is the probability of an event given that another event has occurred. We write it as P of A given B. For example, the probability that a transaction is fraudulent, given that the model flagged it.

You compute it by restricting your attention to the cases where B happened, and asking what fraction of those also have A. The probability of A given B equals the probability of A and B together, divided by the probability of B.

*On screen: two arrows pointing in opposite directions between "flagged" and "fraud", labelled "not the same thing".*

Here is the trap. P of A given B is not the same as P of B given A. The probability that a fraud model flags a fraudulent transaction is not the same as the probability that a flagged transaction is fraudulent. People confuse these constantly, including in courtrooms, medical clinics and boardrooms.

Bayes' theorem connects the two. It says the probability of A given B equals the probability of B given A, times the probability of A, divided by the probability of B. It lets us reverse a conditional.

*On screen: the fraud scenario numbers: fraud in 1 in 1,000 transactions, detector catches 99 per cent of fraud and flags 2 per cent of legitimate transactions.*

Let us work through an example slowly, because the result surprises almost everyone.

Fraud occurs in one in a thousand transactions. A detector catches ninety-nine per cent of fraud. That sounds excellent. It also flags two per cent of legitimate transactions by mistake. That sounds small.

Question: if a transaction is flagged, what is the probability that it really is fraud?

Most people guess something like ninety per cent. Let us count instead of guessing.

*On screen: 100,000 transactions dividing into 100 fraudulent and 99,900 legitimate, then each group dividing into flagged and not flagged.*

Imagine a hundred thousand transactions. One in a thousand is fraud, so one hundred are fraudulent and ninety-nine thousand nine hundred are legitimate.

Of the hundred fraudulent transactions, the detector catches ninety-nine per cent: ninety-nine flagged.

Of the ninety-nine thousand nine hundred legitimate ones, it wrongly flags two per cent: about one thousand nine hundred and ninety-eight.

So in total, roughly two thousand and ninety-seven transactions are flagged. Only ninety-nine of them are fraud. Ninety-nine divided by two thousand and ninety-seven is about 0.047. Under five per cent.

Most alarms are false. Not because the detector is bad, but because legitimate transactions vastly outnumber fraudulent ones. Two per cent of a very large number is far bigger than ninety-nine per cent of a small one.

*On screen: the words "base rate" circled on the diagram.*

That one in a thousand figure is called the base rate. Ignoring it is called the base rate fallacy, and it is one of the most common and costly mistakes in applied AI.

Think about what it means in practice. If you deploy this detector and send every flagged transaction to a human reviewer, they will spend about nineteen out of every twenty reviews on legitimate customers. If you automatically block flagged transactions, you will block twenty innocent customers for every fraudster you catch. If you tell a customer "our system is ninety-nine per cent accurate and it flagged you", you are misleading them.

*On screen: a threshold slider on a model score, with the flagged group shrinking and its fraud share rising as the threshold increases.*

What can you do about it? You can raise the threshold, so fewer transactions are flagged and a higher share of flagged ones are fraud, accepting that you will miss some fraud. You can add a second step, such as a quick automatic check or a text message to the customer, before a human reviews. You can size the review team for the real volume of flags. And you can explain alerts honestly: "this transaction looks unusual and needs a quick check", not "this is fraud".

*On screen: the demonstration code, calculating the result with Bayes' theorem and then confirming it with a simulation of a million transactions.*

In the demonstration, we first compute the answer with Bayes' theorem in three lines of Python. Then, following the habit from the last lesson, we simulate a million transactions with these rates and count. Both give just under five per cent.

Then we change the base rate. If fraud were one in fifty instead of one in a thousand, the share of flagged transactions that are fraud rises to about half. Same detector, very different meaning. The performance of a classifier always depends on the population it is used on.

In the exercise, you will apply the same reasoning to a medical screening test and to a spam filter, and write a short explanation for a non-technical manager of what a positive result actually means.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: four small charts: two bars for Bernoulli, a lumpy histogram for binomial, a bell curve for normal and a flat line for uniform.*

A probability distribution describes how likely each possible outcome is. In this lesson you meet four distributions that appear constantly in AI work, learn two numbers that summarise any distribution and see how a language model turns raw scores into probabilities with a function called softmax.

*On screen: a single ad impression with two outcomes, click with probability 0.03 and no click with probability 0.97.*

Start with the simplest. A Bernoulli distribution has exactly two outcomes, usually called success and failure, with a fixed probability of success. Did the user click the ad or not? Was the email spam or not? Did the model's answer pass the check or not? Each of these is a Bernoulli trial.

*On screen: a histogram of the number of clicks out of 1,000 impressions, peaking around 30.*

A binomial distribution counts the number of successes in a fixed number of independent Bernoulli trials. If the click probability is three per cent and you show the ad a thousand times, the number of clicks follows a binomial distribution. You will usually get around thirty, but sometimes twenty-two and sometimes thirty-nine.

This matters directly for evaluation. When you run a model on forty test examples and count how many are correct, that count behaves like a binomial. The variation you see between runs is not mysterious. It is what binomial counts do.

*On screen: a bell curve with the mean in the centre and one and two standard deviations marked on each side.*

The normal distribution is the familiar bell curve. It is symmetrical around its centre, with most values close to the middle and fewer and fewer further out. Many measurements are roughly normal, such as heights or measurement errors. And, importantly, averages of many random values tend to be normal, even when the individual values are not. That fact, called the central limit theorem, is why the normal distribution appears in so many statistical methods.

*On screen: a flat horizontal line from zero to one, with every value equally likely.*

The uniform distribution gives every outcome in a range the same probability. A random number between zero and one, from a well-made random number generator, is uniform. It is the building block of simulations: you generate uniform numbers and transform them into whatever you need.

*On screen: the expected value of a die calculated as the average of one to six, giving 3.5.*

Now two numbers that summarise any distribution.

The expected value is the long-run average outcome: what you would get, on average, if you repeated the experiment many times. For a fair die, it is three and a half. You can never roll three and a half, but over many rolls, the average approaches it.

Expected value is extremely useful for decisions. If a support automation saves ten minutes when it works, which it does eighty per cent of the time, and costs five minutes of cleanup when it fails, the expected saving per ticket is eight minus one, seven minutes.

Variance measures spread: how far outcomes typically fall from the expected value. Its square root, the standard deviation, is in the same units as the data, so it is easier to interpret. Two systems can have the same average response time and very different standard deviations. The one with the larger spread will frustrate users more, because it is unpredictable.

*On screen: three raw scores, 2.0, 1.0 and 0.1, passing through softmax to become 0.66, 0.24 and 0.10.*

Finally, softmax. Classifiers and language models do not output probabilities directly. Their last layer produces raw scores called logits, which can be any number, positive or negative, and do not add up to anything in particular.

The softmax function converts logits into a probability distribution. It takes e to the power of each score, which makes every value positive, then divides each by the total, which makes them sum to one. Larger scores get larger probabilities, and the differences are exaggerated: a score that is a little higher gets a noticeably larger share.

So scores of two, one and zero point one become probabilities of about 0.66, 0.24 and 0.10.

*On screen: a language model's distribution over possible next tokens, with one token being sampled.*

This is exactly what happens inside a language model at every step. The model produces a logit for every token in its vocabulary, softmax turns them into a probability distribution, and the next token is chosen from that distribution. Sometimes the most likely token is chosen, and sometimes a less likely one is sampled, which is part of why the same prompt can give different answers.

*On screen: the demonstration code, sampling from each distribution with NumPy and plotting histograms, then implementing softmax.*

In the demonstration, we draw thousands of samples from each of the four distributions with NumPy and plot their histograms, so you can see their shapes. We compute the mean and standard deviation of the samples and compare them with the theoretical values. Then we implement softmax in two lines.

There is one practical detail. If the logits are large, e to their power can overflow to infinity. The standard trick is to subtract the largest logit from all of them first. This does not change the result, because softmax only depends on differences between scores, but it keeps the numbers safe. Every library does this, and so should you.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a list of ten customer spend values, nine of them under R2,000 and one of R45,000.*

Descriptive statistics summarise data with a few numbers. They are the first thing you compute about any dataset and the first thing you report about any system's performance. In this lesson you learn which summaries to use, and when the familiar average will mislead you.

*On screen: the mean, median and mode marked on a number line for a small set of values.*

Three measures describe the centre of the data.

The mean is the average: add all the values and divide by how many there are.

The median is the middle value when the data is sorted. Half the values are below it and half are above.

The mode is the most common value. It is mostly useful for categories, such as the most common product category in a set of orders.

*On screen: the same customer spend values, with the mean pulled far to the right by the one large value and the median sitting among the typical values.*

For symmetrical data, the mean and median are close together. But much real data is skewed. Look at these ten customers. Nine spent under two thousand rand. One spent forty-five thousand. The mean is pulled up to around six thousand rand, a figure that describes none of the customers. The median, around fifteen hundred, describes the typical customer far better.

Customer spend, salaries, house prices, file sizes and response times are all usually skewed. For data like this, prefer the median, or percentiles.

*On screen: a histogram of API response times, with the median, 95th percentile and 99th percentile marked.*

A percentile tells you the value below which a given percentage of the data falls. The 50th percentile is the median. The 95th percentile is the value that 95 per cent of the data falls below.

This is why latency targets for software are almost always stated as percentiles. Suppose your AI assistant has a median response time of one second, but a 95th percentile of eight seconds. One user in twenty waits eight seconds or more. The average might look fine, but those users are having a bad experience, and they are the ones who complain. A target such as "95th percentile under three seconds" captures that. You will set targets like this in AI 09.

*On screen: a box plot showing the quartiles, the interquartile range and two points beyond the whiskers marked as possible outliers.*

Now spread. You met variance and standard deviation in the last lesson. Like the mean, they are sensitive to extreme values.

A more robust measure is the interquartile range. The first quartile is the 25th percentile. The third quartile is the 75th percentile. The interquartile range is the distance between them: the spread of the middle half of the data. Extreme values do not affect it.

The interquartile range also gives a common rule for flagging possible outliers. Values more than one and a half interquartile ranges below the first quartile, or above the third quartile, are flagged. This is a rule of thumb, not a law. A flagged value should be investigated, not automatically deleted. It might be an error, or it might be your most important customer.

*On screen: four very different scatter plots that all share the same mean, standard deviation and correlation.*

Here is the most important lesson of the session: always look at the distribution, not only the summary.

These four datasets are a famous example. They have almost identical means, standard deviations and correlations. One is a neat straight line with noise. One is a curve. One is a perfect line with a single outlier. One is a vertical stack of points with one far away. The summary numbers are the same. The data could hardly be more different.

Summary statistics compress the data, and compression loses information. A histogram or a scatter plot takes seconds to draw and protects you from drawing confident conclusions from numbers that hide the real story.

*On screen: the demonstration code computing mean, median, percentiles and the interquartile range for response times, and flagging outliers.*

In the demonstration, we load a set of response times from a model API. We compute the mean, the median and the 95th and 99th percentiles with NumPy. The mean is noticeably higher than the median, which tells us the data is skewed. We plot a histogram, and there is the long tail.

Then we compute the quartiles, the interquartile range and the outlier limits, and print the flagged values. Most are slow responses during a period when the provider was busy. That is a real finding, and it came from looking.

In the exercise, you will produce a short summary of a sales dataset: the right measure of centre, the right measure of spread, a chart and a list of flagged values with a sentence on each explaining what you think it is.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a large jar of marbles labelled population, with a small handful scooped out labelled sample.*

We rarely measure everything. We measure a sample and use it to estimate what is true for the whole population. In this lesson you learn why samples vary, how to express that uncertainty with a confidence interval and how to compute one for almost any metric using the bootstrap.

*On screen: a model's true accuracy on all possible inputs, shown as an unknown number, with a test set of 40 examples taken from it.*

Think about evaluating a model. What you really want to know is how accurate it is on all the inputs it will ever see in production. That is the population. You cannot measure it. Instead, you measure accuracy on a test set, perhaps forty examples. That is a sample.

The accuracy on your forty examples is an estimate. It is not the true value.

*On screen: twenty different test sets of 40 examples each, with their accuracy scores scattered between 75 and 95 per cent.*

Here is the problem. Different samples give different results. If the model's true accuracy is 85 per cent and you draw twenty different test sets of forty examples, you will not get 85 per cent twenty times. You will get 80, 88, 78, 90, 85, 93 and so on. This variation is called sampling error. It is not a mistake. It is simply what happens when you measure a sample.

With only forty examples, an accuracy of 85 per cent could easily be 75 or 95 per cent on a fresh set. Each example is worth two and a half percentage points. One or two lucky or unlucky examples move the score a lot.

That has a serious consequence. If you compare two prompts on forty examples and one scores 85 and the other 80, you have not shown that one is better. The difference could easily be sampling error.

*On screen: a number line with a point at 85 per cent and an interval from 73 to 94 per cent drawn around it.*

A confidence interval expresses this uncertainty. Instead of reporting a single number, you report a range.

The precise meaning is a little subtle, so listen carefully. A 95 per cent confidence interval is produced by a method that, if you repeated the whole experiment many times, would capture the true value in about 95 per cent of those repetitions. In practice, you can read it as the range of values that are reasonably consistent with your data.

The wider the interval, the less you know. More data gives narrower intervals.

*On screen: a list of 40 results, ones and zeros, being resampled with replacement into a new list of 40, with some examples appearing twice and others missing.*

So how do you compute one? There are formulas for simple cases, but there is a method that works for almost any metric, and it is easy to understand. It is called the bootstrap.

Take your forty results. Each is a one for correct or a zero for incorrect. Now create a new list of forty by picking from the originals at random, with replacement. With replacement means each pick can choose any of the forty, including ones already chosen. So some examples appear twice or three times, and some do not appear at all.

Compute the accuracy of this resampled list. Write it down. Now do it again, thousands of times. You now have thousands of accuracy values. They show how much the metric varies when the data varies.

Sort them, and take the 2.5th and 97.5th percentiles. That is your 95 per cent confidence interval.

*On screen: the bootstrap demonstration code and the histogram of resampled accuracies with the interval marked.*

In the demonstration, we have forty evaluation results with thirty-four correct, which is 85 per cent. We write the bootstrap in a few lines of NumPy: ten thousand resamples, compute the mean of each, take the percentiles. The interval comes out at roughly 73 to 95 per cent.

We plot the resampled accuracies as a histogram, and you can see the spread directly. Then we repeat with four hundred results at the same accuracy. The interval shrinks to roughly 81 to 88 per cent. Ten times the data, a much narrower interval.

The beauty of the bootstrap is that it works the same way for any metric: precision, average score from a grader, median latency, anything you can compute from a list of results.

*On screen: two report lines side by side: "85% accuracy" and "85% accuracy, 95% interval 73% to 94%, on 40 examples".*

Now the professional standard. Report evaluation scores with intervals.

"85 per cent accuracy" alone is not honest, because it hides how little you know. "85 per cent accuracy, 95 per cent interval 73 to 94 per cent, on 40 examples" is honest. It tells the reader both the estimate and how much to trust it. It also tells them, without you saying it, that if they need a precise answer, they need more test examples.

From now on, every evaluation result you report in this programme should come with an interval and the number of examples. In AI 09 you will extend the bootstrap to compare two systems directly, and decide whether one is really better than the other.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: users being randomly split into two groups, A seeing the current recommendation model and B seeing a new one.*

How do you know whether a change to your product actually made things better? You run an experiment. In this lesson you learn how A/B tests work, what a p-value really means and the mistakes that make so many experiments misleading.

An A/B test compares two versions by randomly assigning users to each. Group A sees the current version, for example the current product recommendation model. Group B sees the new one. You measure a chosen metric, such as the percentage of users who buy something, and compare the groups.

Random assignment is the key ingredient. Because users are assigned at random, the two groups are alike on average in every way, including ways you never thought to measure. So if there is a difference in outcomes, it is caused by the change you made, or by chance. The statistics tell you how plausible chance is.

*On screen: the null hypothesis written as "there is no real difference between A and B".*

We start with a null hypothesis. The null hypothesis says there is no real difference between the versions: any difference we see is just random variation.

*On screen: a distribution of differences you would expect by chance, with the observed difference marked far out in the tail.*

The p-value is the probability of seeing a difference at least as large as the one you observed, if the null hypothesis were true. In plain words: if the new model were really no better, how surprising would this result be?

A small p-value means the result would be surprising under the null hypothesis. A common convention treats a p-value below 0.05 as statistically significant, meaning the difference is unlikely to be chance alone.

*On screen: three statements with red crosses: "the probability B is better", "the probability the result is a fluke", "the size of the improvement".*

Now, what the p-value is not, because this is where most mistakes happen.

A p-value is not the probability that the new version is better. It is a statement about the data, assuming no difference, not a statement about the hypothesis.

And statistical significance is not the same as business importance. With enough users, a tiny improvement, say a conversion rate going from 3.00 to 3.02 per cent, can be statistically significant. That only means it is probably real. It does not mean it is worth the cost of running a more expensive model. Always report the size of the effect, with a confidence interval, alongside the p-value.

*On screen: a planning card with three fields: metric, minimum effect worth detecting and sample size per group.*

Good tests are planned before they start. Decide three things in advance.

The metric. Exactly what will you measure? Choose one primary metric, so you are not tempted to pick whichever one looks best afterwards.

The minimum effect worth detecting. What is the smallest improvement that would matter to the business? If an improvement of less than half a percentage point would not justify the change, say so.

The sample size. Smaller effects need more users to detect. A sample size calculation tells you how many users each group needs so that, if the effect is real and at least your minimum size, the test has a good chance of detecting it. That chance is called power, and eighty per cent is a common target.

*On screen: a line chart of a p-value moving up and down day by day, dipping below 0.05 on day four and rising again later.*

Now the most common mistake: peeking. Suppose you check the results every day and stop the test as soon as the p-value dips below 0.05.

Look at this chart. Even when there is no real difference, the p-value wanders up and down as data arrives. If you check every day, you give chance many opportunities to produce a low value. Stopping at the first dip greatly increases the chance of declaring a winner that is not real. This is why you decide the sample size first and analyse once at the end, or use methods specifically designed for continuous monitoring.

Other common mistakes are testing many metrics and reporting only the one that turned out significant, and stopping early because the result "looks obvious".

*On screen: the demonstration code, simulating an A/B test with no real difference many times and counting false positives with and without peeking.*

In the demonstration, we use simulation to see these ideas directly. First we simulate an A/B test with a real difference and compute the p-value with a standard test from scipy. Then we simulate a thousand tests where there is no difference at all, and count how many give a p-value below 0.05. About five per cent, as expected.

Then we simulate the same thousand tests with daily peeking and early stopping. The false positive rate jumps far above five per cent. Seeing that number is the best way to remember never to peek.

Finally, we use a sample size function to see how many users we need to detect a lift from 3 per cent to 3.5 per cent. The answer is large, and that is useful information too: small improvements need big experiments.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a scatter plot of ice cream sales against drowning incidents, showing a clear upward trend.*

This lesson is about one of the most important ideas in data work: the difference between correlation and causation. Machine learning models are built on correlations, so understanding what correlations can and cannot tell you is essential to building systems that are fair and reliable.

*On screen: three scatter plots with correlations of about plus 0.9, zero and minus 0.8.*

Correlation measures how strongly two variables move together. The most common measure, Pearson's correlation coefficient, ranges from minus one to one.

A correlation close to one means that when one variable is high, the other tends to be high too. Close to minus one means that when one is high, the other tends to be low. Close to zero means there is no linear relationship.

*On screen: a scatter plot of points forming a perfect U shape, with a correlation of zero printed above it.*

Notice the word linear. Correlation only captures straight-line relationships. Look at this U shape. The two variables are clearly, strongly related. When x is far from zero in either direction, y is high. But the correlation is zero, because the relationship is not a straight line. This is another reason, as in the last lesson on statistics, to always plot the data.

*On screen: the ice cream and drowning chart again, with a sun icon appearing above both variables and arrows from the sun to each.*

Now the central point. Correlation does not prove causation.

Ice cream sales and drowning incidents are strongly correlated. On days when more ice cream is sold, more people drown. Does ice cream cause drowning? Of course not. Hot weather drives both. On hot days, more people buy ice cream, and more people swim.

Hot weather here is a confounding variable: a third factor that influences both of the things you are measuring, creating a correlation between them even though neither causes the other.

*On screen: a loan model diagram with postcode feeding into a default prediction, and hidden arrows from income and other characteristics into postcode.*

Why does this matter for AI? Because machine learning models learn correlations. They do not know about causes. They find whatever patterns in the data help them predict the label.

Consider a model that predicts loan default. It finds that postcode is a strong predictor. Postcode itself does not cause anyone to default. It is correlated with income, with employment and, in a country with South Africa's history, with race. The model may be using postcode as a proxy for those things.

The predictions may be accurate on historical data, and still be unfair, because they effectively penalise people for where they live, which can reproduce historical discrimination. They may also be unstable. If circumstances change, for example a new employer opens in an area, the correlation the model relied on may no longer hold, and its predictions quietly get worse.

This is why removing a sensitive attribute from the features is not enough to make a model fair. Other features can act as proxies for it. You will learn to test for this directly in AI 09.

*On screen: two randomly assigned groups, with the confounders shown evenly spread between them.*

So how do we establish causation? The most reliable way is a randomised experiment, such as the A/B test from the last lesson.

When you assign people to groups at random, every confounder, measured or not, is balanced between the groups on average. Hot weather affects both groups equally. Income is spread equally. So if the outcomes differ, the only systematic difference left is the thing you changed. That is why randomised experiments are the standard for causal claims, in medicine and in product development.

When an experiment is not possible, there are other methods for estimating causal effects from observational data, but they rely on assumptions that need careful thought, and they are beyond this module. The practical rule for now: be very cautious about causal language when you only have correlations.

*On screen: the demonstration code generating synthetic data in which temperature drives both ice cream sales and swimming incidents.*

In the demonstration, we generate synthetic data in which daily temperature drives both ice cream sales and swimming incidents, with no direct link between them. We compute the correlation between sales and incidents: it is strong.

Then we look within narrow temperature bands, comparing only days of similar temperature. Within each band, the correlation almost disappears. Controlling for the confounder removed the apparent relationship. That is exactly what you would expect if temperature were the real cause.

In the exercise, you will be given five correlations reported in news articles and business reports, and for each, suggest at least one possible confounder and an experiment that could test the causal claim.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a scatter plot of house floor area against price, with a straight line fitted through the points.*

In this lesson you put together everything from the module so far and build linear regression from first principles. You will express it with matrices, define its loss, derive its gradient, train it with gradient descent and check your result against scikit-learn.

Linear regression predicts a number as a weighted sum of features plus a bias. For one house, the prediction might be: some weight times floor area, plus another weight times the number of bedrooms, plus a bias.

*On screen: the matrix X of houses and features, multiplied by the weight vector w, plus b, giving a vector of predictions.*

With matrices, we can write predictions for every house at once. Let X be the matrix of features, with one row per house and one column per feature. Let w be the vector of weights, with one weight per feature. Then the predictions are X times w plus b.

Check the shapes, as you learned in lesson 4. If there are 200 houses and 3 features, X is 200 by 3 and w has 3 components. X times w gives 200 predictions, one per house. Adding b, a single number, is broadcast to all of them.

*On screen: the vertical gaps between each data point and the fitted line, each gap squared and then averaged.*

Next, the loss. We measure error with mean squared error: for each house, take the difference between the prediction and the true price, square it, and take the average over all houses.

Why square? Two reasons. Squaring makes every error positive, so errors in opposite directions do not cancel out. And it penalises large errors heavily. An error of ten counts as a hundred, while an error of two counts as only four. It also makes the loss a smooth bowl shape, which is ideal for gradient descent.

*On screen: the gradient formula, two over n times X transposed times the errors.*

Now the gradient. Using the chain rule from lesson 8, the gradient of the mean squared error with respect to the weights is two over n, times X transposed, times the vector of errors, where the errors are the predictions minus the true values. The gradient with respect to the bias is two times the mean of the errors.

Look at the shapes again. X transposed is 3 by 200. The errors vector has 200 components. Their product has 3 components, one for each weight. That is exactly what we need: one partial derivative per weight. When shapes line up like this, it is a good sign the formula is right.

*On screen: the training loop code, with the loss printed every hundred steps.*

With the gradient, training is exactly the gradient descent from lesson 7. Start with weights of zero. Compute the predictions, the errors and the gradient. Subtract the learning rate times the gradient from the weights and the bias. Repeat.

In the demonstration, we do exactly this on a small housing dataset and print the loss every hundred steps. It falls steadily, then levels off.

*On screen: two loss curves, one creeping slowly with raw features and one dropping quickly with standardised features.*

But there is a problem in the first run. Training is painfully slow, and if we increase the learning rate to speed it up, the loss explodes.

The reason is the scale of the features. Floor area is in square metres, perhaps from 50 to 400. Number of bedrooms is from one to six. The loss surface becomes a long, narrow valley instead of a round bowl. A learning rate small enough to be safe in the steep direction is far too small for the shallow direction.

The fix is standardisation. For each feature, subtract its mean and divide by its standard deviation, so every feature has a mean of zero and a standard deviation of one. Now the features are on comparable scales, the bowl is round, and gradient descent converges quickly with a reasonable learning rate. We run it again, and the loss drops in a fraction of the steps.

Remember to compute the means and standard deviations on the training data only, and use those same values to transform the test data. Otherwise information from the test set leaks into training.

*On screen: our learned weights and scikit-learn's LinearRegression weights printed side by side, matching closely.*

Finally, we check our work. We fit scikit-learn's LinearRegression on the same standardised data and compare its weights with ours. They match to several decimal places. And we add a gradient check, comparing our analytic gradient with the finite difference estimate from lesson 6 at a random point. They agree.

That combination, comparing with a trusted library and checking gradients numerically, is how you test numerical code. You will use both in your module project. In the exercise, you will extend the model to a dataset with five features and report the test set error with a bootstrap confidence interval.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: an S-shaped curve rising from zero to one, labelled sigmoid.*

In the last lesson you built a model that predicts numbers. In this lesson you build one that predicts categories: logistic regression. Despite the name, it is a classification model. It is simple, fast, easy to explain and still widely used in industry, often as the baseline every other model must beat.

*On screen: a weighted sum of features producing a score, which feeds into the sigmoid and comes out as a probability.*

Logistic regression starts exactly like linear regression. It computes a weighted sum of the features plus a bias. The result is a score that can be any number, from large and negative to large and positive.

Then it passes that score through the sigmoid function. The sigmoid squeezes any number into the range zero to one. A large positive score becomes close to one. A large negative score becomes close to zero. A score of zero becomes exactly one half.

We interpret the output as a probability. For example, the probability that a customer will cancel their subscription in the next month.

*On screen: a table of predictions and true labels, with the loss for each: small for confident correct predictions and very large for confident wrong ones.*

What loss should we use? Mean squared error works poorly for probabilities. Instead, we use binary cross-entropy.

For each example, if the true label is one, the loss is minus the log of the predicted probability. If the true label is zero, the loss is minus the log of one minus the predicted probability.

You do not need to memorise that. What you need is its behaviour. If the model predicts 0.9 for something that is true, the loss is small. If it predicts 0.5, the loss is moderate. If it predicts 0.01 for something that is true, the loss is very large. Binary cross-entropy heavily penalises confident wrong predictions. That pushes the model to be cautious when it is unsure and confident only when the evidence supports it.

*On screen: the logistic regression gradient written next to the linear regression gradient, showing the same form.*

Here is a pleasant surprise. When you work through the chain rule, the gradient of binary cross-entropy with respect to the weights has the same simple form as for linear regression: X transposed times the errors, divided by n. The only difference is that the errors are now the predicted probabilities minus the true labels, which are zeros and ones.

That means your training loop from the last lesson needs only two changes: apply the sigmoid to get predictions, and use the new loss for reporting. Everything else stays the same.

*On screen: the demonstration code training logistic regression on a churn dataset and comparing with scikit-learn.*

In the demonstration, we train logistic regression from scratch on a small customer churn dataset with standardised features. We print the loss as it falls, then compare our weights with scikit-learn's LogisticRegression. They are close, with small differences because scikit-learn adds a little regularisation by default, which you will learn about in AI 03.

*On screen: a probability slider from zero to one, with a threshold line and the resulting decisions changing as the threshold moves.*

Now an important practical point. The model outputs a probability. To act on it, you need a decision: contact this customer or not, review this transaction or not. That requires a threshold. Above the threshold, you say yes.

The default threshold is 0.5. It is rarely right for business problems.

*On screen: a cost table: a missed fraud costs R5,000 and a false alarm review costs R50.*

The right threshold depends on the costs of the two kinds of mistakes. Suppose a fraud model is used to send transactions for review. Missing a fraudulent transaction costs on average five thousand rand. Reviewing a legitimate transaction that was wrongly flagged costs about fifty rand of staff time.

Missing fraud is a hundred times more expensive than a false alarm. So you should be willing to review many transactions to catch one more fraud. That means a much lower threshold than 0.5.

In the demonstration, we compute the total cost on the test set for every threshold from 0.01 to 0.99, using these costs, and plot it. The cheapest threshold is far below 0.5. Choosing it saves a substantial amount compared with the default.

And remember the last lesson on Bayes. The threshold you choose determines how many alerts your team receives and what share of them are real. Discuss these numbers with the people who will act on the decisions. In the exercise, you will choose and justify a threshold for a different cost scenario.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: three loss curves side by side: mean squared error, mean absolute error and cross-entropy.*

A loss function defines what "wrong" means for a model. And because training is the process of making the loss as small as possible, the loss you choose shapes what the model learns. In this lesson we compare the common loss functions, look at the single idea most of them come from and connect that idea to how large language models are trained.

*On screen: a set of predictions with one large error, showing its contribution under squared and absolute error.*

For regression, two loss functions are common.

Mean squared error, which you used in lesson 16, suits regression when errors are roughly normal and large errors are genuinely worse. Because errors are squared, one large mistake contributes a great deal. That is good if large mistakes are especially costly. It is bad if your data contains outliers that you cannot remove, because the model will bend over backwards to reduce the error on those few points.

Mean absolute error takes the absolute value of each error instead of squaring it. It is less sensitive to outliers. An error of ten counts as ten, not a hundred. If you are predicting delivery times and a few deliveries were delayed by a strike, mean absolute error will be less distorted by them.

There is a subtle difference in what they produce too. A model trained with mean squared error tends to predict the mean. A model trained with mean absolute error tends to predict the median. Recall from lesson 12 which of those you want for skewed data.

*On screen: cross-entropy for a three-class problem, with the loss coming only from the probability assigned to the correct class.*

For classification, the standard choice is cross-entropy, the generalisation of the binary cross-entropy from the last lesson to many classes. The model outputs a probability for each class through softmax. The loss is minus the log of the probability it gave to the correct class. If the model gave the right answer a probability of 0.9, the loss is small. If it gave it 0.01, the loss is large.

*On screen: a coin flipped ten times giving seven heads, with candidate probabilities of heads on a slider and the likelihood plotted for each.*

Where do these loss functions come from? Many of them come from one idea called maximum likelihood estimation.

Here is the idea in plain terms. Choose the parameters that make the data you actually observed as probable as possible.

Let us take a simple example. You flip a coin ten times and get seven heads. What is your best estimate of the probability of heads? For each possible value, you can compute how likely it is to get exactly this result. If the probability of heads were 0.5, getting seven heads is fairly likely. If it were 0.1, it would be extremely unlikely. If you plot the likelihood for every value, the peak is at 0.7. That is the maximum likelihood estimate, and it matches your intuition.

*On screen: the steps from likelihood to log likelihood to negative log likelihood, ending at cross-entropy.*

For a classifier, the likelihood of the training data is the product of the probabilities the model assigned to the correct labels. Products of many small numbers become extremely small, so we take the log, which turns the product into a sum. And because we prefer to minimise rather than maximise, we put a minus sign in front.

The result, the negative log likelihood, is exactly cross-entropy. So maximising likelihood and minimising cross-entropy are the same thing. Mean squared error can be derived the same way, if you assume the errors follow a normal distribution. These are not arbitrary choices. They follow from what you assume about your data.

*On screen: a sentence from training text, with the model predicting a distribution over the next token at each position, and the loss taken from the probability of the actual next token.*

Now the connection to language models. Large language models are trained with exactly this idea.

Take a sentence from the training text. At every position, the model reads the tokens so far and predicts a probability distribution over the next token. The loss at that position is the cross-entropy: minus the log of the probability it gave to the token that actually came next. The total loss is the average over every position in every document.

That is it. All the knowledge and fluency of a pre-trained language model comes from minimising this one loss over an enormous amount of text. When you hear that a model was "trained to predict the next token", this is precisely what it means. You will see this in more detail in AI 05.

*On screen: the demonstration code, comparing mean squared error and mean absolute error models on data with outliers, then computing cross-entropy for a small next-token example.*

In the demonstration, we fit a simple model twice on data containing a few outliers: once with mean squared error and once with mean absolute error. Plotting both lines shows the squared-error line pulled towards the outliers, while the absolute-error line follows the bulk of the data.

Then we take a tiny vocabulary of five tokens, a set of model scores and the actual next token, and compute the cross-entropy by hand: softmax, take the probability of the correct token, take minus the log. We compare it with PyTorch's built-in cross-entropy function. Same number.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a dataset with fifty columns, shown as a very wide table that runs off the edge of the screen.*

Real datasets often have many features, and embeddings have hundreds or thousands of dimensions. In this lesson you learn why high-dimensional data is difficult and how principal component analysis, PCA, reduces it to a few dimensions while keeping most of the information.

Data with many features creates three problems. It is hard to visualise: we can plot two or three dimensions, not fifty. It is slow to process and store. And it can make models overfit, because with many features and limited examples, a model can find patterns that are really just noise.

Dimensionality reduction finds a smaller set of features that keeps most of the information in the original set.

*On screen: a cloud of points shaped like a tilted ellipse in two dimensions, with a long arrow along its length and a short arrow across it.*

Let us build intuition in two dimensions. Look at this cloud of points. It is shaped like a tilted ellipse: long in one direction and narrow in the other.

The long direction is where most of the variation is. If you had to describe each point with a single number, the best choice would be its position along that long direction. You would lose the small variation across the narrow direction, but you would keep most of what distinguishes one point from another.

*On screen: the points projected onto the long arrow, forming a line of points that preserves their spread.*

That is what PCA does. It finds the directions along which the data varies most. The first principal component is the direction of greatest variance. The second principal component is the direction of next greatest variance, at right angles to the first. And so on, for as many components as there are original features.

To reduce dimensions, you keep only the first few components and project the data onto them. Each data point is now described by a few numbers instead of many.

Under the hood, PCA uses the linear algebra from earlier in the module. It works with the covariance matrix of the data, and the principal components come from that matrix. You do not need to compute this by hand. scikit-learn does it for you.

*On screen: a bar chart of explained variance ratio for each component, with a cumulative line rising towards 100 per cent.*

How do you decide how many components to keep? The explained variance ratio tells you how much of the total variance each component captures.

In this chart, the first component explains sixty per cent of the variance, the second twenty-five per cent and the third ten per cent. Together, the first three explain ninety-five per cent. The remaining forty-seven components share the last five per cent. So you can often work with three components instead of fifty and lose very little information.

There is no fixed rule, but keeping enough components to explain ninety or ninety-five per cent of the variance is a common starting point. Always check that your downstream task, such as a model's accuracy, does not suffer.

One important step: standardise your features before PCA. PCA looks for directions of greatest variance, so a feature measured in large units, such as rand, would dominate one measured in small units, such as years, simply because its numbers are bigger.

*On screen: a two-dimensional scatter of sentence embeddings, coloured by topic, with clear clusters for delivery, refunds and product questions.*

PCA is also a quick way to look at embeddings, and that is how you will use it most often as an AI engineer.

Suppose you have embedded two hundred customer messages with an embedding model, each into a vector of 1,024 numbers. You want to check that the embeddings make sense. Project them to two dimensions with PCA and plot them, coloured by the topic you know each message is about.

If messages about delivery cluster together, refunds cluster together and product questions cluster together, the embeddings are capturing meaning in a useful way. If everything is mixed together, something may be wrong: the wrong model, poorly cleaned text or topics that genuinely overlap.

This is a sanity check, not a proof. Two dimensions cannot show everything that is in 1,024. Points that look close in the plot may be far apart in the full space. But it is a fast way to catch obvious problems.

*On screen: the demonstration code applying PCA to a fifty-feature dataset and to a set of embeddings.*

In the demonstration, we first apply PCA to a synthetic dataset with fifty features, standardise it, fit PCA and plot the explained variance ratio. Most of the variance sits in the first few components.

Then we load a set of precomputed sentence embeddings for short support messages, reduce them to two dimensions and plot them coloured by topic. The clusters are clearly visible.

In the exercise, you will apply PCA to a customer dataset, decide how many components to keep with a short justification and train a logistic regression model on both the original features and the reduced ones, comparing their accuracy with confidence intervals.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the module project title, Mathematics Toolkit, above a folder named mathkit.*

This is the workshop for your module project. You will build a small, tested Python package called mathkit that implements core methods from this module, and then use it to answer a real question with evidence. In this session we go through the brief, the testing practices you need and the analysis, and I show you the starter repository.

*On screen: the mathkit package structure, with modules for vectors, regression, statistics and gradients.*

The package part of the project asks you to implement, from scratch with NumPy, a set of functions you have met in this module. Vector operations such as norm, normalise and cosine similarity. Linear regression and logistic regression trained with gradient descent. Descriptive statistics, including percentiles and outlier detection. And a bootstrap confidence interval.

You may not call scikit-learn or scipy inside these functions. The point is to show that you understand them. But you will use those libraries in your tests, as trusted references.

*On screen: a test using numpy.testing.assert_allclose to compare a from-scratch cosine similarity function with a reference calculation.*

Numerical code needs careful testing, and this project assesses your testing as much as your implementation. There are three main techniques.

First, compare with trusted libraries, using tolerances. Floating point arithmetic is not exact, so you never test that two numbers are exactly equal. You use numpy.testing.assert_allclose, which checks that they are equal within a small tolerance. For example, your linear regression weights should match scikit-learn's to within a small relative tolerance.

Second, test edge cases. What does your normalise function do with a zero vector? What does your percentile function do with an empty array, or an array with one value? What happens if every label in a logistic regression dataset is the same? Decide the correct behaviour for each, whether that is a sensible result or a clear error, and test it.

Third, use gradient checks for every gradient you implement. Compare your analytic gradient with a finite difference estimate at several random points, exactly as you learned in lesson 6.

*On screen: the gradient check test code, with the relative error printed and compared with a small threshold.*

Let me show you the starter repository. Clone it now and follow along.

The package folder contains stub files with function signatures and docstrings. Each docstring says what the function should do, what shapes it accepts and what it should do with edge cases.

The tests folder contains two example tests to get you started. The first compares a from-scratch function with NumPy using assert_allclose. The second is a gradient check: it computes the analytic gradient of the mean squared error loss and compares it with a finite difference estimate, asserting that the relative difference is tiny. Use these as templates for your own tests.

Run the tests with pytest. At the start, most of them fail, because the functions are not implemented. Your job is to make them pass and to add many more.

*On screen: two prompt versions, A and B, with their evaluation results as lists of scores.*

The analysis part of the project asks a practical question. A company runs a support chatbot. The team has written a new prompt and evaluated both the current and the new prompt on the same set of customer questions, with each answer scored by a reviewer. The data is in the repository.

Your task is to decide, using statistics, whether the new prompt is better. That means computing each prompt's score with a bootstrap confidence interval, computing the difference between them with its own interval, considering whether the difference is large enough to matter and writing a clear recommendation.

*On screen: an example report sentence: "The new prompt scored 4.1 against 3.8, a difference of 0.3, with a 95 per cent interval from 0.1 to 0.5, on 120 questions."*

Your report must state the uncertainty in every number you give. A strong report says something like: "The new prompt scored 4.1 on average against 3.8 for the current prompt. The difference was 0.3, with a 95 per cent confidence interval from 0.1 to 0.5, on 120 questions. The improvement is likely to be real, and it was concentrated in refund questions."

And if the interval for the difference includes zero, the honest conclusion is that the data does not show an improvement. Say that clearly. That is a valid and valuable result, and it earns full marks if it is well argued.

*On screen: the rubric headings: correctness, testing, analysis, communication.*

The rubric gives weight to four things: correct implementations, the quality and coverage of your tests, the soundness of your statistical analysis and the clarity of your report. Read it before you start.

Your AI tutor can explain concepts, help you debug a failing test and question your reasoning. It will not write your implementations for you. When you are ready, open the brief and begin with the vector functions, because everything else builds on them.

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
