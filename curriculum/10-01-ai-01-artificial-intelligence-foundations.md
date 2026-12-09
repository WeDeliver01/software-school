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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the module title, then four everyday products appear one by one: an inbox, a photo gallery, a map with an arrival time and a chat window.*

Welcome to the first lesson of the AI Engineering programme. Before we write any code, we need a shared, precise idea of what artificial intelligence actually is, because the term is used loosely everywhere you look.

Here is a practical definition. Artificial intelligence is a broad name for computer systems that perform tasks we usually associate with human intelligence. Recognising what is in a photo. Understanding a sentence. Predicting what will happen next month. Writing a paragraph of text. When a computer does one of those things well enough to be useful, we tend to call it AI.

Notice what that definition does not say. It does not say the computer thinks, understands or feels anything. It says the system performs a task. That is the engineering view, and it is the one we will use throughout this programme.

Almost all the AI you use every day is narrow. Your email spam filter is very good at one job: deciding whether a message is spam. Ask it to translate a sentence or recommend a film and it has nothing to offer. No system that exists today has general intelligence in the human sense, the ability to learn and reason across any domain the way a person can. When you read headlines that suggest otherwise, keep this distinction in mind.

*On screen: four nested circles labelled AI, machine learning, deep learning and generative AI.*

Now let us separate four terms that people mix up constantly. Picture four circles, one inside the other.

The outer circle is artificial intelligence, the whole field. Inside it sits machine learning. Machine learning is the part of AI where a system learns patterns from data instead of following rules that a programmer wrote by hand. Instead of writing "if the email contains these words, mark it as spam", you show the system thousands of labelled emails and it works out the pattern itself.

Inside machine learning sits deep learning. Deep learning uses large neural networks with many layers. It is the approach behind modern image recognition, speech recognition and translation.

And inside deep learning sits generative AI. Generative AI uses deep learning models to produce new content: text, images, audio or code. The chat assistants you have probably used are generative AI.

So every generative AI system is a deep learning system, every deep learning system is machine learning, and all of it is AI. But plenty of AI is not machine learning at all, and plenty of machine learning is not deep learning.

*On screen: a table with columns Product, Input, Output and Kind of AI, filled in row by row.*

Let us make this concrete with four products. For each one, I want you to ask what goes in, what comes out and what kind of AI is involved.

First, an email spam filter. The input is the email text and its metadata, such as the sender and the links inside it. The output is a single decision: spam or not spam. This is usually classical machine learning.

Second, the search in your phone's photo gallery. You type "beach" and it finds your beach photos, even though you never labelled them. The input is images, the output is the matching photos, and the technique is deep learning.

Third, the arrival time on a navigation app. The input is your location, current traffic and historical journey data. The output is a number of minutes. That is machine learning, specifically regression, which means predicting a number.

Fourth, a chat assistant. The input is a text prompt, the output is generated text, and the technique is generative AI.

*On screen: three questions in large type. What exactly is the input? What exactly is the output? How do we know it is correct?*

As an AI engineer you will hear bold claims, from vendors, from colleagues and sometimes from your own excitement. Your job is to ask precise questions. What exactly is the input? What exactly is the output? How do we know it is correct?

If someone says their product "uses AI to understand your customers", those three questions turn a vague promise into something you can test. Often the honest answer is less impressive than the marketing, and sometimes it is more useful than you expected. Either way, you now know what you are dealing with.

In your exercise, you will pick five products you use and fill in the same table. Be specific. That habit of precision is the first skill of this programme.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a timeline from 1956 to today, with markers that light up as each era is mentioned.*

In this lesson we take a short tour through the history of artificial intelligence. We are not doing this for trivia. We are doing it because the history teaches a practical lesson about how to judge claims, and that lesson will save you from expensive mistakes.

The field got its name in 1956, at a summer workshop at Dartmouth College in the United States. The researchers there were extremely optimistic. Several of them believed that machines with human-level intelligence were only a few decades away. They were wrong by a wide margin, and understanding why is useful.

*On screen: a flowchart of if-then rules for a loan decision.*

The early approach was symbolic reasoning. Humans wrote down rules and facts, and the computer applied logic to them. In the 1980s, this approach produced expert systems. An expert system captured the knowledge of a specialist, such as a doctor or a geologist, as thousands of if-then rules.

Expert systems genuinely worked in narrow domains, and some companies used them profitably. But they had two serious problems. They were expensive to build, because every rule had to be extracted from an expert and written by hand. And they were brittle. When they met a situation their rules did not cover, they did not degrade gracefully. They simply gave a wrong answer or no answer at all.

*On screen: the Python demonstration from this lesson, a small loan decision function.*

Let me show you that brittleness with a tiny example. Here is a rule-based loan decision written in Python. If the applicant's income is above a threshold and they have no defaults, approve. If they have a default, decline. It looks reasonable.

Now I feed it a case nobody anticipated: a self-employed applicant whose income is irregular and recorded as zero for the month. The rules decline them, even though their annual income is excellent. Nobody wrote a rule for that situation, so the system had nothing sensible to do. Real expert systems failed in exactly this way, just with thousands of rules instead of three.

*On screen: two dips on the timeline, labelled AI winter.*

Twice in the history of the field, expectations ran far ahead of results. Governments and companies had been promised human-level machines, and when the promises were not kept, funding collapsed. These periods are called AI winters. Research continued, but slowly, and the word "AI" became something researchers avoided putting on grant applications.

*On screen: three icons for large labelled datasets, graphics processors and better training methods, joining together at 2012.*

Then things changed. In 2012, a deep neural network won a major image recognition competition by a large margin over every other approach. That moment is often treated as the start of the modern era.

It happened because three things came together at once. First, large labelled datasets, such as millions of images tagged with what they contain. Second, graphics processors, originally built for video games, turned out to be very good at the arithmetic neural networks need. Third, researchers had found better training techniques that made deep networks practical. Each of these existed in some form before. Together they changed what was possible.

In 2017, researchers published the transformer architecture. Transformers made it practical to train very large language models on huge amounts of text, and they led directly to the generative AI tools you use today. You will study transformers properly in AI 04 and AI 05.

*On screen: the words "capability is real" and "so is hype" side by side.*

So what is the lesson for an engineer? It is this: capability is real, and so is hype. Both have been true at every stage of this history. The researchers in 1956 were brilliant, and they were still wrong about timing. Expert systems were useful, and they were still oversold.

Today's models are far more capable than anything that came before, and the same pattern applies. Some claims you hear will be accurate. Some will be wildly optimistic. You will not be able to tell which is which by how confident the speaker sounds.

The only reliable approach is to judge systems by evidence. What did it do on real inputs? How often was it right? Where did it fail? Throughout this programme you will learn to collect that evidence yourself, and that skill matters more than any particular technique, because techniques change and the need for evidence does not.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: three columns headed Rules, Predictive machine learning and Generative AI.*

One of the most valuable things you can do as an AI engineer is to choose the right kind of system for a problem. That includes recognising when a problem does not need AI at all. In this lesson you will learn to make that choice deliberately.

Let us start with a statement that may surprise you at the beginning of an AI course. Not every problem needs machine learning, and not every AI problem needs a large language model. Using a more complex tool than necessary costs money, adds failure modes and makes the system harder to explain.

*On screen: a VAT calculation shown as a single line of code.*

The first family is rule-based systems. A rule-based system follows logic that a person wrote explicitly. These are the right choice when the rules are known, stable and must be followed exactly.

Value-added tax is a perfect example. The rate is defined by law. The calculation is exact. You should never let a model estimate it, because a model that is right ninety-nine times out of a hundred is wrong on the hundredth invoice, and that invoice is a legal problem. Payroll tax, discount rules and eligibility criteria written into a contract all belong here.

*On screen: a chart of customers with a highlighted group labelled likely to cancel.*

The second family is predictive machine learning. This is the right choice when you have historical data and a pattern that is too complex to write by hand.

Consider predicting which customers are likely to cancel a subscription. Nobody can write a precise rule for that. It depends on usage, complaints, payment history, contract length and dozens of other signals interacting in complicated ways. But if you have records of past customers and whether they cancelled, a model can learn the pattern and give each current customer a risk score. Fraud detection, demand forecasting and pricing estimates are similar.

*On screen: a draft email being written in a chat window.*

