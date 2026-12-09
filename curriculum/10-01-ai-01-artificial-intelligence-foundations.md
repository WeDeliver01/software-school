# AI 01: Artificial Intelligence Foundations

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Intermediate · 4-5 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Intermediate (entry point of Programme B) |
| Estimated duration | 4-5 weeks, 6-8 hours per week |
| Lessons | 20 |
| Primary language and tools | Python 3.12, Jupyter, NumPy, Pandas, Matplotlib, the Anthropic Python SDK |
| Prerequisites | Programme A, or equivalent Python, Git and command-line skills |
| Module project | AI opportunity assessment and working prototype for a small business |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 01 gives students an accurate mental model of what artificial intelligence is and is not, the vocabulary to discuss it professionally, the Python data tools every later module relies on, and a first working application that calls a large language model. It deliberately balances capability with limitations, ethics and regulation, because an AI engineer's job is to build systems that work reliably and responsibly, not demonstrations that work once.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Explain what AI, machine learning, deep learning and generative AI are, and how they relate.
2. Distinguish rule-based systems, classical machine learning and generative models, and choose the right approach for a problem.
3. Describe supervised, unsupervised and reinforcement learning with examples.
4. Prepare, explore and visualise a dataset using NumPy, Pandas and Matplotlib.
5. Explain at a high level how neural networks and large language models work.
6. Call a large language model through an API safely, with the key kept out of source code.
7. Identify hallucination, bias, privacy and safety risks, and the regulations that apply to AI systems in South Africa and the EU.
8. Evaluate AI outputs against defined criteria rather than impressions.
9. Assess whether a business problem is a good candidate for AI and justify the recommendation.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | What Artificial Intelligence Is | Foundation · 35-45 minutes | `AI_FOUNDATIONS_01` |
| 02 | A Short History of AI | Foundation · 30-40 minutes | `AI_FOUNDATIONS_01` |
| 03 | Types of AI Systems | Foundation · 40-50 minutes | `AI_FOUNDATIONS_02` |
| 04 | How Machines Learn from Data | Foundation · 40-50 minutes | `AI_FOUNDATIONS_03` |
| 05 | Supervised, Unsupervised and Reinforcement Learning | Foundation · 40-50 minutes | `AI_FOUNDATIONS_03` |
| 06 | Data: The Raw Material of AI | Foundation · 40-50 minutes | `AI_DATA_01` |
| 07 | Setting Up a Python Environment for AI | Practical setup · 45-60 minutes | `AI_DATA_01` |
| 08 | NumPy Essentials | Python for AI · 50-60 minutes | `AI_DATA_02` |
| 09 | Pandas for Data Preparation | Python for AI · 60-75 minutes | `AI_DATA_02` |
| 10 | Data Visualisation | Python for AI · 45-60 minutes | `AI_DATA_02` |
| 11 | Neural Networks at a Glance | Concept · 40-50 minutes | `AI_FOUNDATIONS_04` |
| 12 | Generative AI and Large Language Models | Concept · 45-55 minutes | `AI_FOUNDATIONS_04` |
| 13 | Calling an LLM API for the First Time | Practical · 50-60 minutes | `AI_APPLICATIONS_01` |
| 14 | Prompting Fundamentals | Practical · 50-60 minutes | `AI_APPLICATIONS_01` |
| 15 | Limitations: Hallucination, Bias and Uncertainty | Concept · 45-55 minutes | `AI_RESPONSIBLE_01` |
| 16 | Ethics, Privacy and Responsible AI | Concept · 45-55 minutes | `AI_RESPONSIBLE_01` |
| 17 | AI Regulation and Policy | Concept · 40-50 minutes | `AI_RESPONSIBLE_02` |
| 18 | The AI Engineer's Role and Workflow | Professional practice · 35-45 minutes | `AI_ENGINEERING_01` |
| 19 | Evaluating AI Outputs | Practical · 50-60 minutes | `AI_ENGINEERING_01` |
| 20 | Module Project Workshop: AI Opportunity Assessment | Project · 90 minutes plus independent work | `AI_ENGINEERING_01` |

## 4. Detailed instructional design

### Lesson 01: What Artificial Intelligence Is

*Foundation · 35-45 minutes*

#### Learning objectives

Students should be able to:

- Define artificial intelligence in practical terms.
- Distinguish AI, machine learning, deep learning and generative AI.
- Identify AI in everyday products.
- Separate realistic capability from marketing claims.

#### Narration script

Artificial intelligence is a broad term for computer systems that perform tasks we usually associate with human intelligence: recognising images, understanding language, making predictions or generating content.

Most AI you use every day is narrow. A spam filter is very good at one task, deciding whether an email is spam, and nothing else. No current system has general intelligence in the human sense.

Machine learning is the part of AI where systems learn patterns from data instead of following rules a programmer wrote by hand. Deep learning is a part of machine learning that uses large neural networks. Generative AI uses deep learning to produce new content, such as text, images or code.

You can picture these as nested circles: AI on the outside, machine learning inside it, deep learning inside that, and generative AI inside deep learning.

As an AI engineer, you will hear bold claims about what AI can do. Your job is to ask precise questions. What exactly is the input? What exactly is the output? How do we know it is correct? Those three questions separate engineering from marketing.

#### Visual direction

- Nested circles animate in from the outside: AI, machine learning, deep learning, generative AI, each labelled with one product example.
- Everyday montage: spam filter, map route prediction, photo face grouping, a chatbot, each tagged with its input and output.
- A marketing headline ("AI that understands your business") rewritten on screen into a precise input, output and success measure.

#### Demonstration

Walk through four everyday products and identify, for each, the input, the output and the kind of AI involved.

- Email spam filter: input email text and metadata; output spam or not spam; classical machine learning.
- Phone photo search for "beach": input images; output matching photos; deep learning.
- Navigation arrival time: input location, traffic and history; output estimated minutes; machine learning regression.
- Chat assistant: input a text prompt; output generated text; generative AI.

#### Practical exercise

Find three AI features in apps you use. For each, write the input, the output, the type of AI and one way it could be wrong.

#### Knowledge check

1. Which is the broadest category: machine learning, deep learning or artificial intelligence?

2. What is narrow AI?

3. What three questions help separate an AI system's real capability from claims about it?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Artificial intelligence. Machine learning is a subset of AI, and deep learning is a subset of machine learning.
2. A system designed for a specific task, such as filtering spam or recognising faces, that cannot transfer its ability to unrelated tasks.
3. What exactly is the input, what exactly is the output, and how do we know the output is correct?

**Competency:** `AI_FOUNDATIONS_01`