The third family is generative AI. This is the right choice when the output is open-ended content. Drafting a reply to a customer. Summarising a long document. Answering a question in natural language. Turning rough notes into a tidy report. There is no single correct output, and the value is in producing something useful and fluent.

*On screen: a support ticket flowing through three boxes: a rule, a classifier and a language model, then a human approval step.*

Real systems often combine these. Imagine a support system for an online shop. A simple rule routes any ticket marked urgent, or any ticket mentioning a payment failure, straight to a senior agent. A trained classifier tags the remaining tickets by topic: delivery, returns, product questions. A language model drafts a reply using the shop's policies. And a human agent reads the draft and approves or edits it before it is sent.

Each component does the job it is best at. The rule is cheap and predictable. The classifier is fast and measurable. The language model handles the open-ended writing. The human provides judgement and accountability.

*On screen: five problems listed, each with a blank space for the chosen approach.*

Let us practise with five problems. Pause the video after each one and decide before I give my answer.

Calculating payroll tax. That is rules. The law defines it exactly.

Detecting fraudulent card transactions. That is predictive machine learning. The patterns are complex and change over time, and there is plenty of historical data with known outcomes. Rules may still be used alongside the model, for example to block transactions from sanctioned countries.

Summarising meeting notes. That is generative AI. The output is open-ended text.

Routing emails marked urgent. That is rules. If the email has an urgent flag, route it. No model is needed.

Forecasting next month's stock needs. That is predictive machine learning, specifically regression, using past sales, seasonality and promotions.

*On screen: the phrase "the simplest approach that meets the need".*

Here is the principle to take away: choose the simplest approach that meets the need. Simple systems cost less to run. They fail in fewer ways. They are easier to test. And they are easier to explain to a manager, a customer or a regulator.

In your module project, a recommendation that a problem should be solved with rules instead of AI can earn full marks, as long as you justify it well. Good judgement is the skill being assessed, not enthusiasm for the newest tool.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a table of houses with columns for floor area, bedrooms, suburb and price.*

In this lesson we look at how a machine actually learns from data. You will learn four words that appear in almost every machine learning conversation: features, labels, training and prediction. You will also learn why we always hold some data back, and what it means when a model overfits.

At its core, machine learning finds a relationship between inputs and outputs from examples. Instead of you writing the rule, the algorithm works out an approximation of the rule by looking at many cases where the answer is known.

The inputs are called features. If we want to predict house prices, the features might be floor area, number of bedrooms and the suburb. The output we want to predict is called the label. Here, the label is the price.

*On screen: a scatter plot of floor area against price, with a straight line being adjusted until it fits.*

During training, the algorithm starts with a model that makes poor guesses. It compares its predictions with the real labels in the training examples, measures how wrong it is and adjusts the model to reduce that error. It repeats this until the predictions on the training examples are as close as possible to the true prices.

Once trained, the model can make predictions for new examples it has never seen. You give it the floor area, bedrooms and suburb of a house that is about to go on the market, and it gives you an estimated price. That step is called prediction, or inference.

*On screen: the dataset split into two blocks, labelled training set and test set.*

Now here is a rule you must never break. We always keep some data aside as a test set, and the model never learns from it.

Why? Think about how you would assess a student. If you gave them the exam questions to study in advance, and then marked them on those exact questions, a perfect score would tell you nothing. They might understand the subject, or they might simply have memorised the answers. To know whether they really learned, you test them on questions they have not seen.

Models are the same. If we only measured performance on the data the model trained on, we would be marking a student's exam using the questions they had memorised. The test set gives us an honest estimate of how the model will perform on new data in the real world.

*On screen: two curves, one fitting the training points smoothly and one wiggling through every point exactly.*

A model that memorises the training data instead of learning the general pattern is overfitting. Picture a curve that bends and twists to pass through every single training point exactly, including the noise and the odd cases. On the training data it looks perfect. On new data it makes wild predictions, because it learned the noise as if it were the pattern.

The warning sign of overfitting is a big gap between the training score and the test score. Excellent on training, poor on test.

*On screen: the scikit-learn code from this lesson's demonstration, with the two scores highlighted.*

Let us see this in code. We have a small dataset of houses. We use scikit-learn's train test split function to hold back a portion of the rows as the test set. Then we create a linear regression model and call fit on the training features and training labels. That is training.

Next we call score on the training data and on the test data. The score for regression is called R squared, where one is perfect and zero means the model is no better than always guessing the average price. Look at the two numbers. They are close to each other, which tells us the model has learned a general pattern rather than memorising.

Finally, we call predict on a new house and get an estimated price. That is the whole workflow in a few lines: split, fit, score, predict. You will use this pattern hundreds of times.

*On screen: the words features, label, training, test set and overfitting, each with a one-line definition.*

Let us recap. Features are the inputs. The label is what we want to predict. Training adjusts the model to fit the training examples. The test set is held back to give an honest measure. And overfitting is memorising instead of learning, which shows up as a gap between training and test performance.

In AI 03 you will learn several techniques to detect and prevent overfitting, including cross-validation and regularisation. For now, make one habit automatic: every time you see a model's score, ask which data it was measured on.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: three panels titled Supervised, Unsupervised and Reinforcement.*

Machine learning methods fall into three broad families, and knowing which family a problem belongs to tells you what data you need and what kind of result to expect. In this lesson we cover all three, plus a fourth practical category that has become very important for AI engineers.

*On screen: a stack of emails, each with a tag saying spam or not spam.*

The first family is supervised learning. In supervised learning, every training example comes with the correct answer, the label. The model learns to map inputs to those labels.

Supervised learning has two main types, and the difference depends on what the label is. If the label is a category, the task is classification. Spam or not spam. Approved or declined. Which of five product categories a support ticket belongs to. If the label is a number, the task is regression. A house price. The number of units we will sell next week. The minutes until a delivery arrives.

A simple test: if you can list all the possible answers, it is classification. If the answer could be any number in a range, it is regression.

*On screen: a scatter of dots representing customers, which separates into coloured groups.*

The second family is unsupervised learning. Here there are no labels at all. The algorithm looks for structure in the data on its own.

The most common example is clustering. Imagine a retailer with thousands of customers. Nobody has labelled them, but the retailer suspects there are different types. Clustering groups customers with similar behaviour, for example frequent small purchases versus rare large ones. The algorithm does not know what the groups mean. A person looks at the groups afterwards and gives them useful names, such as "loyal regulars" or "occasional big spenders".

*On screen: a simple game where an agent moves on a grid, collecting rewards and avoiding penalties.*

The third family is reinforcement learning. Here, an agent learns by trial and error. It takes actions in an environment, receives rewards or penalties and gradually learns a strategy that earns the most reward over time.

Reinforcement learning is used in robotics, in game-playing systems and in some control problems. It is also part of how language models are tuned to follow instructions helpfully. After pre-training, a model's responses are rated, and those ratings act as a reward signal that shapes its behaviour.

*On screen: a fourth panel appears, titled Using a pre-trained model.*

In most business applications you build, supervised learning is the starting point. But large language models have added a fourth, very practical category. Instead of collecting data and training your own model, you use a model that someone else has already trained, and you tell it what to do with instructions.

For example, to classify support tickets, you could train a classifier on thousands of labelled tickets. Or you could send each ticket to a language model with a clear instruction listing the categories, and get a good result with no training at all. Often the best approach is to start with the instruction-based method, measure it, and only train your own model if you need lower cost, higher speed or better accuracy on your specific data. You will learn to make that trade-off in AI 06.

*On screen: the clustering code from this lesson's demonstration, followed by the plot of customer groups.*

Let us finish with a demonstration of unsupervised learning. We have a small customer dataset with two columns: annual spend and visit frequency. There are no labels.

We use scikit-learn's KMeans with three clusters. We call fit, and the algorithm assigns each customer to one of three groups by finding three centre points and placing each customer with its nearest centre. Then we plot the customers coloured by their cluster.

Look at the result. One group visits often but spends modestly. Another visits rarely and spends a lot. A third does neither. The algorithm did not know any of that. It simply found the structure. Interpreting it, and deciding what the business should do about it, is still your job.

*On screen: the business examples listed under each family.*

To check your understanding, give one business example of each family. Supervised classification: deciding whether an insurance claim needs review. Supervised regression: predicting monthly electricity usage. Unsupervised: grouping products that are often bought together. Reinforcement: a warehouse robot learning efficient routes. And using a pre-trained model: drafting product descriptions from a list of features.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a polished machine learning model shown as a machine, fed by a pipe of dirty, broken data.*