**Evidence:** Student correctly classifies AI products by category and describes each by input, output and failure mode.

### Lesson 02: A Short History of AI

*Foundation · 30-40 minutes*

#### Learning objectives

Students should be able to:

- Describe the main eras of AI research.
- Explain why AI progress accelerated after 2012.
- Explain what AI winters were and what they teach about hype.

#### Narration script

The field of AI was named at a workshop at Dartmouth College in 1956. Early researchers were optimistic that human-level intelligence was a few decades away.

Early systems used symbolic reasoning: humans wrote rules, and the computer applied them. In the 1980s, expert systems captured specialist knowledge as thousands of if-then rules. They worked in narrow domains but were expensive to build and broke when they met situations their rules did not cover.

Twice, expectations ran far ahead of results, and funding collapsed. These periods are called AI winters.

Progress accelerated after 2012, when a deep neural network won an image recognition competition by a large margin. Three things had come together: large labelled datasets, powerful graphics processors and better training techniques.

In 2017, researchers introduced the transformer architecture. It made it practical to train very large language models, which led to the generative AI tools of today.

The lesson for engineers is that capability is real, but so is hype. Judge systems by evidence.

#### Visual direction

- Horizontal timeline from 1956 to today with eras coloured: symbolic AI, expert systems, AI winters shaded, machine learning, deep learning, transformers.
- Three converging arrows labelled data, compute and algorithms meeting at 2012.
- An expert system rule list growing longer until it collapses under an unexpected case.

#### Demonstration

Show a tiny rule-based "expert system" in Python for a loan decision, then feed it a case the rules do not cover to show brittleness.

```python
def loan_decision(income, debt, years_employed):
    if income > 30000 and debt < 5000:
        return "approve"
    if years_employed < 1:
        return "decline"
    return "refer to human"

print(loan_decision(45000, 2000, 3))   # approve
print(loan_decision(45000, 2000, 0))   # approve, but the rule order hides the employment rule
```

#### Practical exercise

Write a one-page timeline of five milestones in AI. For each, give the year, what changed and whether expectations at the time were met.

#### Knowledge check

1. What were the AI winters?

2. Which three factors made deep learning practical after 2012?

3. Why did expert systems struggle in practice?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Periods, notably in the 1970s and late 1980s, when expectations were not met and funding and interest in AI research dropped sharply.
2. Large labelled datasets, powerful GPUs and improved training techniques.
3. Every rule had to be written by hand, they were costly to maintain and they failed on situations the rules did not anticipate.

**Competency:** `AI_FOUNDATIONS_01`

**Evidence:** Student places key milestones in order and explains why progress accelerated.

### Lesson 03: Types of AI Systems

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Compare rule-based, predictive and generative systems.
- Match a business problem to an appropriate approach.
- Recognise when AI is not needed at all.

#### Narration script

Not every problem needs machine learning, and not every AI problem needs a large language model.

Rule-based systems are best when the rules are known, stable and must be followed exactly. VAT calculation is a rule. You should never let a model guess it.

Predictive machine learning is best when there is historical data and a pattern too complex to write by hand, such as predicting which customers are likely to cancel.

Generative AI is best when the output is open-ended content: drafting an email, summarising a document or answering a question in natural language.

A good engineer often combines them. A support system might use rules to route urgent tickets, a classifier to tag topics and a language model to draft replies, with a human approving each reply.

Choosing the simplest approach that meets the need saves cost, improves reliability and makes the system easier to explain.

#### Visual direction

- Three-column comparison card: rule-based, predictive ML, generative AI, each with best use, data needed, explainability and cost.
- Decision tree for choosing an approach, starting with "Are the rules known and stable?".
- A support ticket flowing through rules, a classifier and an LLM draft, then a human approval step.

#### Demonstration

Work through five problems as a class and choose an approach for each: calculating payroll tax, detecting fraudulent card transactions, summarising meeting notes, routing emails marked urgent, forecasting next month's stock needs.

#### Practical exercise

For a business you know, list three problems and recommend rule-based logic, predictive ML, generative AI or no AI for each, with a two-sentence justification.

#### Knowledge check

1. Why should VAT be calculated with rules rather than a language model?

2. Which approach suits predicting customer churn from past behaviour?

3. Give one advantage of choosing the simplest approach that works.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The rule is exact and known. A model may produce a plausible but wrong figure, and the calculation must be correct and auditable every time.
2. Predictive machine learning, specifically supervised classification trained on historical customer data.
3. Lower cost, higher reliability or easier explanation and testing. Any one is acceptable.

**Competency:** `AI_FOUNDATIONS_02`

**Evidence:** Student matches problems to approaches and justifies each choice.

### Lesson 04: How Machines Learn from Data

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain features, labels, training and prediction.
- Explain why data is split into training and test sets.
- Describe overfitting in plain language.

#### Narration script

Machine learning finds a relationship between inputs and outputs from examples.

The inputs are called features. For house prices, features might be floor area, number of bedrooms and suburb. The output we want to predict is called the label, here the price.

During training, the algorithm adjusts a model so that its predictions on the training examples are as close as possible to the real labels. Once trained, the model makes predictions for new examples it has never seen.

We always keep some data aside as a test set. If we only measured performance on the data the model learned from, we would be marking a student's exam using the questions they had memorised.

A model that memorises the training data instead of learning the general pattern is overfitting. It looks excellent in training and performs poorly on new data. Detecting and preventing overfitting is a core skill you will develop in AI 03.

#### Visual direction

- Scatter plot of floor area against price with a line fitting itself step by step as training proceeds.
- Dataset table split visually into an 80% training block and a 20% test block.
- Two fitted curves: a sensible line and a wildly wiggling curve through every point, labelled overfitting.

#### Demonstration

Train a simple linear regression with scikit-learn and compare training and test scores.

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)
area = rng.uniform(40, 250, 200).reshape(-1, 1)
price = 9000 * area.ravel() + rng.normal(0, 150000, 200)

X_train, X_test, y_train, y_test = train_test_split(area, price, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

print("Train R2:", round(model.score(X_train, y_train), 3))
print("Test R2:", round(model.score(X_test, y_test), 3))
print("Predicted price for 120 m2:", round(model.predict([[120]])[0]))
```

#### Practical exercise

Change the code to use test_size=0.5 and then 0.1. Record the train and test scores and explain what you observe.

#### Knowledge check

1. In a model that predicts house prices, what is the label?

2. Why must a model be evaluated on data it was not trained on?

3. What is overfitting?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The house price.
2. Performance on training data shows memorisation, not the ability to generalise to new cases, which is what matters in use.
3. When a model learns noise and specific details of the training data, so it performs well in training but poorly on new data.

**Competency:** `AI_FOUNDATIONS_03`

**Evidence:** Student trains a model, reports train and test performance and explains the difference.

### Lesson 05: Supervised, Unsupervised and Reinforcement Learning

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Distinguish the three main learning paradigms.
- Distinguish classification from regression.
- Give a business example of each paradigm.

#### Narration script

Machine learning methods fall into three broad families.

Supervised learning uses labelled examples. If the label is a category, such as spam or not spam, the task is classification. If the label is a number, such as a price, the task is regression.

Unsupervised learning has no labels. The algorithm looks for structure on its own, for example grouping customers with similar buying habits. This is called clustering.

Reinforcement learning trains an agent by trial and error. The agent takes actions, receives rewards or penalties and learns a strategy that earns the most reward over time. It is used in robotics and games, and it is also part of how language models are tuned to follow instructions helpfully.

In most business applications you will build, supervised learning is the starting point, and large language models add a fourth, practical category: using a pre-trained model for a task through instructions, with little or no training of your own.

#### Visual direction

- Three panels: labelled examples with answers, unlabelled points forming clusters, an agent in a maze collecting rewards.
- Classification versus regression shown as a sorting machine output (categories) beside a dial output (a number).
- Customer dots grouping into three coloured clusters as k-means runs.

#### Demonstration

Run k-means clustering on a small customer dataset of annual spend and visit frequency and plot the resulting groups.

```python
import numpy as np
from sklearn.cluster import KMeans

customers = np.array([[200, 2], [250, 3], [5000, 40], [5200, 38], [1500, 12], [1400, 15]])
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(customers)
print(km.labels_)
```

#### Practical exercise

Classify ten given scenarios as classification, regression, clustering or reinforcement learning.

#### Knowledge check

1. Predicting tomorrow's sales in rands is which kind of task?

2. What distinguishes unsupervised learning?

3. How does a reinforcement learning agent learn?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Supervised regression, because the label is a number.
2. The data has no labels. The algorithm finds structure, such as clusters, on its own.
3. By taking actions in an environment and adjusting its strategy based on rewards and penalties.

**Competency:** `AI_FOUNDATIONS_03`

**Evidence:** Student correctly classifies scenarios by learning paradigm and task type.

### Lesson 06: Data: The Raw Material of AI

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Describe structured, unstructured and semi-structured data.
- Identify common data quality problems.
- Explain why data quality limits model quality.

#### Narration script

Every AI system is limited by its data. A model trained on poor data will make poor predictions, however advanced the algorithm.

Structured data lives in tables with defined columns, like a sales database. Unstructured data includes text, images and audio. Semi-structured data, such as JSON, has some structure but flexible fields.

Common quality problems include missing values, duplicates, inconsistent formats, outliers and labels that are simply wrong.

Data can also be unrepresentative. If a loan model is trained mostly on applicants from one region, it may perform badly or unfairly for others.

Professional teams spend a large share of their time understanding and preparing data. That work is not a distraction from AI engineering. It is AI engineering.

#### Visual direction

- Three data types side by side: a spreadsheet, a paragraph and a photo, and a JSON document.
- A messy table with problems circled: blank cells, "N/A", duplicate rows, "R1,200" next to "1200", an age of 340.
- Garbage-in, garbage-out pipeline animation where a flawed row produces a flawed prediction.

#### Demonstration

Open a deliberately messy sales CSV and list every quality problem found by inspection before writing any cleaning code.

#### Practical exercise

Inspect the provided customers.csv and write a data quality report listing at least six problems with the row numbers where they occur.

#### Knowledge check

1. Is a JSON API response structured, unstructured or semi-structured data?

2. Name three common data quality problems.

3. Why can unrepresentative data make a model unfair?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Semi-structured.
2. Any three of: missing values, duplicates, inconsistent formats, outliers, incorrect labels, unrepresentative samples.
3. The model learns patterns mainly from the groups that dominate the data, so it can be less accurate for under-represented groups.

**Competency:** `AI_DATA_01`

**Evidence:** Student produces a data quality report identifying the main problems in a dataset.

### Lesson 07: Setting Up a Python Environment for AI

*Practical setup · 45-60 minutes*

#### Learning objectives

Students should be able to:

- Create an isolated project environment and install AI libraries.
- Use Jupyter notebooks for exploration.
- Keep API keys out of code using environment variables.

#### Narration script

AI projects depend on many libraries, and versions matter. Each project should have its own environment.

We use uv to create the project and manage dependencies, because it is fast and records exact versions in a lock file. Plain venv and pip also work.

Jupyter notebooks are ideal for exploration: you run code in cells and see tables and charts immediately. Production code, however, belongs in Python modules with tests. A common professional pattern is to explore in a notebook, then move stable code into modules.

Later in this module you will use an API key to call a language model. A key is like a password that can spend money. It must never be written in code or committed to Git. Store it in an environment variable or a .env file that Git ignores.

#### Visual direction

- Terminal capture creating a project with uv, adding packages and opening Jupyter.
- Notebook tour labelling code cells, markdown cells and inline output.
- A key typed into code turning red with a warning, then moved into a .env file listed in .gitignore.

#### Demonstration

```bash
uv init ai-foundations
cd ai-foundations
uv add numpy pandas matplotlib scikit-learn jupyter anthropic python-dotenv
uv run jupyter lab
```

```text
# .env (listed in .gitignore, never committed)
ANTHROPIC_API_KEY=your-key-here
```

#### Practical exercise

Create the ai-foundations project, add the packages, create a notebook that imports each library and prints its version, and commit the project with a .gitignore that excludes .env and .venv.

#### Knowledge check

1. Why should each AI project have its own environment?

2. When is a notebook appropriate, and when should code move into modules?

3. Where should an API key be stored?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Projects need different library versions. Isolation prevents conflicts and makes the setup reproducible.
2. Notebooks suit exploration and visual analysis. Reusable or production code should move into modules where it can be tested and versioned.
3. In an environment variable or a .env file excluded from Git, never in source code.

**Competency:** `AI_DATA_01`

**Evidence:** Student's repository runs from a clean clone, contains a lock file and contains no secrets.

### Lesson 08: NumPy Essentials

*Python for AI · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Create and inspect NumPy arrays.
- Use vectorised operations instead of loops.
- Use shape, indexing, slicing and broadcasting.

#### Narration script

Almost every AI library is built on NumPy. Images, embeddings and model weights are all arrays of numbers.

A NumPy array stores numbers of one type in a compact block of memory. Operations apply to the whole array at once. This is called vectorisation, and it is far faster than a Python loop.

Every array has a shape. A list of five prices has shape (5,). A table of 100 customers with 3 features has shape (100, 3). Many bugs in AI code are shape mismatches, so checking shape is a habit you should build now.

Broadcasting lets NumPy combine arrays of different shapes in sensible ways, such as adding VAT to every price in one line.

#### Visual direction

- A Python list of numbers turning into a NumPy array block with dtype and shape labels.
- Race between a Python loop and a vectorised operation on one million numbers with timings shown.
- Broadcasting drawn as a single value stretching across every element of an array.

#### Demonstration

```python
import numpy as np

prices = np.array([120.0, 450.0, 89.99, 1200.0])
with_vat = prices * 1.15
print(with_vat.round(2))
print(prices.shape, prices.mean(), prices.max())

sales = np.array([[3, 5, 2], [1, 0, 4]])   # 2 stores x 3 products
print(sales.shape)        # (2, 3)
print(sales.sum(axis=0))  # totals per product
print(sales[:, 1])        # second product across stores
```

#### Practical exercise

Given a (12, 4) array of monthly sales for four products, calculate monthly totals, the best month for each product and each product's share of annual sales, without loops.

#### Knowledge check

1. What is vectorisation?

2. What shape does an array of 100 customers with 3 features have?

3. What does sales.sum(axis=0) calculate for a stores by products array?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Applying an operation to a whole array at once instead of looping element by element, which is much faster.
2. (100, 3).
3. The total for each product across all stores (summing down the rows).

**Competency:** `AI_DATA_02`

**Evidence:** Student completes array calculations correctly without Python loops.

### Lesson 09: Pandas for Data Preparation

*Python for AI · 60-75 minutes*

#### Learning objectives

Students should be able to:

- Load, inspect and filter tabular data with Pandas.
- Clean missing values, duplicates and inconsistent formats.
- Group and aggregate data.

#### Narration script

Pandas provides the DataFrame, a table with labelled columns, built on NumPy.

The first steps with any dataset are always the same: load it, look at the first rows, check column types and count missing values. head, info and describe answer most of those questions.

Cleaning follows. Remove exact duplicates. Convert text such as "R1,200" into numbers. Decide what to do with missing values: drop the rows, fill them with a sensible value or flag them. That decision depends on the problem, and you should record why you made it.

Finally, groupby lets you summarise: sales by region, average order value by month, customer count by segment.

#### Visual direction

- A CSV opening into a DataFrame with index, columns and dtypes labelled.
- Cleaning sequence on the messy table from Lesson 06, each problem resolved and ticked.
- groupby drawn as rows sorting into buckets by region, then each bucket collapsing into a total.

#### Demonstration

```python
import pandas as pd

df = pd.read_csv("sales.csv")
df.info()
print(df.isna().sum())

df = df.drop_duplicates()
df["amount"] = df["amount"].str.replace("R", "").str.replace(",", "").astype(float)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df = df.dropna(subset=["amount", "order_date"])

summary = df.groupby("region")["amount"].agg(["count", "sum", "mean"]).round(2)
print(summary.sort_values("sum", ascending=False))
```

#### Practical exercise

Clean the customers.csv file from Lesson 06, document each cleaning decision in a markdown cell, and produce a summary of customers and total spend by province.

#### Knowledge check

1. What does df.isna().sum() return?

2. Why should cleaning decisions be documented?

3. What does df.groupby("region")["amount"].sum() produce?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The number of missing values in each column.
2. Choices such as dropping or filling values change results. Documenting them makes the analysis reproducible and open to review.
3. The total amount for each region.

**Competency:** `AI_DATA_02`

**Evidence:** Student delivers a cleaned dataset with documented decisions and a correct grouped summary.

### Lesson 10: Data Visualisation

*Python for AI · 45-60 minutes*

#### Learning objectives

Students should be able to:

- Choose an appropriate chart for a question.
- Create line, bar, histogram and scatter charts with Matplotlib.
- Use charts to find data problems and patterns.

#### Narration script

A good chart answers a specific question. Before plotting, say what the question is.

Use a line chart for change over time, a bar chart to compare categories, a histogram to see how values are distributed and a scatter plot to see the relationship between two numbers.

Visualisation is also a debugging tool. A histogram of ages that has a spike at zero, or a scatter plot with a point far from the rest, often reveals data problems that summary numbers hide.

Label every axis, include units and give each chart a title that states what it shows. A chart that needs explanation has not done its job.

#### Visual direction

- Four questions on cards, each flipping to reveal the chart type that answers it.
- Histogram of customer ages with an obvious spike at 0 circled as a data problem.
- A cluttered chart cleaned step by step: labels added, gridlines reduced, a clear title written.

#### Demonstration

```python
import matplotlib.pyplot as plt

monthly = df.set_index("order_date").resample("MS")["amount"].sum()
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(monthly.index, monthly.values)
ax.set_title("Monthly sales, 2025")
ax.set_xlabel("Month")
ax.set_ylabel("Sales (R)")
fig.tight_layout()
fig.savefig("monthly_sales.png", dpi=150)
```

#### Practical exercise

Produce three charts from the cleaned customer data, each answering a question you state in its title, and write one finding per chart.

#### Knowledge check

1. Which chart type best shows how a value changes over time?

2. Which chart helps you see the distribution of a single numeric column?

3. How can visualisation help with data quality?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A line chart.
2. A histogram.
3. Charts reveal outliers, impossible values and gaps that summary statistics can hide.

**Competency:** `AI_DATA_02`

**Evidence:** Student produces correctly labelled charts that each answer a stated question.

### Lesson 11: Neural Networks at a Glance

*Concept · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Describe neurons, weights, layers and activation functions.
- Explain training as reducing a loss through gradual adjustment.
- Explain why deep networks need lots of data and compute.

#### Narration script

A neural network is a function made of many simple units called neurons, arranged in layers.

Each neuron multiplies its inputs by weights, adds them together with a bias and passes the result through an activation function, which lets the network learn curved, non-linear patterns.

The first layer receives the input, such as the pixels of an image. Hidden layers transform it. The output layer produces the prediction.

Training measures how wrong the predictions are using a loss function, then nudges every weight slightly in the direction that reduces the loss. This process, gradient descent with backpropagation, repeats millions of times.

Modern networks have millions or billions of weights. That is why they need large datasets and specialised hardware, and why AI 04 covers them in depth.

#### Visual direction

- Single neuron drawn with inputs, weights, sum, activation and output, with numbers flowing through.
- Layered network lighting up as an image of a handwritten digit passes through to the output "7".
- Loss curve descending over training steps while the decision boundary sharpens.

#### Demonstration

Use the TensorFlow Playground website to train a small network on a circular dataset, adding a hidden layer to show how capacity changes the result.

#### Practical exercise

In TensorFlow Playground, find the smallest network that separates the spiral dataset. Record the layers, neurons, learning rate and test loss, and screenshot the result.

#### Knowledge check

1. What does an activation function allow a neural network to do?

2. What is a loss function?

3. Why do deep networks need large amounts of data?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Learn non-linear relationships. Without it, stacked layers would behave like a single linear model.
2. A measure of how far the model's predictions are from the correct answers, which training tries to reduce.
3. They have very many weights to learn. With too little data they overfit instead of learning general patterns.

**Competency:** `AI_FOUNDATIONS_04`

**Evidence:** Student explains the training loop and reports a working network configuration with evidence.

### Lesson 12: Generative AI and Large Language Models

*Concept · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Explain what a large language model predicts.
- Explain tokens and context windows.
- Describe pre-training and instruction tuning at a high level.

#### Narration script

A large language model, or LLM, is trained on a very large amount of text to predict the next piece of text, one token at a time.

A token is a chunk of text, often a word or part of a word. The model reads the input as tokens and generates its answer token by token, each time choosing a likely continuation.

Training happens in stages. Pre-training on broad text gives the model knowledge of language and the world. Further training on examples and human feedback teaches it to follow instructions and to be helpful and safe.

Every model has a context window: the maximum amount of text, measured in tokens, it can consider at once, including your instructions, any documents you provide and its own answer.

Because the model generates likely text rather than looking up facts, it can produce confident statements that are wrong. You will learn to design systems that reduce and detect this.

#### Visual direction

- A sentence split into coloured tokens, with a token counter running.
- Next-token prediction shown as a ranked list of candidate words with probabilities, one chosen and appended.
- Context window drawn as a fixed-size frame sliding over a long document.

#### Demonstration

Use a tokeniser visualiser to compare token counts for English, isiZulu and code samples of similar length, and discuss why token counts matter for cost and context.

#### Practical exercise

Estimate the token count for a one-page document, then check it with a tokeniser tool. Write three sentences on what the difference means for cost.

#### Knowledge check

1. What does a language model generate at each step?

2. What is a context window?

3. Why can an LLM state something false with confidence?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The next token, chosen from a probability distribution over possible tokens.
2. The maximum number of tokens the model can take into account at once, covering the input and the generated output.
3. It produces likely text based on patterns, not verified facts, so a fluent answer can be incorrect.

**Competency:** `AI_FOUNDATIONS_04`

**Evidence:** Student explains tokens, context windows and next-token generation accurately.

### Lesson 13: Calling an LLM API for the First Time

*Practical · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Send a request to a language model API from Python.
- Read the response content and usage information.
- Handle errors and keep the key out of the code.

#### Narration script

You can use a language model in your own software by calling its API over HTTP. The provider runs the model. Your program sends a request and receives a response.

We use the Anthropic Python SDK. It reads the API key from the ANTHROPIC_API_KEY environment variable, so the key never appears in your code.

A request names the model, sets a maximum number of output tokens and sends a list of messages. A system prompt can set the role and rules for the conversation.

The response contains the generated content, a stop reason and a usage record with the input and output tokens, which determine the cost. Log usage from the start. Engineers who ignore cost get unpleasant surprises.

Network calls can fail. The SDK retries some errors automatically, but your code should still handle failures and show a sensible message.

#### Visual direction

- Sequence diagram: Python script, HTTPS request with model, messages and max tokens, provider, response with content and usage.
- Terminal capture of the script running and printing the answer and the token counts.
- Error case shown: missing key producing an authentication error and a clear message.

#### Demonstration

```python
import anthropic
from dotenv import load_dotenv

load_dotenv()                     # loads ANTHROPIC_API_KEY from .env
client = anthropic.Anthropic()    # reads the key from the environment

try:
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        system="You are a helpful assistant for a small South African retail business.",
        messages=[{"role": "user", "content": "Suggest three ways to reduce stock wastage in a bakery."}],
    )