Every AI system is limited by its data. You can use the most advanced algorithm available, but if you train it on poor data it will make poor predictions. In this lesson you will learn to recognise the types of data you will work with and the quality problems that appear in almost every real dataset.

*On screen: three examples side by side: a sales table, a paragraph of customer feedback with a photo, and a block of JSON.*

Let us start with the three broad types of data.

Structured data lives in tables with defined columns. A sales database is structured: every row is a sale, and every sale has a date, a product, a quantity and a price. Structured data is the easiest to work with in classical machine learning.

Unstructured data has no fixed format. Text documents, emails, images, audio recordings and video are all unstructured. Most of the information in an organisation is unstructured, and much of modern AI, especially deep learning and language models, exists to make use of it.

Semi-structured data sits in between. JSON, which you met in the software programme, is a good example. It has structure, with keys and values, but the fields can vary from one record to the next. An order from a web shop might have a gift message field, while another order does not.

*On screen: a messy table with problems highlighted one at a time.*

Now let us look at the problems you will find. I want you to learn to spot these by inspection before you write any code.

Missing values. A customer's age is blank, or a sale has no region. You will need to decide whether to drop those rows, fill in a sensible value or keep them and mark them as missing.

Duplicates. The same order appears twice because a system retried an upload. If you do not remove duplicates, your totals and your model will both be wrong.

Inconsistent formats. One row says "Gauteng", another says "GP" and a third says "gauteng " with a trailing space. Dates appear as 2026-03-01 in one file and 01/03/2026 in another. Prices are stored as text, such as "R1,200", instead of numbers.

Outliers. A sale with a quantity of ten thousand, when every other sale is under fifty. It might be a genuine bulk order, or it might be a typing mistake. You need to investigate rather than guess.

Wrong labels. In a dataset of support tickets labelled by topic, some were labelled carelessly. If a fifth of your labels are wrong, your model will learn the mistakes.

*On screen: a map with most data points clustered in one region and very few elsewhere.*

There is a subtler problem too: data can be unrepresentative. Suppose a loan model is trained mostly on applicants from one region or one income group. It may perform badly, or unfairly, for everyone else, because it has barely seen them. Nothing in the data looks broken. Every row is accurate. The problem is who is missing.

This matters ethically and commercially. A model that works well for some customers and badly for others will produce unfair outcomes, and those customers will notice. You will return to this when we cover bias in lesson 15.

*On screen: the demonstration dataset opened in a spreadsheet view, with a list of problems being written beside it.*

For this lesson's demonstration, I open a deliberately messy sales file. Before writing any cleaning code, I scroll through it and list every problem I can see. Region names spelled three different ways. Two identical rows near the top. Prices with currency symbols and commas. A date in the future. A negative quantity. A blank product name.

That list is valuable. It becomes your cleaning plan, and later your test cases, because every problem you fix should be checked by code so it cannot quietly return.

*On screen: the sentence "That work is not a distraction from AI engineering. It is AI engineering."*

Here is the most important point of the lesson. Professional teams spend a large share of their time understanding and preparing data. Beginners sometimes see this as boring groundwork before the real work starts. It is not. Understanding your data is how you discover what is possible, what will go wrong and whether the problem is worth solving at all.

That work is not a distraction from AI engineering. It is AI engineering. In the next few lessons you will set up your tools and learn the Python libraries that make this work fast and repeatable.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a terminal window and a project folder tree side by side.*

In this lesson you set up a proper Python environment for AI work. This is practical, and it will save you hours of frustration later. Follow along on your own machine and pause whenever you need to.

AI projects depend on many libraries: NumPy, Pandas, scikit-learn, plotting tools and SDKs for calling models. Each of these has versions, and versions matter. A notebook that runs perfectly today can break next month because a library changed. The solution is to give every project its own isolated environment with recorded versions.

*On screen: the uv commands from this lesson typed into the terminal one at a time.*

We use a tool called uv to create projects and manage dependencies. It is fast, and it records the exact version of every library in a lock file, so you and anyone else can recreate the same environment later. If you prefer plain venv and pip, they also work, and the lesson notes show the equivalent commands.

First, create a new project with uv init, followed by the project name. Move into the new folder. You will see a pyproject file, which lists your project's dependencies, and a few starter files.

Next, add the libraries you need with uv add. For this module that is numpy, pandas, matplotlib, scikit-learn, jupyter and the anthropic SDK. uv installs them into an environment inside the project folder and writes the exact versions to the lock file.

*On screen: the lock file opened briefly, then closed.*

You do not need to read the lock file, but you must commit it to Git. It is what makes your project reproducible. When a teammate clones your repository and runs uv sync, they get exactly the same versions you have.

*On screen: a Jupyter notebook opening in the browser, with a cell running and a table appearing below it.*

Now start Jupyter with uv run jupyter lab. A notebook opens in your browser. A notebook is made of cells. You type code into a cell, run it and see the result immediately underneath: a number, a table or a chart. This makes notebooks ideal for exploration, when you are trying to understand a dataset or test an idea.

But notebooks have weaknesses. Cells can be run out of order, so the notebook's state may not match what you see on the page. They are hard to test and awkward to review in Git. So here is the professional pattern: explore in a notebook, and once some code is stable, move it into a Python module with tests. The notebook then imports from that module. You will see this pattern throughout the programme.

*On screen: a red warning box with the words "A key is like a password that can spend money."*

Later in this module you will call a language model through an API. To do that you need an API key. I want to be very clear about this: an API key is like a password that can spend money. Anyone who has your key can run requests on your account, and you pay for them.

So a key must never be written in your code and must never be committed to Git. Keys pushed to public repositories are found by automated scanners within minutes. This is not a rare event.

*On screen: a .env file being created, followed by the .gitignore file with .env added to it.*

Instead, store the key in an environment variable. The simplest approach on your own machine is a file named .env in your project folder, containing one line: the variable name, ANTHROPIC_API_KEY, an equals sign and your key. Then add .env to your .gitignore file so Git never tracks it.

Check that it worked: run git status and make sure .env does not appear in the list of files to commit. If it does, stop and fix your .gitignore before doing anything else.

The SDK reads the key from the environment automatically, so your code never contains it. When you deploy an application later, you set the same environment variable in your hosting platform's settings instead of using a file.

*On screen: a checklist: project created, libraries added, lock file committed, notebook running, .env ignored.*

Before moving on, check each item on this list. Your project exists. Your libraries are installed. Your lock file is committed. Jupyter runs and you can execute a cell. And your .env file exists and is ignored by Git.

If any step failed, the troubleshooting section of the lesson notes covers the common problems, such as the uv command not being found after installation. Get this working now, because every lesson from here on assumes it.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: an image broken into a grid of pixel numbers, then a list of numbers labelled embedding, then a grid labelled model weights.*

Almost every AI library is built on NumPy. Images, text embeddings and the weights inside a neural network are all, underneath, arrays of numbers. If you are comfortable with NumPy, a great deal of AI code becomes much easier to read and debug.

*On screen: a Python list and a NumPy array side by side, with the array shown as a compact block of memory.*

A NumPy array stores numbers of one type, packed together in a compact block of memory. That is different from a Python list, which can hold anything and stores each item separately. Because the array is compact and uniform, NumPy can run operations on the whole array at once using fast compiled code.

This is called vectorisation. Instead of writing a loop that visits each number, you write one expression that applies to all of them. It is shorter to read and often a hundred times faster.

*On screen: the first part of the demonstration code, creating an array of prices and printing its shape.*

Let us look at the code. We import numpy as np, which is the universal convention. We create an array of five prices with np.array. Now we print the array's shape. It is a tuple containing one number: five. That means one dimension with five elements.

Next we create a table of customers: three customers, each with three features, such as age, annual spend and number of visits. Its shape is three by three. If we had a hundred customers, the shape would be one hundred by three.

*On screen: the word shape in large type, with three example shapes underneath.*

I want you to build a habit right now. Whenever something goes wrong in AI code, print the shape. A large share of bugs in machine learning are shape mismatches: you passed a single row when the function expected a table, or a table with the columns and rows swapped. Checking shape takes one second and finds the problem immediately.

*On screen: indexing and slicing examples, with the selected elements highlighted in the array.*

Now indexing and slicing. Square brackets select elements. Prices with zero in brackets gives the first price. Prices with a slice, one colon three, gives the second and third prices. Remember that the end of a slice is not included.

For a two-dimensional table, you give a row and a column separated by a comma. The first row, all columns. All rows, the second column. That second pattern, a colon followed by a column number, is how you pull a single feature out of a dataset, and you will use it constantly.

*On screen: a boolean mask applied to the prices array, keeping only the values above a threshold.*

You can also select with a condition. Write prices greater than one hundred, and NumPy gives you an array of true and false values, one for each price. Use that inside the brackets, and you get only the prices above one hundred. This is called boolean masking, and it is how you filter data without a loop.

*On screen: a VAT multiplication applied to every price at once, with arrows showing the single number stretching across the array.*

Finally, broadcasting. Broadcasting lets NumPy combine arrays of different shapes in sensible ways. The simplest case is multiplying an array by a single number. Prices multiplied by 1.15 adds fifteen per cent VAT to every price in one line. The single number is stretched across the whole array.

It works for more complex shapes too. If you have a table of customers and an array containing the average of each column, subtracting one from the other subtracts each column's average from every value in that column. That is the first step of standardising data, which you will do often in AI 03.

*On screen: a timing comparison between a Python loop and the vectorised version, showing the large difference.*

To show you why this matters, the demonstration times two versions of the same calculation on a million numbers: one with a Python loop and one vectorised. The vectorised version is dramatically faster. When you work with real datasets, that difference is the gap between waiting a fraction of a second and waiting a minute.

In the exercise you will practise creating arrays, checking shapes, filtering with masks and using broadcasting. Remember the habit: when in doubt, print the shape.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a DataFrame displayed as a table with labelled columns and a numbered index.*

Pandas is the library you will use most for working with tabular data. It provides the DataFrame: a table with labelled columns, built on top of NumPy. In this lesson you will load, inspect, clean and summarise a real-looking sales dataset.

*On screen: the first lines of the demonstration code, reading a CSV file and calling head.*

The first steps with any dataset are always the same, so make them a routine.

Load it. Read the CSV file into a DataFrame with pd.read_csv.

Look at it. Call head to see the first five rows. Do the columns make sense? Do the values look like what you expected?

Check the types. Call info. This shows every column, its data type and how many non-missing values it has. Here is our first discovery: the price column has the type object, which means Pandas is treating it as text. That is because some prices are written as "R1,200", with a currency symbol and a comma.

Summarise. Call describe for numeric columns. You get the count, mean, minimum, maximum and quartiles. Look at the minimum quantity: it is negative. That is suspicious, and we note it.

Count missing values. Call isna followed by sum. This gives the number of missing values per column. The region column has several gaps.

*On screen: a list titled Cleaning plan, with each problem from the inspection written as a step.*

Those few commands answer most of the first questions about a dataset. Now we clean.

Remove exact duplicates with drop_duplicates. Print the number of rows before and after, so you know how many were removed.

Convert text prices to numbers. We remove the "R" and the commas using string replacement, then convert the column with pd.to_numeric. Check the type again with info. Now it is a number.

Standardise categories. The region column has "Gauteng", "GP" and "gauteng " with trailing spaces. We strip spaces, convert to a consistent case and map abbreviations to full names.

*On screen: three options for missing values: drop, fill and flag, with an example of each.*

Then decide what to do with missing values. You have three main options. Drop the rows. Fill them with a sensible value, such as the most common region or the median price. Or keep the rows and add a column that flags the value as missing, so later analysis can treat those rows separately.

There is no universally correct choice. It depends on the problem. If only a handful of rows are missing a region and the region matters for your analysis, dropping them may be fine. If a third of the rows are missing it, dropping them would throw away too much data and might bias the result.

What matters is that you make the decision deliberately and record why. Write a short comment or a note in your report: "Dropped 12 rows with missing region, 0.4 per cent of the data, because region is required for the regional analysis." Someone reviewing your work, including you in six months, will need that explanation.

*On screen: a groupby result showing total sales by region, then average order value by month.*

Finally, summarise with groupby. Groupby splits the data into groups, applies a calculation to each group and combines the results.

Group by region and sum the sales to get total sales per region. Group by month and take the mean to get the average order value per month. Group by customer segment and count to see how many customers are in each.

These summaries answer real business questions, and they are often the first useful output of a data project. Before anyone builds a model, someone usually asks: what are our sales by region? You can now answer that in one line.

*On screen: the cleaning steps collected into a single function named clean_sales.*

One last professional habit. Once your cleaning steps work, collect them into a function, such as clean_sales, that takes the raw DataFrame and returns the clean one. Then you can run it again when new data arrives, test it and reuse it in your module project. Cleaning code that only exists as scattered notebook cells is fragile. Cleaning code in a function is an asset.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: four chart types in a grid: a line chart, a bar chart, a histogram and a scatter plot.*

A good chart answers a specific question. A poor chart shows data without a point. In this lesson you will learn to choose the right chart for a question, build the four most useful chart types with Matplotlib and use charts to find problems that summary numbers hide.

Here is the first rule: before you plot anything, say what the question is. Not "let us look at the sales data", but "how did monthly sales change over the year?" or "which region sells the most?" The question tells you which chart to use.

*On screen: a line chart of monthly sales, with the question written above it.*

Use a line chart for change over time. Monthly sales, daily website visits, weekly support tickets. The horizontal axis is time, and the line shows the trend. Lines work because our eyes follow them naturally and pick up rises, falls and seasonal patterns.

*On screen: a bar chart comparing total sales across five regions.*

Use a bar chart to compare categories. Sales by region. Tickets by topic. Revenue by product. Each category gets a bar, and the length shows the value. Sort the bars from largest to smallest unless the categories have a natural order, because a sorted bar chart answers "which is biggest?" at a glance.

*On screen: a histogram of order values, showing most orders clustered at lower values with a long tail.*

Use a histogram to see how values are distributed. A histogram splits a numeric column into ranges, called bins, and shows how many values fall in each. A histogram of order values might show that most orders are small, with a long tail of a few very large ones. That shape tells you whether the average is a useful summary, and it often shows you something you did not expect.

*On screen: a scatter plot of advertising spend against sales, with a rising pattern.*

Use a scatter plot to see the relationship between two numbers. Each point is one row. Plot advertising spend against sales, and you can see whether higher spend goes with higher sales. A scatter plot is often the first thing to draw before building a regression model, because it shows whether there is any pattern to learn.

*On screen: a histogram of customer ages with a tall spike at zero.*

Visualisation is also a debugging tool, and this is where many beginners miss its value.

Look at this histogram of customer ages. There is a tall spike at zero. No real customers are zero years old. What happened is that a system filled missing ages with zero. If you had only looked at the average age, you would have seen a slightly low number and moved on. The histogram makes the problem obvious.

*On screen: a scatter plot with one point far away from all the others.*

Here is a scatter plot of order quantity against order value. Most points form a neat band, and one point sits far away on its own. That is an outlier. It might be a genuine bulk order or a data entry error, but either way you now know it exists and can investigate before it distorts a model.

*On screen: the Matplotlib demonstration code, with title, axis labels and units highlighted.*

Let us walk through the code. We import matplotlib's pyplot module as plt. For the line chart, we call plt.plot with the months and the sales. Then we add a title, label the horizontal axis "Month" and the vertical axis "Sales in rand", and call plt.show.

The bar chart uses plt.bar, the histogram uses plt.hist with a number of bins, and the scatter plot uses plt.scatter. The structure is the same each time: create the chart, then label it.

*On screen: a badly labelled chart and the same chart properly labelled, side by side.*

That brings us to the final rule. Label every axis, include units and give each chart a title that states what it shows. Compare these two charts. The first has no title and its axes say "x" and "y". The second says "Monthly sales, January to December 2026", with axes labelled "Month" and "Sales in rand". Only the second can be pasted into a report and understood.

If a chart needs a paragraph of explanation before anyone understands it, it has not done its job. In the exercise, you will build each of the four chart types for the sales dataset you cleaned in the previous lesson, and write the question each one answers above it.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a single neuron drawn as a circle, with three input arrows, each labelled with a weight.*

Neural networks power image recognition, speech recognition, translation and the language models you will build with later in this programme. In this lesson we look at how they work at a high level. You do not need any maths beyond multiplication and addition to follow it. AI 04 covers the details properly.