except anthropic.AuthenticationError:
    raise SystemExit("API key missing or invalid. Check your .env file.")
except anthropic.APIConnectionError:
    raise SystemExit("Could not reach the API. Check your connection.")

text = "".join(block.text for block in response.content if block.type == "text")
print(text)
print("Stop reason:", response.stop_reason)
print("Tokens in/out:", response.usage.input_tokens, response.usage.output_tokens)
```

#### Practical exercise

Write ask.py, which takes a question from the command line, calls the API, prints the answer and appends the question, input tokens and output tokens to a usage.csv log.

#### Knowledge check

1. How does the SDK find the API key without it appearing in your code?

2. What determines the cost of an API call?

3. What is the purpose of the system prompt?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It reads the ANTHROPIC_API_KEY environment variable, which can be loaded from a .env file that Git ignores.
2. The number of input and output tokens, priced per million tokens for the chosen model.
3. To set the assistant's role, rules and context for the whole conversation, separately from the user's messages.

**Competency:** `AI_APPLICATIONS_01`

**Evidence:** Student's script calls the API successfully, handles errors and logs token usage, with no key in the repository.

### Lesson 14: Prompting Fundamentals

*Practical · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Write clear, specific prompts with context and constraints.
- Use examples and output formats to guide results.
- Iterate on prompts using test inputs rather than guesswork.

#### Narration script

A prompt is a specification. The model cannot read your mind, so state what you need as you would for a capable new colleague.

Good prompts give context: who the audience is and why the task matters. They give a clear task, constraints such as length and tone, and the format of the output.

Examples are powerful. Showing one or two examples of the input and the output you want often works better than a long description.

Treat prompting as engineering. Keep a small set of test inputs, run the prompt against all of them after each change and compare the results. Changing a prompt to fix one case can break another.

Finally, prompts belong in version control, like code.

#### Visual direction

- A vague prompt and its weak output, then the same request with context, task, constraints and format, and the much better output.
- Prompt anatomy diagram with each part colour-coded.
- A small test table of five inputs re-run after each prompt change, with pass and fail marks.

#### Demonstration

Improve a product description prompt in three iterations, running each version against the same five products and comparing results in a table.

```python
PROMPT = """You write product descriptions for an online homeware shop in South Africa.
Audience: first-time home buyers. Tone: warm, practical, no exaggeration.

Write a description of at most 60 words for this product.
Mention one practical benefit and the material. Do not invent features.

Product: {name}
Material: {material}
Features: {features}"""
```

#### Practical exercise

Create a prompt that turns customer complaint emails into a three-line summary (issue, customer request, urgency). Test it on eight sample emails and record what you changed between versions.

#### Knowledge check

1. Name four elements of a well-structured prompt.

2. Why test a prompt change against several inputs?

3. Why should prompts be kept in version control?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Context, a clear task, constraints and the required output format. Examples are a valuable fifth.
2. A change that fixes one case can break others. A fixed test set shows the overall effect.
3. They determine the system's behaviour, so changes must be reviewed, tracked and reversible like code.

**Competency:** `AI_APPLICATIONS_01`

**Evidence:** Student shows prompt versions, a test set and evidence that the final version improves results.

### Lesson 15: Limitations: Hallucination, Bias and Uncertainty

*Concept · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Define hallucination and give examples.
- Explain sources of bias in AI systems.
- Describe practical mitigations.

#### Narration script

Every AI system makes mistakes. Your job is to know how it fails and design around it.

A hallucination is output that is fluent and confident but false or unsupported, such as an invented citation, a made-up policy or a wrong figure. It is more likely when the model lacks the information or the question pushes it to be specific.

Bias enters through data, labels and design choices. A hiring model trained on historical decisions can learn historical discrimination. A system tested mainly on one language may work poorly for others.

Mitigations include grounding the model in trusted documents, asking it to say when it does not know, checking outputs with rules or a second step, testing on diverse inputs and keeping a human in the loop for decisions that affect people.

No mitigation removes the risk entirely. Communicate limitations honestly to users.

#### Visual direction

- Chat response with an invented reference highlighted and a search showing it does not exist.
- Bias pipeline diagram: historical data, labels, model, decisions, feedback loop.
- Mitigation checklist with grounding, abstention, verification, diverse testing and human review.

#### Demonstration

Ask a model about a fictional company policy with and without the policy text supplied, and compare: without the text, the model may guess; with it, the answer is grounded.

#### Practical exercise

Design five test questions that could expose hallucination in a customer service assistant, run them, and classify each answer as correct, unsupported or refused.

#### Knowledge check

1. What is a hallucination?

2. Give two ways bias can enter an AI system.

3. Name two mitigations for hallucination.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. AI output that is presented confidently but is false or not supported by the available information.
2. Any two of: unrepresentative training data, biased historical labels, design choices, testing that excludes some groups, feedback loops.
3. Any two of: grounding in trusted sources, allowing the model to say it does not know, automated checks, human review, citations to source text.

**Competency:** `AI_RESPONSIBLE_01`

**Evidence:** Student designs tests that expose limitations and classifies the results correctly.

### Lesson 16: Ethics, Privacy and Responsible AI

*Concept · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Apply principles of fairness, transparency, accountability and privacy.
- Identify personal information in AI workflows.
- Explain consent and data minimisation.

#### Narration script

Responsible AI is not a separate activity. It is part of building the system correctly.

Fairness asks whether the system treats people and groups equitably. Transparency asks whether people know AI is involved and can understand the basis for decisions that affect them. Accountability asks who is responsible when the system causes harm.

Privacy matters in every AI project, because AI systems are hungry for data. Collect only the personal information you need, which is data minimisation, use it only for the purpose people agreed to and protect it.

When you send data to an external API, you are sharing it with a third party. Check the provider's data terms, remove personal information you do not need and tell users what happens to their data.

When a system makes decisions about people, such as credit or hiring, they should be able to ask for a human review.

#### Visual direction

- Four principle cards: fairness, transparency, accountability, privacy, each with a one-line test question.
- A customer record passing through a redaction step, with ID number and phone number masked before an API call.
- Decision flow with a "request human review" path for an automated decision.

#### Demonstration

Build a simple redaction function that masks South African ID numbers, phone numbers and email addresses before text is sent to an API, and test it on sample messages.

```python
import re