A neural network is a function. It takes numbers in and gives numbers out. Inside, it is made of many small, simple units called neurons, arranged in layers.

*On screen: the neuron's calculation shown step by step: inputs multiplied by weights, added together with a bias, then passed through a curve.*

Let us look at one neuron. It receives several inputs, which are numbers. Each input has a weight, which is also a number. The neuron multiplies each input by its weight and adds the results together. Then it adds one more number, called the bias.

If we stopped there, a neuron would just be a weighted sum, and a network of weighted sums can only learn straight-line relationships. The world is not made of straight lines. So the neuron passes its result through an activation function. An activation function bends the output. A very common one, called ReLU, simply turns any negative number into zero and leaves positive numbers alone. That small bend, repeated across many neurons, lets the network learn curved and complicated patterns.

*On screen: a network with an input layer, two hidden layers and an output layer, with connections between every neuron in neighbouring layers.*

Now arrange neurons into layers. The first layer receives the input. For an image, that is the pixel values. For a house price model, that is the features. The layers in the middle are called hidden layers. Each hidden layer takes the outputs of the previous layer and transforms them. The final layer is the output layer, which produces the prediction: a price, a probability or a category.

What do the hidden layers learn? In image networks, early layers tend to learn simple things, such as edges. Later layers combine edges into shapes and shapes into objects. Nobody programs that. It emerges from training.

*On screen: a loss value shown as a number that decreases as a training loop runs.*

So how does training work? We start with random weights, which means the network's predictions are nonsense. We show it a batch of training examples and measure how wrong its predictions are using a loss function. The loss is a single number: high when the predictions are bad, low when they are good.

Then comes the clever part. Using a method called backpropagation, the network works out, for every single weight, whether nudging that weight up or down would reduce the loss. It then nudges every weight a tiny amount in the helpful direction. That is gradient descent.

One nudge does very little. But the process repeats, thousands or millions of times, over many batches of data. Gradually the loss falls and the predictions improve.

*On screen: a hillside with a ball rolling down into a valley, labelled loss.*

A useful picture is a ball on a hilly landscape, in fog. The height is the loss. You cannot see the bottom of the valley, but you can feel which way the ground slopes under your feet. So you take a small step downhill, feel the slope again and take another step. Gradient descent is exactly that, in a landscape with millions of dimensions, one for each weight.

*On screen: the TensorFlow Playground website with a circular dataset.*

Let us see it happen. This is TensorFlow Playground, a free website that trains a small network in your browser. The dataset is two groups of points: one group in a circle in the middle and the other in a ring around it.

First I try a network with no hidden layers. Press play. It can only draw a straight line, so it fails: there is no straight line that separates a circle from a ring.

Now I add one hidden layer with four neurons and press play again. Watch the background colours. The boundary bends, and within a few seconds it forms a rough circle around the inner points. More neurons gave the network more capacity to learn a curved pattern.

*On screen: a comparison of a small network with hundreds of weights and a modern model with billions.*

That playground network has a few dozen weights. Modern networks have millions, and large language models have billions. Each weight must be adjusted during training, using a great deal of data, so that the network learns real patterns instead of memorising. That is why deep learning needs large datasets and specialised hardware, and why training a large model from scratch is something only a few organisations do.

As an AI engineer, you will mostly use networks that others have trained. But understanding what is inside them helps you reason about why they fail, why they cost what they cost and what they can and cannot learn.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a sentence being written one piece at a time, with a list of possible next words and their probabilities shown at each step.*

You have almost certainly used a chat assistant built on a large language model. In this lesson you will learn what such a model actually does, what tokens and context windows are and how these models are trained. This understanding will shape every design decision you make when you build with them.

A large language model, or LLM, is a neural network trained on a very large amount of text to do one thing: predict the next piece of text.

Give it the beginning of a sentence, such as "The capital of France is", and it predicts what is likely to come next. It produces a score for every possible next piece, picks one, adds it to the text and repeats. Word by word, or more precisely token by token, it builds a response.

That may sound too simple to explain what these systems can do. But to predict text well across billions of documents, a model has to absorb a great deal about grammar, facts, reasoning patterns and how people write about almost every topic. Prediction at that scale turns out to be remarkably powerful.

*On screen: a tokeniser visualiser splitting a sentence into coloured chunks.*

Let us look at tokens. A token is a chunk of text, often a whole word, sometimes part of a word, sometimes a punctuation mark. Common English words are usually a single token. Rare or long words are split into several pieces.

The model never sees letters or words directly. It sees a sequence of tokens. It reads your input as tokens and generates its answer token by token.

*On screen: the same idea written in English, isiZulu and Python code, with the token count shown beneath each.*

Tokens matter for a practical reason: you pay for them, and limits are measured in them. Let us compare three texts of similar length. An English paragraph, the same paragraph in isiZulu and a short Python function.

The token counts are different. Languages that appeared less often in the training data are usually split into more, smaller tokens, so the same meaning costs more tokens. Code has its own patterns too. When you estimate the cost of an application that serves users in several languages, you need to account for this, and you should measure it on your own text rather than assuming.

*On screen: a long horizontal bar representing the context window, divided into sections for system instructions, documents, conversation history and the answer.*

Every model has a context window. This is the maximum amount of text, measured in tokens, that the model can consider at once. Everything counts toward it: your instructions, any documents you include, the conversation so far and the answer the model generates.

Modern context windows are large, often hundreds of thousands of tokens. But they are not unlimited, and filling them costs money and time. Much of AI application engineering is deciding what goes into the context window for each request. You will spend a whole module, AI 07, on retrieving the right information to put there.

*On screen: a diagram of two training stages: pre-training on broad text, then instruction tuning with examples and feedback.*

Now, how is a model like this built? Training happens in stages.

The first stage is pre-training. The model learns to predict the next token on a vast amount of text. This gives it broad knowledge of language and the world. But a model that has only been pre-trained is not a helpful assistant. Ask it a question and it might continue with more questions, because that is what text on the internet often does.

The second stage teaches it to be an assistant. The model is trained further on examples of good responses to instructions, and on feedback from people who compare responses and say which is better. This teaches it to follow instructions, to be helpful and to decline harmful requests. The details vary between providers, but the shape is similar.

*On screen: the phrase "likely text, not looked-up facts" in large type.*

Here is the most important consequence for an engineer. A language model generates likely text. It does not look up facts in a database. Most of the time, likely text and correct text are the same. But not always.

When the model lacks the information, or when a question pushes it to be very specific, it can produce a confident, fluent statement that is simply wrong. An invented reference. A made-up policy. A plausible but false number. This is called hallucination, and we will study it in lesson 15.

You cannot remove this behaviour by asking nicely. You design around it: give the model the information it needs, check its outputs and keep people involved where errors would matter. Much of this programme teaches you exactly how to do that.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a diagram of your program sending a request over the internet to a model provider, and a response coming back.*

This is the lesson where you write code that talks to a language model. By the end, you will have sent a request from Python, read the response, recorded the cost and handled errors properly.

First, the big picture. You do not run the model on your laptop. The provider runs it on their infrastructure. Your program sends a request over HTTP to the provider's API, and the API sends back a response. From your program's point of view, a language model is a web service.

*On screen: the terminal, showing uv add anthropic, then the .env file from lesson 7 with the key hidden.*

We use the Anthropic Python SDK. You added it to your project in lesson 7. The SDK reads your API key from the ANTHROPIC_API_KEY environment variable automatically. That means the key never appears in your code. If you set up your .env file earlier, you are ready.

*On screen: the demonstration code, with each part of the request highlighted in turn.*

Let us read the code together. We import anthropic and create a client. Notice that we pass no key. The client finds it in the environment.

Then we call client.messages.create. A request has a few essential parts.

The model name says which model to use. The lesson notes give the current recommended model. Model names change over time, so keep the name in one place in your code, such as a constant or a setting, rather than scattered across files.

max_tokens sets the maximum number of tokens the model may generate in its answer. It is a safety limit on length and cost.

The system prompt sets the role and the rules for the conversation. Here we say the assistant helps a small hardware store answer customer questions, keeps answers short and says when it does not know.

And messages is the conversation itself: a list of messages, each with a role, user or assistant, and content. For a single question, it is one user message.

*On screen: the printed response object, with the content, stop reason and usage fields highlighted.*

Now the response. It contains three things you should always look at.

The content is a list of blocks. For a simple text answer, we loop through the blocks and print the text of each text block. You will meet other kinds of blocks, such as tool calls, in AI 06, which is why the content is a list rather than a single string.

The stop reason tells you why the model stopped. "end_turn" means it finished naturally. "max_tokens" means it hit your length limit and the answer is probably cut off. Always check this, because a truncated answer can look complete at first glance.

The usage record tells you how many input tokens and output tokens the request used. Those numbers determine the cost.

*On screen: a small log line printed after each request, showing tokens and an estimated cost.*

Log usage from the start, even in your first experiments. Write a small function that records the input and output tokens for every request, and multiplies them by the current prices to estimate the cost. Engineers who ignore cost until an application is in production get unpleasant surprises, often in the form of a large bill caused by a loop that ran far more times than expected.

*On screen: the error handling code, catching API errors and printing a friendly message.*

Finally, errors. Network calls can fail. The provider might be busy, your connection might drop or your key might be wrong. The SDK automatically retries some temporary errors, such as rate limits and server overload, a few times with a delay. But some errors will still reach your code.

So wrap the call in a try block. Catch the SDK's API error types. For an authentication error, tell the user to check their key. For a rate limit or overload error that persists after the retries, show a message saying the service is busy and to try again shortly. Never show a raw stack trace to a user, and never let an unhandled error crash your application.

*On screen: a checklist: key from environment, model name in one place, stop reason checked, usage logged, errors handled.*

Let us recap the checklist. The key comes from the environment. The model name lives in one place. You check the stop reason. You log usage. You handle errors.

In the exercise, you will extend this script into a small command-line assistant that answers questions about a fictional shop, logs the cost of each request and prints a running total when you quit.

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

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: two prompts side by side. On the left: "Write a product description." On the right: a detailed prompt with audience, task, constraints and format.*

A prompt is a specification. That is the most useful way to think about it. The model cannot read your mind, so whatever you leave unsaid, it will fill in with its own guess. In this lesson you will learn to write clear prompts and, just as important, to improve them with evidence instead of guesswork.

Imagine handing a task to a capable new colleague on their first day. They are smart, but they know nothing about your business, your customers or what you mean by "good". What would you tell them? Write that.

*On screen: the four parts of a good prompt listed: context, task, constraints and format.*

A good prompt usually covers four things.

Context. Who is the audience, and why does the task matter? "This description will appear on the product page of a hardware store whose customers are mostly home DIY enthusiasts and small contractors."

The task. Say exactly what to produce. "Write a product description for the item below."

Constraints. Length, tone and anything to avoid. "Between 60 and 90 words. Practical and plain, not salesy. Do not invent specifications that are not in the product data."

Format. What should the output look like? "Return only the description as plain text, with no heading."

*On screen: an example input and output pair placed inside the prompt.*

Examples are powerful. Often, showing one or two examples of an input and the output you want works better than a long description of the style. The model picks up the length, structure and tone from the example. Choose examples that are representative, and if you give more than one, make them varied, so the model does not copy one example too closely.

*On screen: a table with five products as rows and three prompt versions as columns.*

Now the most important part of the lesson: treat prompting as engineering.

The beginner's approach is to try a prompt on one input, look at the result, tweak the wording, try again on the same input, and stop when that one result looks nice. The problem is that a change that fixes one case can quietly break another. You will not notice until a customer does.

The engineering approach is different. Keep a small set of test inputs, chosen to be realistic and varied, including awkward cases. Every time you change the prompt, run it against all of them and compare the results side by side.

*On screen: version one of the prompt and its five outputs, with problems marked.*

Let us do exactly that. We have five products from the hardware store: a cordless drill, a tin of paint, a pack of screws, a garden hose and a safety helmet.

Version one of the prompt simply says, "Write a product description for this product." Look at the outputs. They vary wildly in length. Two of them invent features, such as claiming the paint is waterproof when the product data says nothing about it. One reads like an advertisement full of exclamation marks.

*On screen: version two, with the added audience and constraints, and its outputs.*

Version two adds the audience, a word limit and the instruction not to invent specifications. Now the lengths are consistent and the invented claims are gone. But the screws description is awkward, because there is very little product data, and the model pads it with filler.

*On screen: version three, with an example and guidance for sparse data, and its outputs.*

Version three adds one example of a good description and a line saying that when product data is limited, a shorter description is fine. Now all five outputs are usable.

We record the three versions and their results in a table. That table is evidence. If someone asks why the prompt says what it says, you can show them.

*On screen: a prompts folder in a Git repository, with a commit history.*

Finally, prompts belong in version control, like code. Store them in files, not buried in strings across your application. Commit changes with messages explaining why you made them. When something goes wrong in production, you will want to know exactly which prompt was running and what changed.

In the exercise, you will take a deliberately weak prompt for summarising customer reviews, build a test set of six reviews and improve the prompt in at least three recorded iterations.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a confident chat answer citing a policy document, with the citation crossed out and the words "this document does not exist".*

Every AI system makes mistakes. That is not a reason to avoid AI. It is a reason to understand exactly how it fails, so you can design around those failures. In this lesson we cover three of the most important limitations: hallucination, bias and uncertainty, and the practical mitigations for each.

*On screen: three examples of hallucination: an invented citation, a made-up refund policy and a wrong figure.*

Start with hallucination. A hallucination is output that is fluent and confident but false or unsupported by any source. The model invents a citation to a paper that does not exist. It describes a refund policy your company never had. It gives a specific number that is simply wrong.

Remember from lesson 12 why this happens. A language model generates likely text. When it has the relevant information, likely text is usually correct. When it does not, it can still produce text that sounds right, because sounding right is what it was trained to do.

Hallucination is more likely in two situations: when the model lacks the information, such as private company details it never saw in training, and when a question pushes it to be very specific, such as asking for exact dates, figures or names.

*On screen: the demonstration, showing a question about a fictional company's returns policy asked twice.*

Let us see this. We ask a model about the returns policy of a fictional company, Mthembu Hardware, which does not exist anywhere online. In the first request, we give it no information. The answer may well be a confident, reasonable-sounding policy: thirty days, receipt required, and so on. Every detail is invented.

In the second request, we include the actual policy text in the prompt and tell the model to answer only from it. Now the answer matches the policy, and when we ask about something the policy does not cover, it says it does not know. That second approach is called grounding, and it is one of the most effective mitigations you have.

*On screen: three sources of bias: data, labels and design choices.*

Next, bias. Bias in AI means the system performs differently, and often unfairly, for different groups. It enters in several ways.

Through data. A hiring model trained on years of past hiring decisions will learn the patterns in those decisions, including any historical discrimination. If one group was rarely hired in the past, the model may learn to rank them lower.

Through labels. If the people who labelled the training data held consistent assumptions, the model learns those assumptions.

Through design choices. A system tested mainly on English may work poorly for isiXhosa or Afrikaans speakers. A face detection system tested mainly on one skin tone may miss others. Nobody intended it, but nobody checked either.

*On screen: a model's output with a confidence score that looks precise but is not well calibrated.*

Then uncertainty. Models often do not know what they do not know. A classifier can give a high confidence score to a wrong answer. A language model can sound equally certain whether it is right or wrong. You cannot judge reliability by tone.

*On screen: a list of mitigations, each with a small icon.*

So what do we do? Here are the practical mitigations.

Ground the model in trusted documents, so it answers from real information.

Instruct it to say when it does not know, and test that it actually does.

Check outputs with rules or a second step. If the answer must contain a price, check the price against your database.

Test on diverse inputs: different languages, different customer types, unusual cases. Measure performance separately for each group, not just overall.

Keep a human in the loop for decisions that affect people, such as credit, hiring, medical advice or anything with legal consequences.

*On screen: the sentence "No mitigation removes the risk entirely."*

No mitigation removes the risk entirely. Grounded models can still misread a document. Tested systems can still meet a situation the tests missed. So be honest with users. Tell them when they are interacting with AI, tell them what it can get wrong and give them a way to reach a person.

You will build all of these mitigations properly in later modules: grounding in AI 07, evaluation and fairness testing in AI 09. For now, the habit to build is simple: whenever you see an AI output, ask how you would know if it were wrong.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: four words arranged in a square: fairness, transparency, accountability and privacy.*

Responsible AI is not a separate activity that happens after the real engineering is finished. It is part of building the system correctly, in the same way that security is. A system that works technically but harms the people it affects is a failed system. In this lesson we cover the principles and then build something practical.