PATTERNS = {
    "ID_NUMBER": r"\b\d{13}\b",
    "PHONE": r"\b0\d{2}[ -]?\d{3}[ -]?\d{4}\b",
    "EMAIL": r"\b[\w.+-]+@[\w-]+\.[\w.]+\b",
}

def redact(text: str) -> str:
    for label, pattern in PATTERNS.items():
        text = re.sub(pattern, f"[{label}]", text)
    return text

print(redact("Call me on 082 555 1234 or mail thandi@example.co.za. ID 9001015009087."))
```

#### Practical exercise

Review a proposed AI feature (an automated loan pre-screening tool) and write a one-page responsible AI assessment covering each principle, the personal data involved and three safeguards.

#### Knowledge check

1. What is data minimisation?

2. Why does sending customer messages to an external AI API raise privacy questions?

3. What does accountability mean for an AI system?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Collecting and processing only the personal information that is necessary for the stated purpose.
2. The data is shared with a third party, so you must check its terms, have a lawful basis, minimise what is sent and inform users.
3. Clear responsibility for the system's outcomes, including who answers for harm and how errors are corrected.

**Competency:** `AI_RESPONSIBLE_01`

**Evidence:** Student completes a responsible AI assessment and a working redaction function.

### Lesson 17: AI Regulation and Policy

*Concept · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain how POPIA applies to AI systems that process personal information.
- Describe the risk-based approach of the EU AI Act.
- Identify documentation an organisation should keep for an AI system.

#### Narration script

AI systems are subject to existing law, and new AI-specific law is arriving.

In South Africa, the Protection of Personal Information Act, POPIA, governs personal information. Its conditions include accountability, purpose specification, minimality, security safeguards and openness. Section 71 gives people protection against decisions with legal or similarly significant effects based solely on automated processing, subject to exceptions and safeguards.

South Africa has published a national AI policy framework, and further regulation is developing. Check the current position for any real project.

The EU AI Act takes a risk-based approach. Some uses are prohibited, high-risk uses such as hiring and credit scoring carry strict obligations, and systems such as chatbots must tell users they are interacting with AI. It can apply to organisations outside the EU that serve EU users.

This lesson is not legal advice. Your professional duty is to recognise when an AI feature raises legal questions and to involve the right people early.

#### Visual direction

- POPIA conditions shown as eight cards, with the ones most relevant to AI highlighted.
- EU AI Act risk pyramid: prohibited, high risk, limited risk with transparency duties, minimal risk.
- A documentation folder for an AI system: purpose, data sources, evaluation results, risk assessment, human oversight plan.

#### Demonstration

Classify five example systems under the EU AI Act risk levels as a class exercise: a spam filter, a CV screening tool, a customer service chatbot, a credit scoring model, a recipe generator.

#### Practical exercise

For the loan pre-screening tool from Lesson 16, list the POPIA conditions that apply, its likely EU AI Act risk level and the documentation you would keep.

#### Knowledge check

1. Which South African law governs the processing of personal information by AI systems?

2. How does the EU AI Act classify systems?

3. What should an engineer do when an AI feature may have legal implications?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The Protection of Personal Information Act (POPIA).
2. By risk: prohibited practices, high-risk systems with strict obligations, limited-risk systems with transparency duties and minimal-risk systems.
3. Identify the issue early, document the system and involve legal or compliance specialists before release.

**Competency:** `AI_RESPONSIBLE_02`

**Evidence:** Student correctly applies POPIA conditions and EU AI Act risk levels to a case.

### Lesson 18: The AI Engineer's Role and Workflow

*Professional practice · 35-45 minutes*

#### Learning objectives

Students should be able to:

- Describe what AI engineers do and how the role differs from data science and ML research.
- Describe the lifecycle of an AI feature from idea to monitoring.
- Explain why evaluation is central to the workflow.

#### Narration script

An AI engineer builds production software that uses AI models. Data scientists focus more on analysis and modelling. Machine learning researchers create new methods. In practice, roles overlap.

An AI feature follows a lifecycle: define the problem and success measures, check data and feasibility, build a simple baseline, evaluate, iterate, deploy with safeguards and monitor in production.

Notice that evaluation appears before deployment and again after it. Unlike ordinary code, AI behaviour is probabilistic, so you cannot prove correctness by reading the code. You measure it on representative examples.

The rest of this programme follows this lifecycle, from data and models in AI 02 to AI 04, to applications, retrieval and agents in AI 05 to AI 08, and evaluation and production in AI 09.

#### Visual direction

- Three role cards: AI engineer, data scientist, ML researcher, with typical tasks and overlap shaded.
- Circular lifecycle diagram with evaluation highlighted at two points.
- Programme map linking each lifecycle stage to the AI module that teaches it.

#### Demonstration

Walk through the lifecycle for one real feature, automatic categorisation of support tickets, showing the artefact produced at each stage.

#### Practical exercise

Write a one-page lifecycle plan for an AI feature of your choice, naming the success measure, baseline, evaluation set and monitoring signal.

#### Knowledge check

1. How does an AI engineer's focus differ from an ML researcher's?

2. Why must AI features be evaluated on examples instead of only reviewed as code?

3. What is a baseline, and why build one?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An AI engineer builds reliable production systems using models. A researcher develops new methods and models.
2. Their behaviour is probabilistic and data-dependent, so quality can only be established by measuring outputs on representative cases.
3. A simple first solution, such as rules or a basic prompt, that sets a reference point so improvements can be measured.

**Competency:** `AI_ENGINEERING_01`

**Evidence:** Student produces a lifecycle plan with measurable success criteria.

### Lesson 19: Evaluating AI Outputs

*Practical · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Define evaluation criteria for an AI task.
- Build a small labelled evaluation set.
- Score outputs with code checks and a rubric, and report results.

#### Narration script

"It looks good" is not an evaluation. An evaluation defines what good means and measures it on a fixed set of examples.

Start with criteria. For a summary, criteria might be: covers the key points, contains no invented facts, stays under 80 words.

Build an evaluation set of realistic inputs, including difficult and unusual cases. For tasks with a correct answer, such as classification, store the expected label and compute accuracy.

Some criteria can be checked by code: length, format, required fields. Others need judgement, from a human reviewer or a carefully designed model-based grader with its own checks. You will build those in AI 09.

Report results as numbers and examples, including failures. A result of "17 of 20 correct, failures all on multi-issue emails" tells the team exactly what to improve.

#### Visual direction

- A criteria checklist beside an output, each criterion ticked or crossed.
- Evaluation set table with inputs, expected labels, model outputs and a pass column.
- Results summary card with a score and the failure pattern highlighted.

#### Demonstration

```python
import csv, json