*On screen: a loan approval chart showing different approval rates for two groups.*

Let us start with four principles.

Fairness asks whether the system treats people and groups equitably. If a loan model approves one group at a much lower rate than another with similar financial circumstances, that is a fairness problem, whatever the model's overall accuracy.

Transparency asks two questions. Do people know AI is involved? And can they understand the basis for decisions that affect them? A customer who is declined should be able to find out why, in terms they understand.

Accountability asks who is responsible when the system causes harm. "The algorithm did it" is never an acceptable answer. A named person or team must own each AI system, monitor it and respond when something goes wrong.

Privacy asks whether personal information is handled lawfully and respectfully. Privacy deserves extra attention, because AI systems are hungry for data.

*On screen: a form with many fields, most of them crossed out, leaving only the fields actually needed.*

Two privacy ideas will guide your work. The first is data minimisation. Collect and use only the personal information you actually need for the purpose. If your support assistant needs an order number to look up a delivery, it does not need the customer's ID number or date of birth.

The second is purpose limitation and consent. Use personal information only for the purpose people agreed to. If customers gave you their phone numbers for delivery updates, using those numbers to train a marketing model is a different purpose, and you would need a lawful basis for it.

*On screen: data flowing from your application to an external API, crossing a boundary labelled third party.*

Here is a point that many developers miss. When you send data to an external API, including a language model API, you are sharing it with a third party. That has consequences.

Before you build, check the provider's data terms: how long they keep requests, whether they use them for training and where the data is processed. Remove personal information you do not need before sending it. And tell your users, clearly, what happens to their data.

*On screen: the redaction code from this lesson's demonstration.*

Let us build something practical: a redaction function that masks personal information before text is sent to an API.

We write a function called redact. It uses regular expressions to find three kinds of information. South African ID numbers, which are thirteen digits. Phone numbers, in formats such as 082 555 1234 or with the plus 27 country code. And email addresses.

Each match is replaced with a placeholder, such as ID REDACTED, PHONE REDACTED or EMAIL REDACTED. The model still understands that the customer provided a phone number, but never sees the number itself.

*On screen: test messages and their redacted versions, including one case the function misses.*

Now we test it on sample messages, because a redaction function you have not tested is a false sense of security. A message with an email and a phone number: both masked. A message with an ID number in the middle of a sentence: masked. A message with a phone number written with dashes between the groups: our first version misses it. So we fix the pattern and add that message to the tests.

This is the right mindset. Redaction is never perfect. Names, addresses and account details in free text are much harder to detect reliably. So redaction is one layer of protection, alongside data minimisation, careful provider choice and clear communication, not a guarantee on its own.

*On screen: a decision about a person, with a button labelled "Request a human review".*

One final principle. When a system makes decisions about people, such as credit, hiring, insurance or access to services, those people should be able to ask for a human review. Automated decisions should not be the final word on things that significantly affect someone's life. In the next lesson, you will see that the law in South Africa and elsewhere increasingly requires exactly this.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a stack of documents labelled POPIA, the South African national AI policy framework and the EU AI Act.*

AI systems do not exist outside the law. Existing laws, such as privacy and consumer protection law, already apply to them, and new laws written specifically for AI are arriving. In this lesson you will learn how POPIA applies to AI in South Africa, how the EU AI Act classifies systems by risk and what documentation an organisation should keep.

Before we start, an important note. This lesson is not legal advice, and the law in this area is changing. Your professional duty as an engineer is to recognise when an AI feature raises legal questions and to involve the right people early. You do not need to be a lawyer. You do need to know when to call one.

*On screen: the conditions of POPIA listed, with the ones most relevant to AI highlighted.*

In South Africa, the Protection of Personal Information Act, POPIA, governs how personal information is processed. If your AI system processes personal information, POPIA applies.

Several of its conditions matter directly for AI work. Accountability: the organisation is responsible for compliance. Purpose specification: personal information must be collected for a specific, lawful purpose. Minimality: only information that is adequate, relevant and not excessive for that purpose. Security safeguards: the information must be protected. And openness: people must be told what is happening with their information.

Notice how closely these match the principles from the last lesson. Data minimisation is minimality. Purpose limitation is purpose specification.

*On screen: section 71 summarised in plain language.*

Section 71 of POPIA is especially relevant. It gives people protection against decisions that have legal consequences, or that affect them to a substantial degree, when those decisions are based solely on automated processing that profiles them, for example their creditworthiness or performance at work. There are exceptions, such as where appropriate safeguards are in place, including a chance for the person to make representations about the decision.

For an engineer, the practical message is clear. If your system makes significant decisions about people automatically, involve legal advice early, and design in human review and a way for people to respond.

*On screen: the phrase "check the current position" beside a calendar.*

South Africa has also published a national AI policy framework, and further regulation is being developed. For any real project, check the current position at the time you build. What was true when this lesson was recorded may have moved on.

*On screen: a pyramid with four levels: prohibited, high risk, limited risk with transparency obligations and minimal risk.*

Now the European Union's AI Act. Even if you work in South Africa, this matters, because it can apply to organisations outside the EU whose AI systems are used by people in the EU. Many South African companies serve European customers.

The AI Act takes a risk-based approach. Picture a pyramid.

At the top are prohibited uses, which are banned outright, such as certain kinds of social scoring and manipulative systems.

Below that are high-risk uses, such as AI used in hiring, credit scoring, education and access to essential services. These carry strict obligations: risk management, data quality, documentation, human oversight, accuracy and logging.

Then there are systems with transparency obligations. Chatbots, for example, must make it clear to users that they are interacting with AI, and certain AI-generated content must be labelled.

At the bottom are minimal-risk systems, such as spam filters, with no specific new obligations.

*On screen: five example systems placed onto the pyramid one by one.*

Let us classify five systems together. Pause after each one.

A spam filter: minimal risk.

A CV screening tool that ranks job applicants: high risk, because it affects access to employment.

A customer service chatbot: transparency obligations. Users must be told it is AI.

A credit scoring model: high risk, because it affects access to credit.

A recipe generator: minimal risk.

*On screen: a list of documents an organisation should keep for each AI system.*

Finally, documentation. Whatever the law requires in your situation, good practice is to keep a record for every AI system. What is its purpose? What data does it use, and where did that data come from? How was it evaluated, and what were the results, including results for different groups? What are its known limitations? Who owns it? How is it monitored, and how can people challenge its decisions?

That record helps you meet legal obligations, and it also helps your own team. In AI 09 you will write one of these, called a model card, for a system you have built.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: three overlapping circles labelled AI engineer, data scientist and machine learning researcher.*

You are training to become an AI engineer. In this lesson we look at what that role involves, how it differs from related roles and the lifecycle every AI feature follows. This lifecycle is the backbone of the rest of the programme.

An AI engineer builds production software that uses AI models. The focus is on delivering working, reliable, safe systems to real users. That means software engineering skills, such as APIs, testing, deployment and monitoring, combined with a solid understanding of how models behave and fail.

A data scientist focuses more on analysis and modelling: exploring data, testing hypotheses, building models and communicating findings to the business.

A machine learning researcher creates new methods: new architectures, training techniques and algorithms, often published as research papers.

In practice, these roles overlap a great deal, and job titles vary between companies. A small company might have one person doing all three. What matters is that you understand which skills each part of the work needs.

*On screen: a circular lifecycle diagram with seven stages.*

Now the lifecycle of an AI feature. Let us walk through it stage by stage.

Define the problem and the success measures. What exactly are we trying to achieve, and how will we know if we have succeeded? Not "use AI for support", but "reduce the time to first response on support tickets by half, without lowering customer satisfaction".

Check data and feasibility. Do we have the data we need? Is it good enough? Is AI even the right approach, or would rules do the job?

Build a simple baseline. Start with the simplest thing that could work, such as a few rules, a basic model or a single prompt. The baseline gives you something to measure improvements against.

Evaluate. Measure the baseline on a representative set of examples.

Iterate. Improve the approach, and evaluate again after each change.

Deploy with safeguards. Release it with limits, logging, human review where needed and a way to switch it off.

Monitor in production. Watch how it performs on real inputs over time, because the real world changes.

*On screen: the word evaluate highlighted at two points on the cycle, before and after deployment.*