def classify(email: str) -> str:
    ...  # calls the model and returns one of: billing, delivery, product, other

with open("eval_set.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

results = [{"email": r["email"], "expected": r["label"], "got": classify(r["email"])} for r in rows]
correct = sum(r["expected"] == r["got"] for r in results)
print(f"Accuracy: {correct}/{len(results)}")
print(json.dumps([r for r in results if r["expected"] != r["got"]], indent=2))
```

#### Practical exercise

Create a 20-example evaluation set for your complaint summariser from Lesson 14, define three criteria, score the outputs and write a short results report with two improvement actions.

#### Knowledge check

1. Why use a fixed evaluation set?

2. Give one criterion that code can check and one that needs judgement.

3. Why include failure examples in an evaluation report?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. So different versions of a prompt or model are measured on the same examples and can be compared fairly.
2. Code can check length, format or required fields. Judgement is needed for factual accuracy against the source or overall usefulness.
3. They show the pattern of errors, which tells the team what to improve.

**Competency:** `AI_ENGINEERING_01`

**Evidence:** Student delivers an evaluation set, a scoring script and a results report with failure analysis.

### Lesson 20: Module Project Workshop: AI Opportunity Assessment

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the module project using the AI lifecycle.
- Apply the approach-selection, data, risk and evaluation skills from the module.
- Present a recommendation backed by evidence.

#### Narration script

In the module project, you act as an AI engineer advising a small business.

You will choose one of the provided business cases, analyse its data, decide where AI would help and where it would not, build a small working prototype and evaluate it.

The most important skill being assessed is judgement. A recommendation that a problem should be solved with simple rules instead of AI can earn full marks if it is well justified.

This workshop walks through the brief, the deliverables and the rubric, and shows an example of a strong submission structure.

#### Visual direction

- Project brief document opened, with each deliverable highlighted.
- Example assessment report structure shown as a table of contents.
- Rubric table with the weighting of each criterion.

#### Demonstration

Demonstrate the starter repository: the dataset, the notebook template, the prototype script stub, the evaluation set template and the report template.

#### Practical exercise

Choose your business case, set up the starter repository and submit a one-paragraph problem statement for tutor feedback before starting the analysis.

#### Knowledge check

1. What is the most important skill assessed in the module project?

2. Which artefacts must the project include?

3. Can recommending against AI earn full marks?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Judgement: choosing an appropriate approach, including no AI where justified, and supporting the recommendation with evidence.
2. A data analysis notebook, an approach recommendation, a working prototype, an evaluation with results and a responsible AI assessment.
3. Yes, if the analysis and justification are strong.

**Competency:** `AI_ENGINEERING_01`

**Evidence:** Student submits a problem statement and a correctly set-up project repository.

## 5. Module project: AI opportunity assessment and prototype

### Scenario

Choose one business case. Each comes with a dataset and a short brief.

| Case | Business | Data supplied |
|---|---|---|
| A | A bakery chain with four branches wants to reduce waste | 18 months of daily production and sales by product and branch |
| B | An online homeware shop wants faster customer service | 1,200 anonymised support emails with categories |
| C | A plumbing company wants better job scheduling | Two years of job records with type, duration, suburb and technician |

### Requirements

1. **Data analysis notebook:** load, clean, explore and visualise the data, with each cleaning decision documented.
2. **Approach recommendation:** for at least three candidate problems in the business, recommend rules, predictive ML, generative AI or no AI, with justification.
3. **Prototype:** a working Python prototype for your highest-value recommendation. If it uses an LLM API, the key must be loaded from the environment.
4. **Evaluation:** a labelled evaluation set of at least 20 examples, defined criteria, a scoring script and results with failure analysis.
5. **Responsible AI assessment:** personal information involved, POPIA considerations, fairness risks and safeguards.
6. **Report:** a business-facing report of no more than 1,500 words with a clear recommendation, expected benefit, risks and next steps.

### Deliverables

- Git repository with README, lock file, notebook, prototype code, evaluation set and scripts.
- Report as PDF or Markdown.
- A recorded walkthrough of no more than 5 minutes, screen and voice, or a live presentation to a tutor.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Data preparation and analysis: correctness, documentation of decisions, useful visualisations | 20 |
| Approach selection and justification | 20 |
| Prototype: works as described, clean code, no secrets, handles errors | 20 |
| Evaluation: sound criteria, representative set, correct scoring, honest failure analysis | 20 |
| Responsible AI and regulatory assessment | 10 |
| Report quality: clarity, business focus, actionable recommendation | 10 |

Total: 100 marks.

## 7. Automated tests

The platform runs these checks on every project submission before tutor or AI rubric marking:

- The repository installs from the lock file and the notebook executes top to bottom without errors.
- No API keys or secrets are present in the repository or its Git history (secret scanning).
- The prototype script runs with a test input and exits successfully. LLM calls are stubbed in the test environment.
- The evaluation script runs and prints a score in the expected format.
- The evaluation set contains at least 20 rows with the required columns.
- The report exists and is within the word limit.

## 8. Module examination

**Format:** 60 marks, 90 minutes, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 20 multiple-choice questions on concepts, terminology and learning paradigms | 20 |
| B | Short answers: data quality, evaluation design, hallucination and bias mitigation | 20 |
| C | Case study: assess an AI proposal for a business, choose an approach, identify risks and POPIA obligations, and define an evaluation plan | 20 |

Students who pass the examination below the module pass mark on the project complete a viva or modification task, as in Programme A.

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_FOUNDATIONS_01` | 01, 02 | Student correctly classifies AI products by category and describes each by input, output and failure mode. Student places key milestones in order and explains why progress accelerated. |
| `AI_FOUNDATIONS_02` | 03 | Student matches problems to approaches and justifies each choice. |
| `AI_FOUNDATIONS_03` | 04, 05 | Student trains a model, reports train and test performance and explains the difference. Student correctly classifies scenarios by learning paradigm and task type. |
| `AI_DATA_01` | 06, 07 | Student produces a data quality report identifying the main problems in a dataset. Student's repository runs from a clean clone, contains a lock file and contains no secrets. |
| `AI_DATA_02` | 08, 09, 10 | Student completes array calculations correctly without Python loops. Student delivers a cleaned dataset with documented decisions and a correct grouped summary. Student produces correctly labelled charts that each answer a stated question. |
| `AI_FOUNDATIONS_04` | 11, 12 | Student explains the training loop and reports a working network configuration with evidence. Student explains tokens, context windows and next-token generation accurately. |
| `AI_APPLICATIONS_01` | 13, 14 | Student's script calls the API successfully, handles errors and logs token usage, with no key in the repository. Student shows prompt versions, a test set and evidence that the final version improves results. |
| `AI_RESPONSIBLE_01` | 15, 16 | Student designs tests that expose limitations and classifies the results correctly. Student completes a responsible AI assessment and a working redaction function. |
| `AI_RESPONSIBLE_02` | 17 | Student correctly applies POPIA conditions and EU AI Act risk levels to a case. |
| `AI_ENGINEERING_01` | 18, 19, 20 | Student produces a lifecycle plan with measurable success criteria. Student delivers an evaluation set, a scoring script and a results report with failure analysis. Student submits a problem statement and a correctly set-up project repository. |

## 10. AI tutor notes

- **Grounding:** the tutor answers from this module's lessons, transcripts and code. When a question goes beyond the module, it says so and points to the module that covers it.
- **Concept checks:** after each concept lesson, the tutor asks the student to explain the idea in their own words, then gives targeted feedback, for example confirming that a student can distinguish classification from regression before moving on.
- **Code help:** for NumPy and Pandas exercises, the tutor asks for the error message and the array shapes or DataFrame info before suggesting a fix, and explains the cause rather than only giving corrected code.
- **API key safety:** if a student pastes code containing a key, the tutor tells them to revoke and replace the key immediately and shows how to load it from the environment.
- **Project integrity:** the tutor can review plans, explain rubric criteria and comment on drafts, but does not write the report or the prototype.

## 11. Production notes

- **Visual style:** lesson visuals follow the platform style: plain backgrounds, no gradients, a restrained accent palette without pink or purple, code in a monospace panel with syntax highlighting.
- **Voice:** narration uses the instructor's cloned voice, generated per lesson from the narration script and reviewed against the pronunciation list (POPIA, NumPy, Pandas, Jupyter, isiZulu terms).
- **Demonstrations:** code demonstrations are scripted and recorded as screen-only captures, or rendered with the terminal and editor components described in the platform and production document.
- **Data assets:** the three project datasets and all lesson datasets are synthetic and contain no real personal information.
- **API cost in production:** lesson demonstrations that call an LLM are recorded once. Live student exercises use the student's own key or a capped academy key with per-student limits.

## 12. Completion criteria

A student completes AI 01 when they have:

- Passed every lesson knowledge check, retaking where necessary.
- Submitted the practical exercises for Lessons 04, 07, 09, 13, 14 and 19.
- Achieved at least 70% on the module project.
- Achieved at least 70% on the module examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