Notice that evaluation appears twice: before deployment and again after it, through monitoring. This is one of the biggest differences between AI engineering and ordinary software engineering.

With ordinary code, you can often reason about correctness by reading the code and writing tests with exact expected outputs. AI behaviour is probabilistic. The same model can give different outputs for similar inputs, and you cannot prove it is correct by reading its weights. You measure it, on examples that represent the real world, and you keep measuring after release.

*On screen: the lifecycle applied to support ticket categorisation, with an artefact appearing at each stage.*

Let us walk through the lifecycle for a real feature: automatically categorising support tickets for an online shop.

Define: tickets should be tagged as delivery, returns, payment, product question or other, with at least ninety per cent accuracy, so agents can be routed correctly. The artefact is a one-page problem statement.

Check data: we have twelve thousand past tickets, but only three thousand were tagged by agents, and some tags are inconsistent. The artefact is a data quality report.

Baseline: a keyword rule set. Evaluated on two hundred carefully labelled tickets, it reaches seventy per cent accuracy. The artefact is the baseline results table.

Iterate: a language model with a clear prompt and category definitions reaches ninety-one per cent, and the remaining errors are mostly tickets that cover two topics. The artefact is an evaluation report with examples of failures.

Deploy: the model's tags go live, with low-confidence tickets sent to a human, and every prediction logged. The artefact is a deployment checklist.

Monitor: accuracy is checked weekly on a sample. The artefact is a dashboard.

*On screen: the programme map, with each module placed on the lifecycle.*

The rest of this programme follows this lifecycle. AI 02 to AI 04 cover data and models. AI 05 to AI 08 cover building applications, retrieval and agents. AI 09 covers evaluation, safety and production. Whenever you are unsure where a lesson fits, come back to this picture.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the phrase "It looks good" with a red line through it.*

"It looks good" is not an evaluation. It is an impression, usually formed from a handful of examples you happened to try. In this lesson you will learn to evaluate AI outputs properly: define what good means, build a set of examples and measure.

An evaluation has three parts: criteria that define good, a fixed set of examples to test on and a method of scoring each output against the criteria.

*On screen: a list of criteria for a summary task.*

Start with criteria. Be specific. For a task that summarises customer complaints, the criteria might be: covers the key points of the complaint; contains no facts that are not in the original; stays under eighty words; and states what the customer wants, such as a refund or a replacement.

Each criterion should be something two reasonable people would agree on when they look at an output. "Good tone" is hard to agree on. "Does not use exclamation marks and does not blame the customer" is much easier.

*On screen: a spreadsheet of evaluation examples, with a column marked difficult.*

Next, build an evaluation set: a collection of realistic inputs that represents what the system will face. Twenty to fifty examples is a good start for a small project.

Make sure it includes difficult and unusual cases, not just typical ones. For a ticket classifier, include tickets that mention two topics, tickets with spelling mistakes, very short tickets, tickets in another language and tickets that do not fit any category. These are exactly the cases where systems fail, and an evaluation set without them will flatter your system.

For tasks with a correct answer, such as classification, store the expected answer alongside each input. That lets you score automatically.

*On screen: the evaluation code from this lesson's demonstration.*

Let us look at the code. We have a list of twenty support tickets, each with the expected category. We loop through them, call our classifier for each one and compare its answer with the expected category. We count how many match and calculate accuracy.

But we do not stop at a single number. We also collect every failure, with the ticket, the expected category and the predicted category, and print them at the end. The failures are where the learning is.

*On screen: three kinds of checks: code checks, human review and model-based grading.*

Some criteria can be checked by code. Is the summary under eighty words? Count them. Is the output valid JSON? Try to parse it. Does it contain all the required fields? Check them. Code checks are fast, cheap and perfectly consistent, so use them wherever you can.

Other criteria need judgement. Does the summary capture the key point? Is the reply polite? For these, you need a human reviewer with a clear rubric, or a carefully designed model-based grader. A model-based grader is a language model that scores outputs against a rubric. It is useful, but it can be wrong in its own ways, so it needs its own checks against human judgement. You will build and validate graders in AI 09.

*On screen: a results summary reading "17 of 20 correct. All three failures are multi-issue emails."*

Finally, report the results as numbers and examples, including the failures. Compare these two reports.

The first says, "The classifier works well."

The second says, "17 of 20 correct, 85 per cent. All three failures were emails that raised two issues, such as a late delivery and a damaged item. The classifier chose only one."

The second report tells the team exactly what to improve. It also gives them a way to check whether the next version is genuinely better: run the same evaluation and compare.

*On screen: an evaluation set file being committed to Git next to the code.*

One more professional habit. Keep your evaluation set fixed and under version control. If you change the examples every time you test, you cannot compare versions. Add new examples deliberately, especially when you find a failure in real use, and note when you did.

In the exercise, you will build a twenty-example evaluation set for the prompt you improved in lesson 14, with at least five difficult cases, and report the results in exactly this format.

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

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the module project title, AI Opportunity Assessment, over an image of a small business shopfront.*

This is the workshop for your module project. In the project, you act as an AI engineer advising a small business on where AI would help and where it would not. In this session I will walk you through the brief, the deliverables and the rubric, and show you the structure of a strong submission.

*On screen: three business case cards: a hardware store, a catering company and a clothing retailer.*

You will choose one of the provided business cases. Each one comes with a description of the business, its main problems and a dataset. For example, the hardware store wants to reduce stock that sits on shelves for months, and it receives too many repetitive customer emails.

Your job has five parts. Analyse the business and its data. Identify the opportunities: where AI would help, where simple rules would do and where nothing should change. Choose one opportunity and build a small working prototype. Evaluate the prototype with a proper evaluation set. And write a recommendation backed by evidence.

*On screen: the lifecycle diagram from lesson 18, with the project tasks placed on it.*

Notice that this follows the lifecycle from lesson 18. Define the problem and success measures. Check the data and feasibility. Build a baseline. Evaluate. Recommend whether to deploy and with what safeguards.

You will use almost every lesson in this module. The approach selection from lesson 3. The data inspection and cleaning from lessons 6 and 9. Charts from lesson 10. Calling a model and writing prompts from lessons 13 and 14. Limitations, privacy and regulation from lessons 15 to 17. And evaluation from lesson 19.

*On screen: the rubric, with the judgement criterion highlighted.*

Now the rubric. The full rubric is in your project brief, so I will focus on what matters most.

The most important skill being assessed is judgement. A recommendation that a problem should be solved with simple rules instead of AI can earn full marks if it is well justified. In fact, if you recommend AI for every problem the business has, you will lose marks, because that is not good engineering advice.

The second most important thing is evidence. Every claim in your report should be backed by something: a chart, a data quality finding, an evaluation result or a clear argument. "The model performed well" earns little. "The model classified 46 of 50 emails correctly, and the four failures were all emails about two topics" earns a great deal.

The rubric also rewards honest treatment of risks, including privacy and fairness, and clear communication for a business owner who is not technical.

*On screen: the starter repository folder tree.*

Let me show you the starter repository. Clone it now and follow along.

The data folder contains the dataset for each business case. These are synthetic, made up for teaching, so you can share your work freely.

The notebooks folder has a template notebook with sections for loading, inspecting and visualising the data.

The prototype folder has a script stub with the model client set up, reading the key from the environment as you learned in lesson 7. You write the prompt and the logic.

The evaluation folder has an evaluation set template, with columns for the input, the expected output and notes. Fill it with at least twenty examples, including difficult ones.

And the report folder has the report template, with headings for the summary, the business problem, the data findings, the opportunities, the prototype, the evaluation, the risks and the recommendation.

*On screen: an example of a strong report structure, with a one-page summary at the front.*

A strong submission starts with a one-page summary that a busy business owner could read in two minutes: what you looked at, what you recommend and why. The detail follows. The prototype runs from the instructions in the README on the first try. The evaluation results include failures, not just successes. And the risks section names specific risks with specific mitigations, not generic warnings.

*On screen: the project timeline, with suggested milestones.*

Plan your time. A sensible split is a quarter of your time on understanding the business and the data, a quarter on the prototype, a quarter on evaluation and a quarter on the report. Many students spend most of their time on the prototype and rush the evaluation and report. Do not do that. The evaluation and the recommendation are where most of the marks are.

When you are ready, open the brief and choose your business case. Your AI tutor can help you think through the problem, explain concepts and review your reasoning, but the work you submit must be your own. Good luck.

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
