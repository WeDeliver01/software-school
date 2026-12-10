# AI 03: Machine Learning Engineering

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Intermediate · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Intermediate |
| Estimated duration | 5-6 weeks, 7-9 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, Pandas, scikit-learn, MLflow, FastAPI, Docker, pytest |
| Prerequisites | AI 01, AI 02 |
| Module project | Customer churn prediction service: from raw data to a monitored, containerised API |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 03 turns the theory of AI 02 into engineering practice. Students take tabular machine learning problems from framing to production: preparing features without leakage, choosing and tuning models, evaluating them with the right metrics, explaining and checking them for fairness, tracking experiments and serving them through a tested API with monitoring. The emphasis is on the habits that make ML systems trustworthy after the notebook is closed.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Frame a business problem as an ML task with a measurable success criterion and a baseline.
2. Explore data, engineer features and prevent data leakage.
3. Build reproducible preprocessing and modelling pipelines with scikit-learn.
4. Train, compare and tune linear models, decision trees and gradient-boosted ensembles.
5. Choose and interpret classification and regression metrics, including for imbalanced data.
6. Explain model behaviour and assess fairness across groups.
7. Track experiments and version models so any result can be reproduced.
8. Serve a model through a validated, tested API, and choose between batch and real-time inference.
9. Monitor a deployed model for data drift and performance decay, and define a retraining policy.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | The Machine Learning Project Lifecycle | Foundation · 35-45 minutes | `AI_ML_DATA_01` |
| 02 | Framing ML Problems and Success Metrics | Foundation · 45-55 minutes | `AI_ML_DATA_01` |
| 03 | Exploratory Data Analysis for ML | Data · 55-65 minutes | `AI_ML_DATA_01` |
| 04 | Feature Engineering | Data · 55-65 minutes | `AI_ML_DATA_01` |
| 05 | Missing Data, Categorical and Text Features | Data · 55-65 minutes | `AI_ML_DATA_01` |
| 06 | Splits, Validation and Data Leakage | Evaluation · 50-60 minutes | `AI_ML_DATA_01` |
| 07 | Baselines and Linear Models with scikit-learn | Modelling · 50-60 minutes | `AI_ML_MODELLING_01` |
| 08 | Decision Trees and Ensembles | Modelling · 60-70 minutes | `AI_ML_MODELLING_01` |
| 09 | Classification Metrics | Evaluation · 60-70 minutes | `AI_ML_EVALUATION_01` |
| 10 | Regression Metrics | Evaluation · 40-50 minutes | `AI_ML_EVALUATION_01` |
| 11 | Cross-Validation and Hyperparameter Tuning | Modelling · 55-65 minutes | `AI_ML_MODELLING_01` |
| 12 | Imbalanced Data | Evaluation · 45-55 minutes | `AI_ML_EVALUATION_01` |
| 13 | scikit-learn Pipelines | Modelling · 55-65 minutes | `AI_ML_MODELLING_01` |
| 14 | Model Interpretability | Evaluation · 50-60 minutes | `AI_ML_EVALUATION_01` |
| 15 | Fairness Assessment | Evaluation · 50-60 minutes | `AI_ML_EVALUATION_01` |
| 16 | Experiment Tracking and Reproducibility | MLOps · 50-60 minutes | `AI_ML_OPS_01` |
| 17 | Serving Models through an API | MLOps · 60-70 minutes | `AI_ML_OPS_01` |
| 18 | Batch and Real-Time Inference | MLOps · 40-50 minutes | `AI_ML_OPS_01` |
| 19 | Monitoring, Drift and Retraining | MLOps · 55-65 minutes | `AI_ML_OPS_01` |
| 20 | Module Project Workshop: Churn Prediction Service | Project · 90 minutes plus independent work | `AI_ML_OPS_01` |

## 4. Detailed instructional design

### Lesson 01: The Machine Learning Project Lifecycle

*Foundation · 35-45 minutes*

#### Learning objectives

Students should be able to:

- Describe the stages of an ML project from framing to monitoring.
- Explain why most ML effort goes into data and deployment rather than modelling.
- Identify the artefacts each stage produces.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a notebook with a high accuracy score, then a crack appears and the words "not a product" fade in.*

Welcome to AI 03, Machine Learning Engineering. In AI 01 and AI 02 you learned what models are and the mathematics underneath them. This module is about something different: turning a promising model into a reliable system that people can depend on.

Let us start with a blunt statement. A model in a notebook is not a product. A notebook can show that an idea works on historical data. It cannot score ten thousand customers every Monday, reject bad input, tell you when its predictions are going wrong or be rebuilt by a colleague when you are on leave. Machine learning engineering is the discipline that closes that gap.

*On screen: a circular lifecycle: frame, collect and prepare data, model, evaluate, deploy, monitor and retrain, with an arrow looping from monitor back to data.*

Here is the lifecycle you will follow in this module.

You frame the problem and define what success means. You collect and prepare data. You build models and evaluate them. You deploy the best one. You monitor it in production. And when monitoring shows that the world has changed, you retrain.

Notice the loop. Teams return to earlier stages all the time. Monitoring reveals that customer behaviour has drifted, which leads to new data, which leads to a new model. A project is never really finished. It is maintained.

*On screen: a large diagram of a production ML system, with a tiny box in the middle labelled model code, surrounded by much larger boxes for data collection, validation, features, serving, monitoring and configuration.*

Now look at this diagram of a real production machine learning system. The small box in the middle is the model code: the part most courses spend most of their time on. Around it are much larger boxes: data collection, data validation, feature computation, configuration, serving infrastructure, monitoring and the processes that tie them together.

In real projects, those surrounding parts take most of the effort, and they cause most of the failures. A model rarely fails because the algorithm was slightly wrong. It fails because a data source changed format and nobody noticed, because the features were computed differently in production than in training, or because nobody was watching when performance slowly declined.

That is why this module spends as much time on data, evaluation and operations as on modelling.

*On screen: a row of document icons, each labelled with an artefact name.*

Each stage of the lifecycle produces artefacts: things other people can inspect, review and rely on. This is what makes the work professional rather than personal.

Framing produces a problem statement. Data work produces a data report and a versioned dataset. Modelling produces an experiment log, where every training run is recorded. Evaluation produces a model card, which describes what the model does, how well and for whom. Deployment produces an API. And monitoring produces a dashboard.

You will produce every one of these in this module.

*On screen: the module project brief for a telecoms company, with each lifecycle stage matched to its artefact.*

Let me show you how this maps onto your module project. You will build a churn prediction service for a fictional telecoms company. Churn means customers cancelling their contracts.

At the framing stage, you will write a one-page problem statement: what exactly you are predicting, over what time window and who will act on the predictions.

At the data stage, you will produce a data report from your exploration and a cleaned, versioned dataset.

At the modelling stage, you will track every experiment in MLflow, so you can say exactly which settings produced which results.

At the evaluation stage, you will write a model card, including results for different customer groups.

At the deployment stage, you will serve the model through a FastAPI application packaged with Docker, and write a batch job that scores every customer weekly.

At the monitoring stage, you will build a simple drift report that compares new data with the training data.

*On screen: the words "repeatable, testable, explainable, monitored".*

By the end of the module, you will have built something that is repeatable, because anyone can retrain it with one command; testable, because it has automated tests; explainable, because you can say why it made a prediction; and monitored, because you will know when it stops working.

Those four properties are what separate machine learning engineering from machine learning experiments. Keep them in mind in every lesson that follows.

#### Visual direction

- Lifecycle loop diagram with stages lighting up in order and a feedback arrow from monitoring back to data.
- Proportional diagram of an ML system where the model is a small box surrounded by data, serving and monitoring components.
- Artefact shelf filling up with one document or file per stage.

#### Demonstration

Walk through the module project, churn prediction for a telecoms company, and name the artefact each stage will produce.

#### Practical exercise

For a fraud detection system at a small online shop, list each lifecycle stage, the artefact it produces and one risk at that stage.

#### Knowledge check

1. Why is a trained model in a notebook not yet a product?

2. Which stage often sends a team back to data collection?

3. Name three artefacts of an ML project.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It lacks reliable data pipelines, validation, serving, monitoring and retraining, which are needed for it to work consistently for users.
2. Monitoring, when it reveals drift or falling performance.
3. Any three of: problem statement, data quality report, versioned dataset, experiment log, model card, API, monitoring dashboard.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student maps lifecycle stages to artefacts and risks for a new case.

### Lesson 02: Framing ML Problems and Success Metrics

*Foundation · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Translate a business goal into a prediction target.
- Define offline metrics and business metrics, and how they relate.
- Decide whether ML is justified using a baseline.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the phrase "Reduce churn" in large type, then a full problem statement appearing beneath it.*

Machine learning projects fail most often not because of bad models but because the wrong problem was solved. In this lesson you learn to frame a problem precisely, define the right metrics and decide whether machine learning is justified at all.

"Reduce churn" is a goal. It is a perfectly good business goal, but you cannot train a model on it. Compare it with this: "Predict which customers will cancel in the next thirty days, so that the retention team can contact the five hundred most at-risk customers each week."

That second sentence is a machine learning problem. It tells you what to predict, over what time window, who acts on the prediction and how.

*On screen: four labelled boxes: target, window, actor and action.*

A good framing states four things.

The prediction target. Exactly what is being predicted? Here, whether a customer cancels.

The time window. Cancels when? Within thirty days of the prediction. Without a window, the target is ambiguous: every customer cancels eventually.

Who acts on the prediction. The retention team.

How they act. They call the top five hundred customers each week and offer them something to stay.

*On screen: a ranked list of customers, with a line drawn after position 500.*

The action matters more than people expect, because it decides which errors matter.

If the team can only call five hundred customers, then all that matters is how good the top five hundred are. Whether the model correctly ranks customer number twelve thousand is irrelevant: nobody will ever call them. So overall accuracy is not the right measure. What you care about is precision among the top five hundred: of the people we call, how many really were about to leave?

If the action were different, for example sending an automatic discount email to every customer above some risk level, the right metric would change too. Always ask: what will people do with this prediction?

*On screen: two columns: offline metrics, computed on historical data, and business metrics, tracked after launch.*

Define two kinds of metric.

Offline metrics are those you can compute on historical data before launch, such as recall or precision among the top five hundred. They tell you whether the model is any good at prediction.

Business metrics are those you track after launch, such as the churn rate among customers the team contacted, compared with similar customers who were not contacted. They tell you whether the whole system, model plus action, actually helps.

The two are related but not the same. A model can predict churn very well, and the retention calls can still fail to change anyone's mind. Good offline metrics are necessary, not sufficient.

*On screen: a simple rule, "usage dropped by more than half last month", next to a chart showing its precision.*

Now, before you build any model, build a baseline. A baseline is a simple approach that sets the bar. For churn, it might be a single rule: flag customers whose usage dropped by more than half last month. Or: flag customers whose contract ends in the next thirty days.

Evaluate the baseline with the same metric you will use for the model. Suppose the rule gets thirty per cent precision among its top five hundred. Now you know what the model must beat. If a model reaches thirty-two per cent, the extra complexity probably is not worth it. If it reaches fifty-five per cent, it clearly is.

The rule here is simple. If machine learning cannot clearly beat a simple baseline, do not ship machine learning. Ship the rule. It is cheaper, easier to explain and easier to maintain.

*On screen: three vague goals listed, each turned into a problem statement with target, window, action and metric.*

Let us practise with three vague goals.

"Reduce churn" becomes: predict cancellation within thirty days; the retention team calls the top five hundred each week; measure precision at five hundred.

"Speed up loan decisions" becomes: predict whether an application will be approved by an underwriter, so clear approvals can be fast-tracked while all others still go to a human; measure the share of fast-tracked applications that underwriters would have approved, which must be very high.

"Improve stock availability" becomes: predict the number of units of each product sold per store next week, so the buyer can set orders; measure mean absolute error in units, and track stockouts after launch.

In each case, notice how the action shapes the metric. In the exercise, you will write problem statements for three more goals from the module's business cases.

#### Visual direction

- Funnel from vague goal to precise ML problem statement with each clarifying question shown.
- Two-row table connecting offline metrics to business metrics with arrows.
- Bar chart comparing a rule baseline and a model, with the minimum useful improvement marked.

#### Demonstration

Rewrite three vague goals as ML problem statements: reduce churn, speed up loan decisions, improve stock availability. For each, identify the target, window, action and metric.

#### Practical exercise

Write a one-page problem framing for the module project, including the target definition, the action, an offline metric, a business metric and a rule-based baseline.

#### Knowledge check

1. What four elements should an ML problem framing include?

2. Why build a rule-based baseline first?

3. What is the difference between an offline metric and a business metric?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The prediction target, the time window, who acts on the prediction and how, and the metric that reflects that action.
2. It sets a reference point. If a model cannot beat a simple rule meaningfully, its extra cost and complexity are not justified.
3. An offline metric is computed on historical data before launch. A business metric measures real outcomes after the model is used.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student produces a framing with a precise target, action, metrics and baseline.

### Lesson 03: Exploratory Data Analysis for ML

*Data · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Profile a dataset systematically.
- Examine the target distribution and its relationship with features.
- Record findings that affect modelling decisions.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a dataset opened for the first time, with a checklist beside it.*

Exploratory data analysis, usually shortened to EDA, is how you learn what your data can and cannot support before you trust any model built on it. In this lesson you learn to do it systematically, to recognise warning signs and, most importantly, to turn what you find into decisions.

You did some exploration in AI 01. Now we make it methodical, because a careless exploration misses exactly the problems that sink projects later.

*On screen: the checklist expanding: size and types, missing values, feature distributions, target distribution, feature and target relationships, time patterns.*

Work through the data in a fixed order.

Size and types. How many rows and columns? What type is each column? Are numbers stored as numbers, and dates as dates?

Missing values. Which columns have gaps, and how many? Are the gaps random, or concentrated in certain months or customer groups?

Distributions of each feature. Histograms for numbers, counts for categories. Look for skew, spikes, impossible values and categories with very few rows.

The target distribution. For churn, what share of customers churned? If it is five per cent, you have an imbalanced problem, and that changes your metrics and methods. You will see how in lesson 12.

Relationships between features and the target. Does churn rate differ by contract type? By tenure? By number of support calls?

Time patterns. Does anything change over time: the churn rate, the volume of data, the meaning of a column?

*On screen: a bar chart of churn rate by contract type, with month-to-month contracts much higher than two-year contracts.*

Relationships with the target are where the most useful findings come from. Here, the churn rate for month-to-month contracts is many times higher than for two-year contracts. That is not surprising, but it confirms that contract type will be an important feature. And a box plot of tenure shows that churners have much shorter tenure on average. New customers leave more often.

*On screen: a feature with an almost perfect relationship to the target, highlighted in red with the word "suspicious".*

Now the warning signs. These are what separate a careful analyst from a careless one.

A feature that predicts the target almost perfectly. This feels like good news. It is usually bad news. Suppose a column called cancellation reason is filled in for ninety-nine per cent of churners and blank for everyone else. Of course it predicts churn: it is only recorded after the customer has cancelled. That information from the future is called leakage, and a model trained on it will look brilliant and be useless. We cover leakage properly in lesson 6.

Categories with very few rows. If one province has twelve customers, any churn rate you compute for it is unreliable.

Values that changed meaning over time. Perhaps a status code meant one thing before a system upgrade and another after it. A chart of each category's count by month often reveals this.

Duplicated customers. The same person appearing under several IDs inflates some patterns and, if they end up in both training and test data, makes your evaluation too optimistic.

*On screen: two notebook cells side by side, one with a chart and no comment, the other with a chart followed by a written decision.*

Here is the most important habit of this lesson. Write your findings down as decisions.

A notebook full of charts with no conclusions is not useful to anyone, including you next week. Compare these two. The first has a histogram of monthly charges and nothing else. The second has the same histogram, followed by a sentence: "Monthly charges are right-skewed. Use a tree model, or apply a log transform for linear models."

Every finding should end with what it means for the project. "Cancellation reason is only recorded after churn: exclude it." "Twelve per cent of tenure values are missing, all from accounts migrated in 2023: add a missing indicator and investigate the migration." "Churn rate is eleven per cent: use precision and recall, not accuracy."

*On screen: a short data report document with numbered findings and decisions.*

Those decisions become your data report, the first real artefact of the project. In the demonstration, we profile the telecoms dataset step by step with Pandas and Matplotlib and write a short report of eight findings, each with its decision. That report then guides everything that follows: feature engineering, model choice and evaluation.

In the exercise, you will do the same for a dataset from a different business case, and your report will be reviewed against the checklist.

#### Visual direction

- EDA checklist on screen, ticked off as each step runs.
- Churn rate by contract type as a bar chart, with the strong effect highlighted.
- A suspiciously perfect feature flagged with a warning icon.

#### Demonstration

```python
import pandas as pd
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=2000, n_features=6, n_informative=4, weights=[0.8], random_state=0)
df = pd.DataFrame(X, columns=[f"f{i}" for i in range(6)])
df["churned"] = y

print(df.shape)
print(df["churned"].value_counts(normalize=True).round(3))
print(df.describe().T[["mean", "std", "min", "max"]].round(2))
print(df.corr()["churned"].drop("churned").sort_values(ascending=False).round(3))
```

#### Practical exercise

Perform EDA on the telecoms churn dataset and write an EDA report with at least eight findings, each followed by the modelling decision it implies.

#### Knowledge check

1. Why examine the target distribution early?

2. What might a feature that predicts the target almost perfectly indicate?

3. Why should EDA findings be written as decisions?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It reveals class imbalance, which affects the choice of metrics, splits and models.
2. Data leakage, such as information recorded after the outcome occurred.
3. So the analysis directly informs modelling choices and can be reviewed and reproduced.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student's EDA report links each finding to a modelling decision.

### Lesson 04: Feature Engineering

*Data · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Create informative features from raw columns.
- Build time-based and aggregate features correctly.
- Explain why feature quality often matters more than model choice.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: raw columns on the left, such as signup date, monthly charges and a log of support calls, turning into engineered features on the right.*

Models only see the features you give them. A model cannot discover that a customer's usage has been falling if you only give it this month's usage. Turning raw data into informative features is often the biggest single lever on model performance, bigger than the choice of algorithm. In this lesson you learn the common techniques and one critical discipline.

*On screen: four categories of feature engineering, each with an example.*

Here are the techniques you will use most.

Ratios. Total charges divided by months of tenure gives average charges per month, which compares customers fairly regardless of how long they have been with the company.

Differences. This month's usage minus last month's usage shows change. A sudden drop in usage is often a stronger signal of churn than the usage level itself.

Counts and aggregates. Number of support calls in the last ninety days. Average monthly data use over the last three months. Number of late payments in the last year. These summarise a history of events into a single number per customer.

Date parts. Day of the week, month, whether a date is a public holiday. For a retailer forecasting demand, these are essential.

*On screen: a timeline with a vertical line labelled prediction date, the first of March, and events on both sides.*

Now the critical discipline. Time-based features must only use information that would have been available at the moment the prediction is made.

Suppose you predict churn on the first of each month. Then every feature must be calculated from data before that date. Support calls in the last ninety days means the ninety days before the first of March, not the ninety days before today, when you happen to be building the dataset.

This sounds obvious, but it is easy to get wrong. If you compute "support calls in the last ninety days" using today's date for every row in a historical training set, then for a customer who churned in March, the count might include angry calls made in April, after they had already decided to leave. The model learns from information it will never have in production.

This is called "as of" discipline. Every feature is computed as of the prediction date. It is the main defence against leakage in time-based features.

*On screen: the demonstration code building a feature table for a given prediction date, with a filter on event dates.*

In the demonstration, we write a function that takes a prediction date and returns a feature table. Inside it, every query filters events to those strictly before the prediction date. We compute support calls in the previous ninety days, usage change between the previous two months and tenure as of the prediction date.

Then we build training data by calling the function for several historical prediction dates, and attaching the label: did the customer churn in the thirty days after that date? This gives us many rows per customer, each a snapshot in time, all computed honestly.

We add a test that checks the rule directly: for a sample of rows, assert that no event used in the features has a date on or after the prediction date. A test like this catches the mistake permanently.

*On screen: a model's validation score with raw features, then a higher score with engineered features, then barely any difference between two algorithms on the engineered features.*

Why does feature quality often matter more than model choice? Look at these results. With only raw columns, logistic regression scores modestly. Add the engineered features, and the score rises substantially. Then compare logistic regression with a gradient-boosted model on the engineered features: the difference is much smaller than the gain from the features.

This pattern is common on business data. Better information beats a cleverer algorithm.

*On screen: a conversation between an engineer and a retention team manager, with a list of signals the manager watches.*

So where do good features come from? Domain knowledge is a feature engineer's best tool. Ask the people who run the business which signals they watch.

A retention team manager might tell you that customers who call about their bill twice in a month often leave, that customers who recently moved house are at risk and that a competitor's promotion in a particular area caused a wave of cancellations last year. Each of those is a feature idea that you would never find by staring at columns.

In the exercise, you will interview a classmate playing the role of a business manager, collect five feature ideas and implement three of them with correct as of logic and a test.

#### Visual direction

- Raw usage table transformed into engineered features with arrows showing each calculation.
- Timeline with a prediction date marker; data to the left is allowed, data to the right is crossed out.
- Model score improving more from new features than from switching algorithm.

#### Demonstration

```python
import pandas as pd

usage = pd.DataFrame({
    "customer_id": [1, 1, 1, 2, 2, 2],
    "month": pd.to_datetime(["2026-01-01", "2026-02-01", "2026-03-01"] * 2),
    "data_gb": [10.0, 9.5, 4.0, 3.0, 3.2, 3.1],
})
as_of = pd.Timestamp("2026-04-01")
hist = usage[usage["month"] < as_of].sort_values("month")
feat = hist.groupby("customer_id")["data_gb"].agg(last="last", mean_3m="mean")
feat["usage_drop_ratio"] = (feat["last"] / feat["mean_3m"]).round(3)
print(feat)
```

#### Practical exercise

Engineer at least six features for the churn dataset, including two time-window aggregates, and show their effect on a baseline logistic regression score.

#### Knowledge check

1. What does "as of" discipline mean in feature engineering?

2. Give two examples of engineered features for churn prediction.

3. Why consult domain experts when engineering features?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Every feature is calculated only from data available before the prediction time.
2. For example: change in usage over the last month, support calls in the last 90 days, charges per month of tenure or days since last top-up.
3. They know which behaviours signal the outcome and can suggest features the data alone would not reveal.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student engineers time-correct features and measures their effect.

### Lesson 05: Missing Data, Categorical and Text Features

*Data · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Choose imputation strategies and add missing indicators.
- Encode categorical features with one-hot and ordinal encoding.
- Turn short text into features with TF-IDF.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a dataset with three highlighted problem areas: blank cells, text categories and a free-text notes column.*

Real data is not ready for a model. It has gaps, it has categories written as text and it often has free-text fields full of useful information. In this lesson you learn how to handle all three, and one rule that applies to every transformation you will ever make.

*On screen: three options for missing values: drop rows, impute a value and let the model handle it, with a fourth box labelled add a missing indicator.*

Start with missing data. You have three main options.

Drop the rows. Simple, but you lose data, and if the rows are missing for a reason, you bias the result.

Impute a value. Replace the gap with the median for numbers, the most common value for categories or a constant such as zero or "unknown". This keeps the rows.

Let the model handle it. Some models, including scikit-learn's histogram-based gradient boosting, handle missing values natively, learning which way to send them at each split.

And here is a technique that often helps, whichever you choose: add a flag column that records whether the value was missing. Why? Because missingness itself can be informative. If customers who never gave a phone number churn more often, the fact that the number is missing is a signal. Imputing the gap with a median would hide that. The flag preserves it.

*On screen: a province column turning into nine new columns of zeros and ones.*

Next, categories. Models need numbers, so text categories must be encoded.

One-hot encoding creates one new column per category, containing a one if the row has that category and zero otherwise. A province column with nine values becomes nine columns. One-hot encoding suits categories with no natural order, such as province, payment method or product type. It does not pretend that Gauteng is somehow greater than the Western Cape.

*On screen: contract lengths of month-to-month, one year and two years mapped to the numbers zero, one and two.*

Ordinal encoding maps ordered categories to numbers that respect their order. Contract length, from month-to-month to one year to two years, can become zero, one and two. Use ordinal encoding only when the order is real.

Some categories have hundreds or thousands of values, such as a product code or a town. One-hot encoding would create an enormous number of columns, most of them almost empty. Common approaches are to group rare categories into "other", or to use target-aware encoding, which replaces each category with a statistic of the target for that category. Target-aware methods are powerful but easy to leak with, so use them carefully, always computed inside the training data.

*On screen: support call reasons in free text, such as "bill too high again" and "no signal at home", turning into a table of word weights.*

Now text. Short text fields, such as the reason a customer gave when calling support, can carry strong signals. "Bill too high again" and "thinking of switching" are very different from "how do I change my password".

A classic and effective way to turn short text into features is TF-IDF. It stands for term frequency, inverse document frequency. Each word gets a weight that is higher when it appears often in this text but rarely across all texts. Common words such as "the" and "my" get low weights. Distinctive words such as "switching" or "cancel" get high weights. The result is a numeric vector per text that a model can use.

TF-IDF ignores word order and meaning: "not happy" and "happy" share a word. In AI 05 to AI 07, you will use embeddings, which capture meaning much better. But TF-IDF is fast, transparent and often surprisingly good as a baseline.

*On screen: the rule written in large type: learn from training data only, then apply to validation and test.*

Here is the rule for every transformation in this lesson. Each one must be learned from the training data only, then applied unchanged to the validation and test data.

The median used for imputation is the median of the training data. The list of categories for one-hot encoding comes from the training data. The TF-IDF vocabulary and weights come from the training data. If you compute any of these on the full dataset before splitting, information from the test data leaks into training, and your evaluation is too optimistic.

*On screen: the demonstration code applying imputation, indicators, one-hot encoding and TF-IDF with fit on training data and transform on test data.*

In the demonstration, we apply each technique with scikit-learn. Notice the pattern: we call fit on the training data, and only transform on the test data. Then we deliberately break the rule, fitting the imputer on all data, and show how this slightly changes the results.

Doing all of this by hand for every column is tedious and error-prone. In lesson 13 you will learn pipelines, which enforce the rule automatically.

#### Visual direction

- Table with gaps filled by median imputation, and a new "was missing" column appearing.
- Province column expanding into one-hot columns.
- Support notes turning into a sparse TF-IDF matrix with distinctive words highlighted.

#### Demonstration

```python
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.DataFrame({
    "monthly_charge": [299.0, np.nan, 549.0, 199.0],
    "province": ["Gauteng", "Western Cape", "Gauteng", "KwaZulu-Natal"],
    "note": ["slow data speeds", "billing error again", "great service", "slow speeds and dropped calls"],
})
imp = SimpleImputer(strategy="median", add_indicator=True)
print(imp.fit_transform(df[["monthly_charge"]]))
enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
print(enc.fit_transform(df[["province"]]))
tfidf = TfidfVectorizer()
print(tfidf.fit_transform(df["note"]).shape, sorted(tfidf.vocabulary_)[:5])
```

#### Practical exercise

Prepare the churn dataset's missing values, categorical columns and support notes, justifying each choice in a short table.

#### Knowledge check

1. Why add a missing-value indicator?

2. When is one-hot encoding preferred over ordinal encoding?

3. Why must imputation values be learned only from the training data?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Whether a value was missing can itself carry information that predicts the target.
2. When categories have no natural order, such as province or payment method.
3. Using statistics from validation or test data leaks information and gives optimistic results.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student prepares mixed data types with justified choices.

### Lesson 06: Splits, Validation and Data Leakage

*Evaluation · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Create train, validation and test splits, including time-based and grouped splits.
- Identify common sources of leakage.
- Explain why the test set is used once.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a dataset divided into three blocks: training, validation and test.*

How you split your data determines whether your evaluation tells the truth. In this lesson you learn the three splits, how to choose a split that matches real use and how to recognise data leakage, which is the most common reason models that look excellent fail in production.

*On screen: each split labelled with its job: fit the model, compare and tune, final estimate once.*

Each split has one job.

The training set fits the model. The model learns its parameters from it.

The validation set compares models and tunes settings. You try logistic regression and gradient boosting, several feature sets, different depths of tree, and the validation scores tell you which works best.

The test set is held back and used once, at the end, to estimate how the chosen model will perform on new data.

*On screen: a random shuffle split next to a time-based split, with training months on the left and test months on the right.*

The way you split must match how the model will be used.

A random split shuffles all the rows and divides them. That is fine when rows are independent and the model will be used on data from the same period.

But most business models predict the future. The churn model trained in June will be used in July, August and September. So split by time: train on earlier months, validate on the following months and test on the latest months. This simulates real use. A random split would let the model learn from November to predict October, which it can never do in production. Time-based splits usually give lower scores than random splits. The lower score is the honest one.

*On screen: one customer with twelve monthly snapshot rows, some in training and some in test, with a red warning.*

Another case: grouped data. In lesson 4, we built training data with one row per customer per month. That means each customer appears many times. If you split randomly, the same customer can appear in both training and test. The model may recognise the customer, not learn general patterns, and the test score will be too high.

The fix is a grouped split: all rows for a customer go into the same split. scikit-learn's GroupShuffleSplit and GroupKFold do this.

*On screen: the word leakage, with three examples below it.*

Now leakage. Leakage is any way that information unavailable at prediction time reaches the model during training. Here are the three most common forms.

Features recorded after the outcome. You met this in lesson 3: a cancellation reason that only exists for customers who have already cancelled. Another example is an "account closed date" column.

Preprocessing fitted on all data. You met this in lesson 5: computing the imputation median, or the scaling statistics, on the full dataset before splitting.

Duplicates across splits. The same record, or the same customer, in both training and test.

All three create models that look excellent in evaluation and fail in production. And the failure is quiet. Nobody gets an error message. The model just performs worse than everyone expected.

*On screen: a validation score of 0.99 with the words "too good to be true?" beside it.*

A practical warning sign: a score that seems too good to be true usually is. If your churn model reaches 0.99 when everyone in the industry is happy with 0.80, do not celebrate. Investigate. Look at the most important features, as you will learn in lesson 14, and ask whether each one would really be available at prediction time.

*On screen: a test set locked in a box, with a single key labelled "use once".*

Finally, the discipline of the test set. Each time you look at the test score and change something in response, the test set becomes less trustworthy. You are slowly fitting your choices to it, and its score stops being an unbiased estimate.

So treat the test set as a final exam taken once. Do all your comparing and tuning on validation data. When you have chosen your final model, run it on the test set, record the result and report it, even if it is disappointing.

*On screen: the demonstration code with a random split, a time-based split and a grouped split, and their very different scores.*

In the demonstration, we evaluate the same model on the telecoms data three ways. A random split of all rows gives the highest score. A grouped split by customer gives a lower score. A time-based split, training on earlier months and testing on the latest, gives the lowest. The time-based score is the one closest to what the model will actually achieve, and it is the one you should report.

#### Visual direction

- Dataset bar split into train, validation and test with their roles labelled.
- Time-based split on a timeline, with a random split shown leaking future rows into training.
- Leakage detective board with three suspects: future features, global preprocessing, duplicate rows.

#### Demonstration

```python
import numpy as np
from sklearn.model_selection import GroupShuffleSplit, train_test_split

rng = np.random.default_rng(0)
customer_ids = rng.integers(0, 300, size=1200)        # customers appear several times
X = rng.normal(size=(1200, 4)); y = rng.integers(0, 2, 1200)

X_trval, X_test, y_trval, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)

gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=0)
train_idx, test_idx = next(gss.split(X, y, groups=customer_ids))
assert not set(customer_ids[train_idx]) & set(customer_ids[test_idx])
print(len(train_idx), len(test_idx))
```

#### Practical exercise

Review the provided notebook, which reports 99% accuracy, find the three leakage problems it contains, fix them and report the corrected performance.

#### Knowledge check

1. What is the purpose of the validation set?

2. When should data be split by time?

3. Give two common causes of data leakage.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To compare models and tune hyperparameters without touching the test set.
2. When the model will predict future outcomes, so evaluation reflects performance on later data.
3. Any two of: features recorded after the outcome, preprocessing fitted on all data, duplicates or the same entity across splits, target information encoded in identifiers.

**Competency:** `AI_ML_DATA_01`

**Evidence:** Student finds and fixes leakage and reports corrected performance.

### Lesson 07: Baselines and Linear Models with scikit-learn

*Modelling · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Use the scikit-learn fit and predict interface.
- Build dummy and logistic regression baselines.
- Interpret linear model coefficients and regularisation.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the scikit-learn logo above three words: fit, predict and predict_proba.*

In this lesson we start building models with scikit-learn. You will learn its common interface, build two baselines and learn to read the coefficients of a linear model and control its complexity with regularisation.

scikit-learn gives every model the same interface. You create the model. You call fit with the training features and labels. Then you call predict to get decisions, or predict_proba to get probabilities, on new data.

That consistency is one of scikit-learn's greatest strengths. Once you know the interface, you can swap logistic regression for a random forest or gradient boosting by changing one line, and everything else in your code stays the same.

*On screen: a dummy model that always predicts "stays", scoring 89 per cent accuracy.*

Start with the simplest possible model: a dummy classifier that always predicts the most common class. In our telecoms data, about eleven per cent of customers churn. So a model that always predicts "stays" is right eighty-nine per cent of the time.

Eighty-nine per cent accuracy, without learning anything at all. It never identifies a single churner, which makes it completely useless for the retention team. This is a reminder that accuracy alone can mislead, especially on imbalanced data, and that every model you build must be compared with this floor.

*On screen: logistic regression trained on standardised features, with its precision at 500 compared with the dummy and the rule baseline from lesson 2.*

Next, the standard first real model for classification: logistic regression. You built it from scratch in AI 02. Now you will use scikit-learn's version.

Logistic regression is fast, stable and hard to break, and it gives you a strong reference point. In the demonstration, we standardise the numeric features, one-hot encode the categories, fit logistic regression and compute precision among the top five hundred customers, the metric we chose in lesson 2. It comfortably beats the dummy model and the simple usage rule.

*On screen: a horizontal bar chart of coefficients, some pushing the churn probability up and some down.*

One of logistic regression's best properties is that you can read it. Each feature has a coefficient. Because we standardised the features, the coefficients are comparable: a larger coefficient, positive or negative, means a stronger effect on the prediction for a typical change in that feature.

Here, a month-to-month contract has a large positive coefficient: it pushes the churn probability up. Tenure has a negative coefficient: longer-standing customers are less likely to leave. The number of support calls is positive.

Be careful with interpretation. A coefficient shows how the model uses a feature, holding the others fixed. It does not prove that the feature causes churn. And if two features are strongly correlated, their coefficients can be unstable and hard to interpret individually.

*On screen: coefficients shrinking towards zero as a slider labelled C moves to smaller values.*

Now regularisation. A model with many features can fit noise in the training data, especially when some coefficients become very large. Regularisation adds a penalty for large coefficients to the loss, so the model only gives a feature a large weight if it really earns it. This reduces overfitting.

In scikit-learn, the strength of regularisation in logistic regression is controlled by a setting called C. Be careful, because the direction is the opposite of what many people expect: smaller values of C mean stronger regularisation. As we move C from large to small, watch the coefficients shrink towards zero.

*On screen: two coefficient charts: L2 regularisation with all coefficients small, and L1 regularisation with several exactly zero.*

There are two common kinds of penalty. L2 regularisation, the default, shrinks all coefficients smoothly towards zero. L1 regularisation can shrink some coefficients to exactly zero, removing those features from the model entirely. That acts as automatic feature selection, which is useful when you have many features and suspect that only some of them matter.

In the demonstration, we fit both and compare. With L1 and a moderate C, several weak features drop out completely, and the validation score is almost unchanged. A simpler model with the same performance is a better model.

In the exercise, you will train logistic regression with five values of C, plot the validation score against C and choose a value with a short justification. You will use these baselines throughout the rest of the module, so keep them.

#### Visual direction

- fit and predict interface drawn as a common socket that different model plugs fit into.
- Dummy model accuracy shown at 80% on imbalanced data, with recall at zero.
- Coefficient bar chart shrinking as regularisation strength increases.

#### Demonstration

```python
from sklearn.datasets import make_classification
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, recall_score

X, y = make_classification(n_samples=3000, n_features=10, weights=[0.8], random_state=1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=1)

for name, model in [("dummy", DummyClassifier(strategy="most_frequent")),
                    ("logreg", LogisticRegression(C=1.0, max_iter=1000))]:
    pred = model.fit(X_tr, y_tr).predict(X_te)
    print(name, round(accuracy_score(y_te, pred), 3), round(recall_score(y_te, pred), 3))
```

#### Practical exercise

Train logistic regression on the churn features with C values from 0.001 to 100, plot validation performance against C and interpret the three largest coefficients.

#### Knowledge check

1. Why can a dummy classifier achieve high accuracy on imbalanced data?

2. In scikit-learn's LogisticRegression, what does a smaller C mean?

3. What can L1 regularisation do to coefficients?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Always predicting the majority class is correct for most examples, even though it never finds the minority class.
2. Stronger regularisation.
3. Shrink some exactly to zero, effectively removing those features.

**Competency:** `AI_ML_MODELLING_01`

**Evidence:** Student builds baselines, tunes regularisation and interprets coefficients.

### Lesson 08: Decision Trees and Ensembles

*Modelling · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Explain how decision trees split data.
- Explain bagging (random forests) and boosting (gradient-boosted trees).
- Train and compare tree-based models.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a decision tree drawn as a flowchart, with the first question "Is the contract month-to-month?"*

In this lesson you learn tree-based models: decision trees, random forests and gradient-boosted trees. On tabular business data, the kind found in spreadsheets and databases, gradient-boosted trees are very often the strongest choice available. Knowing how they work helps you use them well.

*On screen: the customers splitting at each question, with the churn rate shown in each branch.*

A decision tree asks a sequence of yes or no questions about the features. The first question might be: is the contract month-to-month? Customers go left or right. Then, on each side, another question: is tenure less than six months? And so on, until each final group, called a leaf, gives a prediction, such as the share of churners in that group.

How does the tree choose its questions? At each step, it tries many possible splits on many features and chooses the one that best separates the classes, making the groups on each side as pure as possible. Then it repeats on each side.

*On screen: a very deep tree with tiny leaves of one or two customers each.*

Trees have real strengths. They handle non-linear relationships and interactions without any feature engineering. They work with mixed feature types. They do not need features to be scaled. And a small tree is easy to explain.

But a single deep tree overfits easily. If you let it keep splitting, it will create leaves containing just one or two customers, perfectly memorising the training data, noise and all. Limiting the depth helps, but a single tree remains unstable: small changes in the data can produce a very different tree.

*On screen: many trees trained on different random samples, with their votes averaged.*

The fix is to combine many trees. There are two main ways.

The first is bagging, used by random forests. Train many trees, each on a random sample of the rows and considering a random subset of features at each split. Each tree overfits in its own way, but their mistakes are different. Average their predictions and the individual errors largely cancel out. A random forest is robust, needs little tuning and rarely performs badly.

*On screen: trees built one after another, each focusing on the errors left by the previous ones.*

The second is boosting. Gradient boosting builds trees one after another. Each new tree is small and is trained to correct the errors that the trees before it still make. Over hundreds of rounds, the ensemble becomes very accurate. You can think of it as gradient descent, from AI 02, applied not to weights but to adding trees.

Implementations such as scikit-learn's HistGradientBoostingClassifier, XGBoost and LightGBM are fast and often the strongest choice for tabular data. They also handle missing values natively.

The cost is more settings to tune, such as the learning rate, the number of trees and their depth, and more risk of overfitting if you tune carelessly.

*On screen: a comparison table of four models: dummy, logistic regression, random forest and gradient boosting, with validation precision at 500 and training time.*

In the demonstration, we train a single decision tree, a random forest and a histogram gradient-boosting model on the telecoms data, using the same features and validation split as the baselines from lesson 7.

Look at the results table. The single deep tree has a near-perfect training score and a mediocre validation score: classic overfitting. The random forest does well. Gradient boosting does slightly better still. Logistic regression is not far behind.

*On screen: the phrase "keep the simplest model that meets the need".*

Now the judgement. Stronger models are harder to explain and easier to overfit. So compare every model against your baselines on validation data, and keep the simplest model that meets the need.

If gradient boosting beats logistic regression by a large margin on the metric that matters, use it, and invest in the explanation tools you will learn in lesson 14. If the margin is tiny, logistic regression may be the better choice: it is easier to explain to the retention team, cheaper to run and simpler to debug.

In the exercise, you will tune the depth of a single tree and the number of trees in a forest, plot training and validation scores for each and identify where overfitting begins.

#### Visual direction

- A tree growing split by split on a two-feature scatter plot, with the decision regions shown.
- Forest of trees voting on one example.
- Boosting sequence where each new tree focuses on the points the previous ones got wrong.

#### Demonstration

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

X, y = make_classification(n_samples=5000, n_features=20, n_informative=8, weights=[0.8], random_state=2)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, stratify=y, random_state=2)

models = {
    "tree": DecisionTreeClassifier(random_state=0),
    "forest": RandomForestClassifier(n_estimators=300, random_state=0, n_jobs=-1),
    "boosting": HistGradientBoostingClassifier(random_state=0),
}
for name, m in models.items():
    m.fit(X_tr, y_tr)
    print(name, "train", round(roc_auc_score(y_tr, m.predict_proba(X_tr)[:, 1]), 3),
          "valid", round(roc_auc_score(y_va, m.predict_proba(X_va)[:, 1]), 3))
```

#### Practical exercise

Compare logistic regression, a random forest and gradient boosting on the churn data. Report training and validation scores and explain any overfitting you see.

#### Knowledge check

1. Why does a single deep decision tree tend to overfit?

2. What is the difference between bagging and boosting?

3. Which model family is often strongest on tabular business data?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It can keep splitting until it fits individual training examples, including noise.
2. Bagging trains models independently on random samples and averages them. Boosting trains models sequentially, each correcting the previous ones' errors.
3. Gradient-boosted decision trees.

**Competency:** `AI_ML_MODELLING_01`

**Evidence:** Student compares tree-based models and diagnoses overfitting from train and validation scores.

### Lesson 09: Classification Metrics

*Evaluation · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Build and read a confusion matrix.
- Compute precision, recall, F1, ROC AUC and average precision.
- Choose metrics that match the business action.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a two by two grid labelled with true positives, false positives, false negatives and true negatives.*

In this lesson you learn to measure classification models properly. You will build a confusion matrix, compute the main metrics from it and, most importantly, learn to choose the metric that matches what the business will actually do.

*On screen: the confusion matrix filled in with counts from the churn model at a threshold of 0.5.*

Every classification metric is built from the confusion matrix. It counts four things.

True positives: customers we flagged as churners who did churn.

False positives: customers we flagged who stayed. A false alarm.

False negatives: customers who churned but we did not flag. A miss.

True negatives: customers we did not flag who stayed.

Get comfortable reading this grid. Whenever a metric confuses you, go back to it.

*On screen: precision and recall each shown as a fraction of the matrix.*

Two metrics answer the questions people care about most.

Precision asks: of the customers we flagged, how many really churned? It is true positives divided by everyone we flagged. High precision means the retention team is not wasting calls on happy customers.

Recall asks: of the customers who churned, how many did we flag? It is true positives divided by all actual churners. High recall means we are not missing many of the people who leave.

Improving one usually lowers the other. Flag more customers and you catch more churners, so recall rises, but you also flag more customers who were going to stay, so precision falls. There is no free lunch.

F1 combines them into one number, their harmonic mean. It is high only when both are reasonably high. It is a convenient summary, but it treats precision and recall as equally important, which is rarely true in business.

*On screen: an ROC curve rising from the bottom left, with the area under it shaded.*

The metrics so far depend on a threshold. Two metrics summarise performance across all thresholds.

ROC AUC measures how well the model ranks positives above negatives. It equals the probability that a randomly chosen churner gets a higher score than a randomly chosen non-churner. A value of 0.5 means random ranking. A value of 1 means perfect ranking.

*On screen: a precision-recall curve for an imbalanced problem, with ROC AUC 0.90 shown beside a much more modest average precision.*

On heavily imbalanced data, though, ROC AUC can be misleading. Suppose only one per cent of transactions are fraud. A model can rank most fraud above most legitimate transactions, and get a high ROC AUC, while the transactions it flags are still mostly legitimate, because there are so many legitimate ones. You saw why in AI 02, with Bayes' theorem.

The precision-recall curve shows precision against recall at every threshold. Its summary, average precision, focuses on how well you find the rare class without drowning it in false alarms. For imbalanced problems, report it alongside ROC AUC, and give it more weight.

*On screen: the retention team's capacity of 500 calls highlighted, with precision at 500 computed from the ranked list.*

Now the key skill: choose the metric from the action.

If the retention team can call five hundred customers a week, the question is how good the top five hundred are. Rank customers by predicted probability, take the top five hundred and compute the share who churned. That is precision at five hundred, and it is the metric that matches the action.

If missing a case is very costly, as with fraud or a medical screening, prioritise recall: make sure you catch nearly all the positives, and accept more false alarms.

If false alarms are very costly, for example automatically blocking a customer's account, prioritise precision.

*On screen: the demonstration code computing each metric with scikit-learn and plotting both curves.*

In the demonstration, we compute the confusion matrix, precision, recall, F1, ROC AUC and average precision for our gradient-boosting model using scikit-learn's metrics module, plot the ROC and precision-recall curves, then write a small function for precision at k and compute it for k equals five hundred. We compare all the metrics with the logistic regression baseline.

In the exercise, you will choose and justify a primary metric for three different business scenarios, then compute it for the churn model.

#### Visual direction

- Confusion matrix grid filling in as predictions are compared with reality.
- Precision and recall shown as two different denominators on the same matrix.
- ROC and precision-recall curves side by side for an imbalanced problem.

#### Demonstration

```python
import numpy as np
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score

y_true = np.array([0, 0, 1, 1, 0, 1, 0, 0, 1, 0])
proba = np.array([0.1, 0.4, 0.8, 0.35, 0.2, 0.9, 0.6, 0.05, 0.7, 0.3])
pred = (proba >= 0.5).astype(int)

print(confusion_matrix(y_true, pred))
print("precision", precision_score(y_true, pred), "recall", recall_score(y_true, pred))
print("f1", round(f1_score(y_true, pred), 3), "roc_auc", round(roc_auc_score(y_true, proba), 3),
      "avg_precision", round(average_precision_score(y_true, proba), 3))

top_k = np.argsort(-proba)[:3]
print("precision at 3:", y_true[top_k].mean())
```

#### Practical exercise

Evaluate your best churn model with a confusion matrix, precision, recall, PR AUC and precision at the top 500. Recommend a threshold or list size, with reasons.

#### Knowledge check

1. Define precision and recall.

2. Why is the precision-recall curve preferred over ROC on highly imbalanced data?

3. What metric suits a team that can contact only the top 500 customers each week?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Precision is true positives divided by all predicted positives. Recall is true positives divided by all actual positives.
2. ROC AUC can remain high when false positives are numerous relative to the rare positives. Precision directly reflects that problem.
3. Precision at 500 (or recall at 500), measured on the top 500 ranked customers.

**Competency:** `AI_ML_EVALUATION_01`

**Evidence:** Student evaluates a model with appropriate metrics and links the choice to the business action.

### Lesson 10: Regression Metrics

*Evaluation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Compute MAE, RMSE, MAPE and R squared.
- Choose a regression metric for a business context.
- Analyse residuals to find systematic errors.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a delivery time predictor showing a prediction of 3 days and an actual time of 5 days, with the 2-day gap highlighted.*

Not every model predicts a category. Many predict a number: delivery times, weekly demand, house prices, energy use. In this lesson you learn the main metrics for regression, how to choose between them and how to find systematic errors by looking at residuals.

The guiding principle is this: the metric must reflect what errors actually cost the business.

*On screen: mean absolute error explained as the average gap, in days.*

Mean absolute error, MAE, is the average size of the error, ignoring whether it is too high or too low, in the original units. If MAE for a delivery model is 2.3 days, you can say: "on average, we are 2.3 days off." Everyone can understand that. MAE treats every day of error the same, whether it comes from small errors or a few large ones.

*On screen: two models with the same MAE, one with many small errors and one with a few very large errors, and their different RMSE values.*

Root mean squared error, RMSE, squares each error before averaging and then takes the square root. Squaring penalises large errors more. Here are two models with the same MAE. The first is consistently a little off. The second is usually exact but occasionally wrong by a week. The second has a much higher RMSE.

Which matters more depends on the business. If a delivery promised in three days arriving in ten causes a complaint and a refund, large errors are especially costly, and RMSE is the better metric. If every day of error costs about the same, MAE is fine.

*On screen: percentage errors for a product selling 1,000 units and one selling 2 units.*

Mean absolute percentage error, MAPE, expresses each error as a percentage of the true value. That makes errors comparable across very different scales: an error of ten units matters more for a product that sells twenty than for one that sells a thousand.

But MAPE breaks down near zero. If a product sold two units and you predicted four, that is a hundred per cent error. If it sold zero, the percentage is undefined. For data with many small or zero values, such as slow-moving stock, avoid MAPE or use an alternative that divides by the total rather than by each value.

*On screen: R squared explained as the share of variation explained, compared with always predicting the average.*

R squared shows the share of variation in the target that the model explains, compared with simply predicting the average every time. One is perfect. Zero means no better than the average. It can even be negative, if the model is worse than the average. R squared is useful for comparing models on the same data, but it does not tell you whether the errors are small enough for the business. Always report it with an error metric in real units.

*On screen: a residual plot with predictions on the horizontal axis and residuals on the vertical axis, showing a funnel shape and a downward trend for large values.*

Now the most important practice of the lesson: always plot residuals. A residual is the actual value minus the prediction. Plot residuals against the predicted value, and against important features.

If the model is good, the residuals look like random noise scattered evenly around zero. Patterns mean the model is systematically wrong. Here, for large orders, the residuals are consistently positive: the model under-predicts large orders. And the spread widens as orders get bigger. That tells you exactly where to improve, perhaps with a feature for bulk customers, or by predicting the logarithm of the order size.

*On screen: a report line reading "We over-order by about 40 loaves a day" next to "RMSE 52.3".*

Finally, report errors in business terms. A bakery's stock planner will not act on "RMSE 52.3". They will understand "on a typical day we over-order by about forty loaves, and on our worst days by over a hundred". Translate your metrics into the language of the people who use the model, and include what the errors cost if you can estimate it.

*On screen: the demonstration code computing each metric for a demand forecasting model and plotting residuals by store.*

In the demonstration, we train a demand model for a chain of bakeries, compute MAE, RMSE, MAPE and R squared with scikit-learn, plot residuals by predicted value and by store, and find that one store is consistently under-predicted, because it began supplying a nearby school. That is a finding the summary metrics alone would never have shown.

#### Visual direction

- Error bars on predictions with MAE and RMSE calculated live.
- Residual plot with a funnel shape revealing larger errors for larger values.
- Metric card translating RMSE into loaves of bread per day.

#### Demonstration

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

y_true = np.array([120, 95, 140, 80, 200, 160])
y_pred = np.array([110, 100, 150, 70, 170, 165])
print("MAE", mean_absolute_error(y_true, y_pred))
print("RMSE", round(mean_squared_error(y_true, y_pred) ** 0.5, 2))
print("MAPE %", round(np.mean(np.abs((y_true - y_pred) / y_true)) * 100, 2))
print("R2", round(r2_score(y_true, y_pred), 3))
print("residuals", y_true - y_pred)
```

#### Practical exercise

Train a bakery demand model on the provided data, report MAE and RMSE in loaves, plot residuals by day of week and identify one systematic error.

#### Knowledge check

1. Which metric penalises large errors most heavily: MAE or RMSE?

2. Why does MAPE fail when true values are near zero?

3. What does a pattern in a residual plot indicate?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. RMSE, because errors are squared before averaging.
2. Dividing by a value near zero makes percentage errors extremely large or undefined.
3. A systematic error the model has not captured, such as bias for certain ranges or groups.

**Competency:** `AI_ML_EVALUATION_01`

**Evidence:** Student reports regression errors in business units and identifies a systematic error from residuals.

### Lesson 11: Cross-Validation and Hyperparameter Tuning

*Modelling · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Use k-fold and stratified cross-validation.
- Tune hyperparameters with grid and randomised search.
- Avoid overfitting to the validation data.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a single validation split giving a score of 0.84, then a different random split of the same data giving 0.79.*

A single validation split can be lucky or unlucky. Split the data one way and your model scores 0.84. Split it another way and it scores 0.79. Which is right? Neither, exactly. In this lesson you learn cross-validation, which gives a more reliable estimate, and how to tune model settings without fooling yourself.

*On screen: the training data divided into five folds, with each fold taking a turn as the validation set.*

K-fold cross-validation splits the training data into k equal parts, called folds. Five is a common choice. The model is trained five times. Each time, one fold is held out for validation and the other four are used for training. You end up with five scores, and you average them.

Every row is used for validation exactly once, and the average of five scores is far more stable than a single score.

*On screen: folds with and without stratification, showing class balance in each.*

Two variations matter.

Stratified k-fold keeps the class balance the same in every fold. If eleven per cent of customers churn, each fold has about eleven per cent churners. Without stratification, one fold might by chance have very few churners, giving a strange score. For classification, use stratified folds by default.

For time-ordered data, use time series splits. Each fold trains on earlier data and validates on the period immediately after it, so the model is never trained on the future. And for grouped data, such as many rows per customer, use group k-fold, as you learned in lesson 6.

*On screen: a table of hyperparameters for gradient boosting: learning rate, maximum depth and number of trees.*

Now tuning. Hyperparameters are settings you choose rather than learn from data. The depth of a tree. The number of trees in a forest. The learning rate of gradient boosting. The regularisation strength C of logistic regression.

The right values depend on the data, so you search for them, using cross-validation to score each combination.

*On screen: a grid of every combination of three learning rates and three depths, next to random points scattered across the same space.*

Grid search tries every combination from lists you provide. Three learning rates and three depths is nine combinations. Add three values for the number of trees, and it is twenty-seven, each trained five times for cross-validation. Grids grow very quickly.

Randomised search samples a fixed number of random combinations from ranges you specify. It usually finds good settings much faster, because most hyperparameters matter much less than one or two key ones, and random sampling explores the important ones more thoroughly than a grid does.

In scikit-learn, GridSearchCV and RandomizedSearchCV do the whole job: they loop through combinations, run cross-validation for each and report the best.

*On screen: a warning that the best of many validation scores is optimistically biased.*

Here is a subtle danger. If you try hundreds of combinations and pick the one with the best validation score, that score is optimistic. Some combination will score well partly by luck. You have, in a small way, overfitted to the validation data.

The defences are simple. Keep the test set untouched until the very end, so it gives an unbiased final estimate. And prefer modest, well-understood search spaces. Searching a few sensible values of the settings that matter most is better than throwing thousands of combinations at the problem.

*On screen: two models' cross-validation results: 0.86 plus or minus 0.01 and 0.87 plus or minus 0.05.*

Finally, always record the mean and the standard deviation across folds. Compare these two models. One scores 0.86, plus or minus 0.01. The other scores 0.87, plus or minus 0.05.

The second has a slightly higher average, but its scores vary a lot from fold to fold. Its performance depends heavily on which data it sees. The first is consistent. The difference in averages is far smaller than the variation, so it may be noise. The first model is more trustworthy, and if it is also simpler, it is the better choice. This is the same thinking about uncertainty that you learned with confidence intervals in AI 02.

*On screen: the demonstration code running RandomizedSearchCV over a gradient-boosting model with stratified folds.*

In the demonstration, we run a randomised search over the learning rate, the maximum depth and the minimum leaf size of a histogram gradient-boosting model, with stratified five-fold cross-validation and average precision as the score. We print the top five combinations with their mean and standard deviation, and see that the top few are within noise of each other. We choose the simplest of them.

#### Visual direction

- Five-fold diagram with the validation fold moving across the data.
- Grid search heat map of scores over two hyperparameters.
- Time series split diagram with the training window expanding forward.

#### Demonstration

```python
from sklearn.datasets import make_classification
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from scipy.stats import loguniform, randint

X, y = make_classification(n_samples=3000, n_features=15, weights=[0.85], random_state=3)
search = RandomizedSearchCV(
    HistGradientBoostingClassifier(random_state=0),
    {"learning_rate": loguniform(0.01, 0.3), "max_depth": randint(2, 8), "max_leaf_nodes": randint(8, 64)},
    n_iter=15, scoring="average_precision", cv=StratifiedKFold(5, shuffle=True, random_state=0),
    random_state=0, n_jobs=-1,
)
search.fit(X, y)
print(search.best_params_, round(search.best_score_, 3))
```

#### Practical exercise

Tune your churn model with randomised search and 5-fold stratified cross-validation, report the mean and standard deviation of the score and compare it with the untuned model.

#### Knowledge check

1. What problem does k-fold cross-validation solve?

2. What is a hyperparameter?

3. Why report the standard deviation across folds?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It reduces dependence on one lucky or unlucky split by averaging performance over several validation folds.
2. A setting chosen before training, such as tree depth or learning rate, rather than learned from the data.
3. It shows how stable the performance is, which matters when comparing models.

**Competency:** `AI_ML_MODELLING_01`

**Evidence:** Student tunes a model with cross-validation and reports mean and variability.

### Lesson 12: Imbalanced Data

*Evaluation · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Recognise the effects of class imbalance.
- Apply class weights, resampling and threshold tuning.
- Evaluate imbalanced problems correctly.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a dataset of 10,000 transactions with 50 fraud cases shown as a few dots among thousands.*

In many of the most valuable machine learning problems, the class you care about is rare. Fraud. Equipment failure. Customers about to cancel. Serious complaints. In this lesson you learn what class imbalance does to models and how to handle it.

*On screen: a model that predicts "not fraud" for everything, with 99.5 per cent accuracy.*

When one class is rare, a model trained naively learns to favour the majority class. Predicting the majority is the easiest way to reduce the loss. If half a per cent of transactions are fraud, a model that predicts "not fraud" every time is 99.5 per cent accurate, and catches nothing.

So the first remedy is the one you already know: use the right metric. Not accuracy, but precision, recall and the area under the precision-recall curve, PR AUC, which you met in lesson 9. With the right metric, a useless model looks useless.

*On screen: the loss for a missed fraud case multiplied by a large weight, compared with the loss for a false alarm.*

The second remedy is class weights. Class weights make errors on the rare class cost more during training. If fraud is two hundred times rarer than legitimate transactions, you can make each fraud example count about two hundred times as much in the loss. The model can no longer ignore the rare class to get a low loss.

Most scikit-learn classifiers accept a class_weight setting. The value "balanced" computes the weights automatically from the class frequencies. It is a one-word change and often makes a large difference.

*On screen: oversampling duplicating minority examples, and undersampling removing majority examples.*

The third remedy is resampling. Oversampling repeats or synthesises examples of the minority class. Undersampling discards some examples of the majority class. Both change the balance the model sees during training.

Resampling can help, but there is a trap, and it is a serious one. Resampling must happen only inside the training data, inside each cross-validation fold. If you oversample before splitting, copies of the same fraud case end up in both the training and validation sets. The model recognises them, the validation score looks excellent, and it is completely wrong. This is the duplicates form of leakage from lesson 6.

The safe approach is to put the resampling step inside a pipeline, so it only ever runs on the training portion of each fold. The imbalanced-learn library provides a pipeline that supports this.

*On screen: a precision-recall curve with a threshold slider, and a cost calculation at each threshold.*

The fourth remedy is often the simplest and most effective: threshold tuning.

Keep the model's probabilities exactly as they are. Then choose the decision threshold that best meets the business costs. You did this in AI 02 with logistic regression. For imbalanced problems, the best threshold is often far from 0.5.

Why does this work so well? Because many models already rank the rare cases reasonably well. The problem is only that the default threshold of 0.5 is far too high for a rare class. Lowering the threshold catches more of the rare cases, and you can choose exactly how many false alarms you are willing to accept.

*On screen: a results table comparing four approaches on the fraud data: no adjustment, class weights, oversampling in the pipeline and threshold tuning only.*

In the demonstration, we train a gradient-boosting model on an imbalanced fraud dataset four ways. With no adjustment and the default threshold, recall is poor. With class weights, recall improves substantially. With oversampling inside the pipeline, results are similar to class weights. With no class weights or resampling but a tuned threshold, results are just as good.

Then we show the trap. We oversample before splitting, and the validation scores jump to near perfect. On the untouched test set, they collapse. Seeing that once is the best way to remember it.

*On screen: a decision summary: right metric first, then threshold tuning, then class weights, then resampling inside the pipeline if needed.*

Here is a sensible order to try things. First, choose the right metric. Second, tune the threshold. Third, try class weights. Only then, if you still need more, try resampling inside a pipeline. And always evaluate on a test set with the real, imbalanced class balance, because that is what the model will meet in production.

#### Visual direction

- Pie chart with a thin fraud slice, then a model ignoring that slice.
- Class weight dial increasing the penalty on minority errors.
- Threshold slider on a precision-recall curve with the chosen operating point marked.

#### Demonstration

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_recall_curve, recall_score

X, y = make_classification(n_samples=10000, n_features=12, weights=[0.97], random_state=4)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, stratify=y, random_state=4)

plain = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
weighted = LogisticRegression(max_iter=1000, class_weight="balanced").fit(X_tr, y_tr)
print("recall plain", round(recall_score(y_va, plain.predict(X_va)), 3))
print("recall weighted", round(recall_score(y_va, weighted.predict(X_va)), 3))

prec, rec, thr = precision_recall_curve(y_va, plain.predict_proba(X_va)[:, 1])
ok = np.where(rec[:-1] >= 0.8)[0]
best = ok[np.argmax(prec[ok])]
print("threshold for recall >= 0.8:", round(thr[best], 3), "precision", round(prec[best], 3))
```

#### Practical exercise

On the fraud dataset, compare class weighting, random undersampling inside the training folds and threshold tuning. Recommend one approach given that a missed fraud costs R4,000 and a review costs R60.

#### Knowledge check

1. Why should resampling happen only on training data?

2. What does class_weight="balanced" do?

3. Why is threshold tuning often effective for imbalanced problems?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Resampling before splitting can place copies of the same examples in validation data, which inflates scores.
2. Weights each class inversely to its frequency, so errors on the rare class count more during training.
3. The model may rank examples well already. Choosing a threshold that matches the costs of errors improves decisions without retraining.

**Competency:** `AI_ML_EVALUATION_01`

**Evidence:** Student compares imbalance techniques and recommends one using costs.

### Lesson 13: scikit-learn Pipelines

*Modelling · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Combine preprocessing and models in a Pipeline and ColumnTransformer.
- Explain how pipelines prevent leakage during cross-validation.
- Save and load a fitted pipeline.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a tangle of separate preprocessing steps and a model, then the same steps snapping together into a single pipeline object.*

You have now seen several preprocessing steps: imputation, scaling, one-hot encoding, TF-IDF, resampling. Applied by hand, these steps are tedious and easy to get wrong. In this lesson you learn scikit-learn pipelines, which chain everything into one object, prevent leakage automatically and make deployment much safer.

*On screen: a Pipeline with three steps: imputer, scaler and logistic regression, with fit flowing through each step.*

A pipeline chains preprocessing steps and a model into a single object. When you call fit on the pipeline, it fits the first step on the training data, transforms the data, passes it to the next step, fits that, and so on, until it fits the model at the end. When you call predict, the same fitted steps transform the new data in the same order, and the model makes its prediction.

To the outside world, the whole pipeline looks like one model. It has fit, predict and predict_proba, just like logistic regression on its own.

*On screen: a ColumnTransformer splitting the columns into three groups, each with its own preprocessing, then joining them.*

Real datasets have different kinds of columns that need different treatment. ColumnTransformer handles this. You tell it which columns are numeric, which are categorical and which are text, and give each group its own steps.

For numeric columns: impute the median, add missing indicators and standardise.

For categorical columns: impute the most common value and one-hot encode, ignoring categories that were not seen in training.

For the text column of support call reasons: TF-IDF.

ColumnTransformer applies each set of steps to its columns and joins the results side by side. Then the combined features flow into the model.

*On screen: cross-validation with a pipeline, showing the preprocessing refitted inside each fold on the training portion only.*

Now the first big benefit. Pipelines prevent leakage automatically in cross-validation.

When you pass a pipeline to cross_val_score or to a grid search, the entire pipeline is refitted in each fold. The imputation medians, the scaling statistics, the one-hot categories and the TF-IDF vocabulary are all learned from the training portion of that fold only. The validation portion is transformed using those values. You cannot accidentally fit preprocessing on the validation data, because the pipeline does not let you.

*On screen: training code and serving code each with their own feature code, and a subtle difference between them highlighted.*

The second big benefit is preventing training and serving skew. This is one of the most common real production failures.

Imagine you wrote your preprocessing in a notebook for training, and then a colleague rewrote it in the API for serving. They used the mean instead of the median for imputation, or they forgot to lower-case the text before TF-IDF. The model receives slightly different features in production from the ones it was trained on, and its performance drops. There is no error message. It is just quietly worse.

With a pipeline, the exact same fitted transformations run in production as in training, because the pipeline object itself is what you deploy.

*On screen: joblib saving the fitted pipeline to a file, with a small metadata file beside it listing library versions.*

To deploy, save the fitted pipeline with joblib, a library for saving Python objects efficiently. One line saves it to a file, and one line loads it back in the API.

But there is an important caution. A pipeline saved with one version of scikit-learn may not load correctly, or may behave differently, with another version. So save the library versions alongside the pipeline, in a small metadata file, and make sure your serving environment uses exactly the same versions. The lock file you learned about in AI 01 does this. Only load saved model files that you or your team created, because loading a file of this kind can run code.

*On screen: the demonstration code building the full churn pipeline and running cross-validation on it.*

In the demonstration, we build the complete churn pipeline with a ColumnTransformer and a gradient-boosting model. We run cross-validation on the whole pipeline in one call, then fit it on the full training data, save it with joblib alongside a metadata file of versions, load it back in a fresh Python session and confirm that it gives identical predictions.

From now on in this module, every model you train will be a pipeline.

#### Visual direction

- Pipeline drawn as connected stages: imputer, encoder, scaler, model.
- ColumnTransformer splitting the table into numeric, categorical and text branches that merge again.
- Training pipeline and serving pipeline shown as the same object, with a mismatched hand-written version crossed out.

#### Demonstration

```python
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.DataFrame({
    "tenure_months": [2, 30, 14, None, 48, 5],
    "monthly_charge": [299, 549, 399, 199, None, 649],
    "contract": ["monthly", "annual", "monthly", "monthly", "two-year", "monthly"],
    "churned": [1, 0, 1, 0, 0, 1],
})
numeric = ["tenure_months", "monthly_charge"]
categorical = ["contract"]
pre = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))])
model.fit(df[numeric + categorical], df["churned"])
joblib.dump(model, "churn_pipeline.joblib")
print(model.predict_proba(pd.DataFrame([{"tenure_months": 3, "monthly_charge": 599, "contract": "monthly"}]))[:, 1])
```

#### Practical exercise

Rebuild your churn solution as a single pipeline with a ColumnTransformer, run cross-validation on the whole pipeline and save it together with a versions file.

#### Knowledge check

1. How do pipelines prevent leakage during cross-validation?

2. What is training and serving skew?

3. Why save library versions alongside a saved pipeline?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Preprocessing steps are fitted inside each training fold only, so validation data never influences them.
2. Differences between how data is transformed in training and in production, which make predictions wrong.
3. A pipeline saved with one library version may fail to load or behave differently with another.

**Competency:** `AI_ML_MODELLING_01`

**Evidence:** Student delivers a cross-validated pipeline saved with its version information.

### Lesson 14: Model Interpretability

*Evaluation · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Compute permutation feature importance.
- Explain individual predictions with SHAP values.
- Use explanations to debug models and communicate with stakeholders.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a retention manager asking "Why is this customer on the list?"*

Sooner or later, someone will ask why the model made a prediction. The retention manager will want to know why a long-standing customer is on this week's call list. A regulator may ask how a credit decision was made. And you need to know, for your own peace of mind, whether the model has learned something sensible. In this lesson you learn two widely used explanation techniques and how to use them to debug models and communicate with people.

*On screen: a feature column being shuffled, breaking its link with the target, and the model's score dropping.*

The first technique is permutation feature importance. It answers the question: how much does the model rely on each feature?

Here is how it works. Take your validation data and compute the model's score. Now take one feature, say tenure, and shuffle its values randomly across the rows. This breaks any relationship between tenure and the target, while keeping everything else the same. Compute the score again.

If the score drops a lot, the model was relying heavily on tenure. If it barely changes, tenure was not important to the model. Repeat for every feature, and you get a ranking.

Permutation importance works for any model, from logistic regression to gradient boosting. scikit-learn provides it in the inspection module.

*On screen: a bar chart of permutation importances for the churn model, with contract type, tenure and support calls at the top.*

In the demonstration, the most important features for our churn model are contract type, tenure, support calls in the last ninety days and usage change. That matches what the retention team told us in lesson 4 and what we saw in the data in lesson 3. That consistency is reassuring.

*On screen: a SHAP waterfall chart for one customer, starting from the average churn probability and showing each feature pushing it up or down.*

Permutation importance describes the model as a whole. But the retention manager's question was about one specific customer. For that, we use SHAP values.

SHAP values explain an individual prediction. They start from the model's average prediction across all customers, say an eleven per cent churn probability, and show how much each feature pushed this customer's probability up or down from that average.

For this customer, the chart shows: a month-to-month contract pushed the probability up by eighteen percentage points. Three support calls last month pushed it up by twelve. A forty per cent drop in usage pushed it up by nine. Their five years of tenure pushed it down by fifteen. The end result is a churn probability of thirty-five per cent.

Now the retention manager has an answer: this customer has been loyal, but they recently switched to a month-to-month contract, called support three times and are using the service much less. That is also a useful script for the call.

*On screen: a feature importance chart with customer ID at the top, highlighted in red.*

Explanations are also a powerful debugging tool. Look at this chart from a different model. The most important feature is customer ID.

Customer ID is an arbitrary number. It should carry no information about churn. If the model relies on it, something is wrong. Perhaps IDs were assigned in sequence, so newer customers have higher IDs, and the model is using ID as a hidden proxy for tenure. Or perhaps the same customers appear in training and validation, and the model is memorising them. Either way, you would never have spotted this from the score alone.

Whenever you train a model, check the top features and ask whether each one makes sense and would be available at prediction time.

*On screen: the sentence "Explanations describe what the model uses, not what causes churn."*

One important caution. Explanations describe what the model uses. They do not tell you what causes churn in the real world. If the model relies heavily on the number of support calls, that does not mean that reducing support calls would reduce churn. The calls are probably a symptom of problems, not their cause. This is the correlation and causation lesson from AI 02 again.

So when you present explanations, use careful language: "the model associates frequent support calls with higher churn risk", not "support calls cause churn".

In the exercise, you will produce a permutation importance chart and SHAP explanations for three customers, and write a one-paragraph explanation of each that a retention agent could use.

#### Visual direction

- Bar chart of permutation importances with error bars.
- SHAP waterfall chart for one customer, from the average prediction to the final probability.
- Suspicious importance chart where an ID column ranks first, flagged as a bug.

#### Demonstration

```python
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=2000, n_features=6, n_informative=3, random_state=5)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, random_state=5)
rf = RandomForestClassifier(n_estimators=200, random_state=0).fit(X_tr, y_tr)
result = permutation_importance(rf, X_va, y_va, n_repeats=10, random_state=0, scoring="roc_auc")
for i in result.importances_mean.argsort()[::-1]:
    print(f"feature {i}: {result.importances_mean[i]:.3f} +/- {result.importances_std[i]:.3f}")
```

#### Practical exercise

Produce permutation importances and SHAP explanations for three customers in your churn model, and write a half-page explanation for the retention manager that avoids causal claims.

#### Knowledge check

1. How does permutation importance work?

2. What do SHAP values describe for a single prediction?

3. Do feature importances show what causes the outcome?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It shuffles one feature's values and measures how much the model's score drops.
2. How much each feature contributed to moving the prediction away from the average prediction.
3. No. They show what the model relies on, which may reflect correlations rather than causes.

**Competency:** `AI_ML_EVALUATION_01`

**Evidence:** Student produces global and local explanations and communicates them without causal claims.

### Lesson 15: Fairness Assessment

*Evaluation · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Measure performance across demographic or customer groups.
- Explain common fairness metrics and their trade-offs.
- Recommend mitigations and document limitations.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: an overall model score of 0.82, then the same score broken down by group, with one group at 0.64.*

A model can perform well on average and poorly for a particular group. When that group is defined by age, language, location or another characteristic, the result can be unfair, harmful and, in some contexts, unlawful. In this lesson you learn to assess fairness, understand the main fairness measures and recommend sensible mitigations.

*On screen: the churn model's recall, precision and selection rate sliced by age band, province and language preference.*

Fairness assessment starts with a simple step: slice your metrics by group. Instead of computing recall for all customers, compute it separately for each age band, each province, each language preference, or whatever groups are relevant to the context and permitted by law.

In the demonstration, our churn model has good recall overall. But for customers over sixty-five, recall is much lower. The model misses many older customers who are about to leave. Why might that be? Perhaps older customers show different warning signs, such as calling rather than using the app, and those signals are not well represented in the features. Or perhaps there are few older customers in the training data.

In this case, the harm is that older customers receive fewer retention offers. In a credit or hiring model, the harms would be much more serious.

*On screen: two fairness measures side by side: equal selection rates across groups, and equal error rates across groups.*

There are several common ways to measure fairness, and it helps to know the main two.

Demographic parity compares selection rates across groups. Does the model flag the same share of customers in each group? If a loan model approves sixty per cent of one group and thirty per cent of another, demographic parity is violated.

Equalised odds compares error rates across groups. Among people who really are positive, does the model catch the same share in each group? That is the true positive rate. And among people who are negative, does it wrongly flag the same share? That is the false positive rate.

*On screen: a diagram showing that when base rates differ between groups, both measures cannot be satisfied at once.*

Here is the uncomfortable part. These measures can conflict. If the true rate of the outcome genuinely differs between groups, a model generally cannot satisfy both demographic parity and equalised odds at the same time. You have to choose.

The choice depends on the harm you are trying to avoid. If the concern is that one group is denied an opportunity, such as a job interview, selection rates may be the focus. If the concern is that one group suffers more mistakes, such as more wrongful fraud flags, error rates matter more. This is a judgement that involves the business, legal advisers and, ideally, people affected by the system. It is not a purely technical decision.

*On screen: a model trained without a race column, with postcode and income still carrying the same information.*

A common misconception: removing a sensitive attribute makes a model fair. It does not. If you remove age from the features, the model can still infer it from other features, such as how long the customer has had an account or which products they use. Postcode can stand in for income or race. This is called proxy discrimination, and you saw its roots in the correlation lesson of AI 02.

And removing the attribute also removes your ability to measure fairness. You often need the sensitive attribute for evaluation, even if you do not use it as a feature, provided you are lawfully allowed to hold it.

*On screen: a list of mitigations: better data, group-aware thresholds where lawful, training constraints and human review.*

What can you do when you find a disparity? Several things.

Improve the data for under-represented groups: collect more examples, or add features that capture their warning signs.

Use group-aware thresholds where this is lawful and justified. In some contexts, this is appropriate. In others, such as credit decisions in many jurisdictions, it may not be permitted. Take advice.

Apply fairness constraints during training. Libraries such as Fairlearn offer methods that trade a little overall performance for smaller disparities.

Add human review for decisions with significant effects on people.

*On screen: the fairness section of a model card, with metrics by group, findings and remaining limitations.*

Finally, document. In your model card, record which groups you measured, which metrics you used, what you found and what limitations remain. Honest documentation of a remaining disparity is far better than silence. It lets the people deploying the model make informed decisions and lets others hold the system to account.

In the exercise, you will slice the churn model's metrics by three groups, identify the largest disparity, propose a mitigation and write the fairness section of your model card.

#### Visual direction

- Overall accuracy bar beside per-group bars, one group noticeably lower.
- Two fairness definitions compared on the same confusion matrices.
- Postcode feature shown correlating with a removed sensitive attribute.

#### Demonstration

```python
import numpy as np
import pandas as pd
from sklearn.metrics import recall_score

rng = np.random.default_rng(6)
df = pd.DataFrame({"group": rng.choice(["A", "B"], 2000, p=[0.8, 0.2]), "y": rng.integers(0, 2, 2000)})
correct = rng.random(2000) < np.where(df["group"] == "A", 0.85, 0.65)   # model is less accurate for group B
df["pred"] = np.where(correct, df["y"], 1 - df["y"])

report = df.groupby("group").apply(lambda g: pd.Series({
    "n": len(g), "selection_rate": g["pred"].mean(), "recall": recall_score(g["y"], g["pred"])
}), include_groups=False)
print(report.round(3))
```

#### Practical exercise

Slice your churn model's precision and recall by age band and province, compute selection rates and write a fairness section for its model card with at least one mitigation.

#### Knowledge check

1. Why is overall accuracy insufficient for assessing fairness?

2. Does removing a sensitive attribute guarantee fairness?

3. What is the difference between demographic parity and equalised odds?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A model can perform well on average while performing much worse for a specific group.
2. No. Other features can act as proxies for it.
3. Demographic parity compares selection rates across groups. Equalised odds compares error rates, such as true and false positive rates, across groups.

**Competency:** `AI_ML_EVALUATION_01`

**Evidence:** Student produces a sliced fairness analysis with a documented mitigation.

### Lesson 16: Experiment Tracking and Reproducibility

*MLOps · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Track parameters, metrics and artefacts with MLflow.
- Make training reproducible with fixed seeds, versioned data and pinned dependencies.
- Register and version models.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a folder full of files named model_final, model_final_v2 and model_final_really_final.*

After a week of experiments, can you say exactly which data, which code and which settings produced your best model? Without tracking, the honest answer is usually no. In this lesson you learn to track experiments with MLflow and to make training reproducible, so that you, a colleague or an assessor can recreate any result.

*On screen: the MLflow interface listing training runs, with columns for parameters, metrics and the Git commit.*

MLflow is an open-source tool for tracking machine learning experiments. Each time you train a model, MLflow records a run. A run captures the parameters you used, such as the learning rate and the depth; the metrics, such as precision at five hundred and average precision; the version of the code, through the Git commit; and artefacts, which are files such as the fitted pipeline, plots and the data report.

*On screen: the training code with a few lines added: start_run, log_params, log_metrics and log_artifact.*

Adding tracking to your code takes only a few lines. You start a run with mlflow.start_run. Inside it, you log your parameters with log_params and your metrics with log_metrics. You log the fitted pipeline as a model, and any charts as artefacts.

Then you start the MLflow interface in your browser. Every run appears in a table. You can sort by any metric, select several runs and compare them side by side, including charts of their metrics. When someone asks "why did we choose this model?", you can show them.

*On screen: a model registry with a churn model at version 3, marked as the production version.*

MLflow also has a model registry. When you have chosen your best run, you register its model under a name, such as churn-classifier, and it receives a version number. Version one, version two, version three. You can mark which version is in production.

The API you build in the next lesson can then load a specific registered version. When you retrain, you register a new version, validate it and promote it, and you can roll back to the previous version in seconds if something goes wrong.

*On screen: four pillars of reproducibility: fixed seeds, versioned data, pinned dependencies and code in Git.*

Tracking tells you what happened. Reproducibility means you can make it happen again. That needs four things.

Fix random seeds. Train test splits, cross-validation folds, random forests and gradient boosting all use random numbers. Set the random seed, for example random_state equals forty-two, everywhere, so the same code gives the same results.

Version the dataset. If the data changes, the results change. Store a versioned copy, or at minimum record a hash of the data file, a short fingerprint that changes if a single byte changes. Log the hash with each run.

Pin dependency versions. Use the lock file from AI 01, so the same library versions are used every time.

Keep training code in Git, not only in notebooks. The training process should be a script or module that runs from start to finish with one command. Notebooks are for exploration. If the only record of how a model was trained is a notebook whose cells were run in an unknown order, the model cannot be reproduced.

*On screen: a teammate cloning the repository, running one command and seeing identical metrics.*

Here is a good test of reproducibility. A teammate clones your repository, runs one command, such as make train, and gets the same metrics you recorded. If they cannot, something is missing: a seed, a data file, a library version or a manual step that only exists in your head.

*On screen: the demonstration code with a training script, MLflow logging and a data hash, followed by two identical runs in the MLflow interface.*

In the demonstration, we turn the churn training notebook into a script, add MLflow logging, compute and log a hash of the training data and fix all random seeds. We run it twice and compare the two runs in MLflow. Every metric is identical. Then we change one parameter, run again and use the comparison view to see exactly what changed.

Your module project assessors will do exactly this test, so build the habit now.

#### Visual direction

- MLflow run table with parameters and metrics, two runs compared side by side.
- Model registry with versions and stages: candidate, production, archived.
- Reproducibility checklist: seed, data hash, lock file, Git commit.

#### Demonstration

```python
import hashlib
import mlflow
import mlflow.sklearn
from sklearn.datasets import make_classification
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_score

X, y = make_classification(n_samples=2000, random_state=0)
data_hash = hashlib.sha256(X.tobytes()).hexdigest()[:12]
params = {"learning_rate": 0.1, "max_depth": 4}

mlflow.set_experiment("churn")
with mlflow.start_run():
    model = HistGradientBoostingClassifier(random_state=0, **params)
    score = cross_val_score(model, X, y, cv=5, scoring="roc_auc").mean()
    mlflow.log_params(params | {"data_hash": data_hash})
    mlflow.log_metric("cv_roc_auc", score)
    mlflow.sklearn.log_model(model.fit(X, y), name="model")
```

#### Practical exercise

Track at least eight churn experiments in MLflow, register the best model and add a make train command that reproduces its metrics from a clean clone.

#### Knowledge check

1. What does experiment tracking record?

2. Name three practices that make training reproducible.

3. What is a model registry used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Parameters, metrics, code version, data version and artefacts for each training run.
2. Fixed random seeds, versioned or hashed data, pinned dependencies and training code in version control. Any three.
3. Storing versioned models with their status, such as candidate or production, so deployments are traceable.

**Competency:** `AI_ML_OPS_01`

**Evidence:** Student's best model is registered and reproducible from a clean clone with one command.

### Lesson 17: Serving Models through an API

*MLOps · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Serve a saved pipeline with FastAPI.
- Validate inputs with Pydantic and return clear errors.
- Test the API and package it with Docker.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: other software systems, such as a CRM and a mobile app, sending requests to a box labelled churn API.*

To be useful, a model must be reachable by other software. The customer relationship system needs to show a churn risk score. A dashboard needs this week's call list. In this lesson you serve your saved pipeline through a small HTTP API with FastAPI, validate inputs properly, test it and package it with Docker.

You built backends in Programme A or in your earlier experience, so much of this will feel familiar. The new parts are about models specifically.

*On screen: a Pydantic model class defining the input fields: tenure, contract type, monthly charges and so on, with types and constraints.*

We use FastAPI with Pydantic. Pydantic lets you declare exactly what a valid request looks like. You write a class with a field for each input: tenure in months, an integer that cannot be negative; contract type, one of three allowed values; monthly charges, a positive number; and so on.

FastAPI uses that class to validate every request before your code runs. If a request is missing a field, has the wrong type or has a contract type of "banana", it is rejected with a clear 422 error explaining exactly what is wrong. The request never reaches the model.

This matters more for models than for ordinary code. A model given nonsense input does not crash. It returns a confident-looking number. Validation is what protects it from nonsense.

*On screen: the application startup code loading the pipeline once, with a note "not on every request".*

Load the model once, when the application starts, not on every request. Loading a pipeline from disk can take a second or more. Doing it for every prediction would make the API slow and waste resources. FastAPI provides a lifespan hook for startup work, and the loaded pipeline is kept in memory.

*On screen: an example JSON response with probability, decision and model version.*

Return more than just a number. Return the churn probability, the decision based on your chosen threshold, and the model version. The version is essential. When someone questions a prediction weeks later, you need to know exactly which model made it. Log every prediction with its version, its inputs and a timestamp, taking care not to log personal information you do not need.

*On screen: a test file with tests for a valid request, a missing field, an invalid value and an edge case.*

Test the API like any backend. FastAPI's test client lets you send requests in your tests without running a server.

Test a valid request: you get a 200 response with a probability between zero and one.

Test invalid requests: a missing field, a negative tenure and an unknown contract type each return 422.

Test edge cases: a brand new customer with zero tenure, a customer with extremely high charges, a category the model never saw in training, which the pipeline's one-hot encoder should ignore gracefully.

And add a test that the version in the response matches the loaded model.

*On screen: a Dockerfile with a slim Python base image, the lock file copied in, dependencies installed and the API started.*

Finally, package the API in a Docker image. The Dockerfile starts from a slim Python image, copies in your lock file, installs exactly the pinned dependencies, copies in the code and the saved pipeline and starts the server.

Why does this matter so much for models? Remember the warning from lesson 13: a pipeline saved with one version of scikit-learn may behave differently with another. The Docker image guarantees that the environment in production matches the one you tested. If it works in the container on your machine, it will work in the same container on the server.

*On screen: the demonstration, building the image, running the container and sending a request with curl.*

In the demonstration, we write the FastAPI application, run the tests with pytest, build the Docker image, run the container and send requests with curl: a valid one, which returns a probability, a decision and the version, and an invalid one, which returns a clear 422 error. That is a deployable model service.

#### Visual direction

- Request flow: client, FastAPI validation, pipeline, response with probability and model version.
- Invalid request rejected at the validation gate with a 422 response.
- Docker image layers: Python base, dependencies, model file, application code.

#### Demonstration

```python
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_VERSION = "churn-2026-11-v3"
model = joblib.load("churn_pipeline.joblib")
app = FastAPI()

class Customer(BaseModel):
    tenure_months: int = Field(ge=0, le=600)
    monthly_charge: float = Field(gt=0)
    contract: str

@app.post("/predict")
def predict(customer: Customer):
    proba = float(model.predict_proba(pd.DataFrame([customer.model_dump()]))[:, 1][0])
    return {"churn_probability": round(proba, 4), "contact": proba >= 0.35, "model_version": MODEL_VERSION}
```

#### Practical exercise

Serve your registered churn pipeline with FastAPI, write at least eight pytest tests with FastAPI's TestClient and build a Docker image that passes the tests.

#### Knowledge check

1. Why load the model at start-up rather than per request?

2. What does Pydantic validation provide for a model API?

3. Why include the model version in every response?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Loading is slow. Loading once keeps responses fast and avoids repeated disk reads.
2. It checks field presence, types and ranges, and rejects invalid input with clear errors before it reaches the model.
3. So each prediction can be traced to the exact model that produced it for debugging and auditing.

**Competency:** `AI_ML_OPS_01`

**Evidence:** Student's containerised API passes its test suite and returns versioned predictions.

### Lesson 18: Batch and Real-Time Inference

*MLOps · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Compare batch and real-time inference.
- Choose an inference pattern from latency, volume and cost needs.
- Implement a scheduled batch scoring job.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: two pictures: a customer at a checkout waiting for a fraud check, and a weekly spreadsheet of churn scores.*

Not every prediction needs an API that answers in milliseconds. In this lesson you learn the difference between real-time and batch inference, how to choose between them and how to write a safe, scheduled batch scoring job.

*On screen: a single request arriving at the API and a response returning in 40 milliseconds.*

Real-time inference answers one request at a time, usually within milliseconds. It suits decisions made while someone waits. A fraud check at checkout must answer before the payment completes. A product recommendation must appear while the page loads. The API you built in the last lesson is a real-time service.

Real-time services have real costs. They must be running all the time, they must be fast, they need to handle traffic spikes and every feature must be available instantly at request time.

*On screen: a scheduled job scoring 200,000 customers every Monday at 2 a.m. and writing the results to a table.*

Batch inference scores many records on a schedule and stores the results. For example, every Monday at two in the morning, score every active customer and write their churn probabilities to a table. On Monday morning, the retention team's dashboard reads from that table.

Batch scoring is simpler, cheaper and easier to monitor. There is no service to keep running. If a run fails, you fix it and re-run it before anyone needs the results. You can check the whole set of predictions before anyone sees them. And features can be computed with heavy queries that would be far too slow for a real-time request.

*On screen: a decision guide with three questions: does someone wait for the answer, how often does the input change, how many predictions are needed.*

How do you choose? Ask three questions.

Does someone wait for the answer? If yes, you probably need real-time.

How often does the input change? If the features only change daily or weekly, scoring more often adds nothing.

How many predictions are needed, and when? Scoring every customer once a week is a natural batch job.

Our weekly churn list is a clear case for batch. The retention team plans calls weekly, the features are monthly and weekly aggregates and nobody waits for a score in real time.

Some systems combine both. A bank might batch-score all existing customers nightly, and score brand new customers in real time when they sign up, because they have no batch score yet.

*On screen: the batch scoring script, with sections for loading the registered model, reading the extract, scoring and writing results.*

Let me walk through the batch scoring script in the demonstration.

It loads the registered pipeline from the MLflow registry by name and version, so the batch job and the API use exactly the same model.

It reads the extract of active customers from a CSV file. In a real system this would be a database query.

It scores every customer with predict_proba and applies the threshold.

And it writes the results to an output table, with a run ID, a timestamp and the model version on every row.

*On screen: the same job run twice, with the second run replacing the first run's results rather than adding duplicates.*

Whichever pattern you choose, follow three rules.

Use the same saved pipeline. Never rewrite preprocessing for batch scoring. That is training and serving skew again.

Log every run: when it started, when it finished, how many records it scored, which model version it used and whether it succeeded.

Make the job safe to re-run. If the job fails half way and you run it again, you must not end up with duplicate scores. A common approach is to write results for a given scoring date in a way that replaces any earlier results for the same date, rather than appending. This property is called idempotency, and you met it in Programme A.

*On screen: a cron line and a GitHub Actions schedule block, each set for Mondays at 2 a.m.*

Finally, scheduling. On a single server, cron runs a command on a schedule: the line in the demonstration runs the job every Monday at two in the morning. In a repository, a GitHub Actions workflow with a schedule trigger can do the same. In larger organisations, workflow tools such as Airflow coordinate many jobs and their dependencies. The job itself stays the same whichever scheduler runs it.

#### Visual direction

- Two lanes: a single request answered in milliseconds, and a nightly job scoring a large table.
- Decision matrix: latency needed, volume, cost, freshness.
- Batch job writing scores with a run ID into a results table.

#### Demonstration

Show a batch scoring script that loads the registered pipeline, scores all active customers from a CSV extract, writes results with a run ID and timestamp and is scheduled with cron or a GitHub Actions schedule.

#### Practical exercise

Implement batch scoring for the churn model, writing the top 500 customers with their probability and run ID, and show that re-running the job does not create duplicate records.

#### Knowledge check

1. When is batch inference more appropriate than real-time inference?

2. Give an example that requires real-time inference.

3. Why should a batch job be safe to re-run?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. When predictions are not needed instantly, such as a weekly contact list, and lower cost and simpler operation matter.
2. Fraud screening during checkout, or any decision made while a user waits.
3. Failures and retries happen. Re-running must not create duplicate or conflicting results.

**Competency:** `AI_ML_OPS_01`

**Evidence:** Student implements an idempotent batch scoring job with run tracking.

### Lesson 19: Monitoring, Drift and Retraining

*MLOps · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Distinguish data drift, concept drift and operational failures.
- Measure drift with the population stability index and distribution tests.
- Define a retraining policy and alert thresholds.

#### Narration script

*Full lecture script, about 5 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: a model's performance line holding steady for months, then sloping downwards after a competitor's launch.*

Models decay. Customer behaviour changes. A competitor launches a cheaper plan. A data source changes format. The model that performed well at launch slowly, or suddenly, stops reflecting reality. In this lesson you learn the kinds of change to watch for, how to measure them and how to decide when to retrain.

*On screen: three labelled panels: data drift, concept drift and operational failure.*

There are three kinds of problem.

Data drift means the distribution of the inputs changes. Perhaps the company launched a marketing campaign that brought in many young customers. The model now sees far more young customers than it was trained on. Its predictions for them may be less reliable.

Concept drift means the relationship between inputs and the outcome changes. The same inputs now lead to different results. Before a competitor launched a cheap plan, a customer with a high bill and a month-to-month contract had a certain churn risk. After the launch, the same customer is far more likely to leave. The features look the same, but what they mean has changed.

Operational failures are the most common problem of all. A field arrives empty because an upstream system changed. A column switches from rand to cents. The API becomes slow. These are not subtle statistical changes. They are things breaking, and they need to be caught quickly.

*On screen: a layered monitoring diagram with five levels from service health at the bottom to actual performance at the top.*

Monitor in layers, from the fastest signals to the slowest.

Service health: is the API up, how fast does it respond, how many errors does it return? You know this within minutes.

Input data quality: are required fields present, are values in valid ranges, have new categories appeared?

Input drift: have the distributions of the features changed compared with the training data?

Prediction distribution: has the share of customers flagged as high risk changed sharply?

Actual performance: when the true outcomes arrive, how accurate were the predictions? For churn, you only know thirty days later whether a customer left. This is the most important layer and the slowest.

Because real performance arrives late, the earlier layers act as an early warning.

*On screen: two histograms of tenure, training data and this month's data, binned side by side with the PSI calculation.*

How do you measure drift? A simple and widely used measure is the population stability index, PSI.

To compute it for a feature, divide its values into bins, usually using the training data's percentiles. Compute the share of training data in each bin and the share of new data in each bin. For each bin, take the difference in shares multiplied by the log of their ratio, and add them up.

A PSI near zero means the distributions are very similar. As a rule of thumb, values below about 0.1 suggest little change, values between 0.1 and 0.2 suggest moderate change, and values above about 0.2 usually deserve investigation. These are conventions, not laws. Set your thresholds based on experience with your own data.

Statistical tests, such as the Kolmogorov-Smirnov test for numeric features, are an alternative. Be aware that with large samples, tests flag tiny, harmless differences as significant. PSI gives a size of change, which is often more useful.

*On screen: a drift report table listing each feature with its PSI, coloured by threshold.*

In the demonstration, we compute PSI for every feature between the training data and three months of new data. In the third month, tenure and monthly charges show high PSI. Looking closer, a promotion brought in many new customers on cheaper plans. That is real data drift, and the team needs to check whether the model still performs well for these customers.

*On screen: a written retraining policy with schedule, trigger thresholds and a validation gate before promotion.*

Define a retraining policy in advance, not in a panic.

You might retrain on a schedule, such as every quarter, so the model keeps up with gradual change. You might retrain when thresholds are crossed, such as PSI above 0.2 on important features, or precision at five hundred falling below an agreed level. Most teams use both.

And always validate the new model against the current one before promotion. Train the candidate, evaluate both on the same recent data and promote the new one only if it is at least as good on the primary metric and on your fairness checks. A new model is not automatically a better model. The model registry from lesson 16 makes promotion and rollback simple.

In the exercise, you will write a PSI function, test it on data with and without drift and write a one-page retraining policy for the churn service.

#### Visual direction

- Two histograms of monthly charges, training month and current month, drifting apart with the PSI value updating.
- Monitoring layers stacked: health, data quality, drift, predictions, outcomes.
- Retraining flow: alert, retrain, compare with current model, promote or reject.

#### Demonstration

```python
import numpy as np

def psi(expected, actual, bins=10):
    edges = np.quantile(expected, np.linspace(0, 1, bins + 1))
    edges[0], edges[-1] = -np.inf, np.inf
    e = np.histogram(expected, edges)[0] / len(expected)
    a = np.histogram(actual, edges)[0] / len(actual)
    e, a = np.clip(e, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - e) * np.log(a / e)))

rng = np.random.default_rng(8)
train = rng.normal(400, 80, 10000)
print(round(psi(train, rng.normal(400, 80, 5000)), 3))   # stable
print(round(psi(train, rng.normal(460, 95, 5000)), 3))   # drifted
```

#### Practical exercise

Add a monitoring report to your churn service that computes PSI for each input feature and the prediction distribution weekly, and write a retraining policy with thresholds and an approval step.

#### Knowledge check

1. What is the difference between data drift and concept drift?

2. What PSI value commonly triggers investigation?

3. Why validate a retrained model against the current one before promotion?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Data drift is a change in input distributions. Concept drift is a change in the relationship between inputs and the outcome.
2. Around 0.2 or more.
3. A new model can be worse, for example if recent data is noisy or broken. Comparison prevents regressions.

**Competency:** `AI_ML_OPS_01`

**Evidence:** Student implements drift monitoring and a documented retraining policy.

### Lesson 20: Module Project Workshop: Churn Prediction Service

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the end-to-end churn prediction service.
- Apply the lifecycle, evaluation and operations practices from the module.
- Prepare a model card and a stakeholder presentation.

#### Narration script

*Full lecture script, about 4 minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*

*On screen: the module project title, Churn Prediction Service, over a diagram running from raw data to a monitored API.*

This is the workshop for your module project. You will build a churn prediction service for a telecoms provider, from raw data to a monitored API, as a machine learning engineer would at work. In this session we go through the brief, how it will be assessed and the starter repository.

*On screen: the lifecycle diagram from lesson 1, with each lesson of the module placed on it.*

The project brings the whole module together. You will frame the problem and write a problem statement. Explore the data and write a data report. Engineer features with correct as of logic. Build baselines, then stronger models, in a pipeline. Evaluate with the right metrics, cross-validation and fairness slicing. Track every experiment in MLflow. Serve the model with FastAPI in Docker. Write a batch scoring job. And build a drift report.

That is a lot. But every piece is something you have already practised in a lesson. The project is about joining them into one working system.

*On screen: an assessor's terminal: git clone, make train, make serve, then curl requests.*

Here is exactly how it will be assessed, so you can design for it. The assessors will clone your repository. They will run one command to train the model and another to start the service. Then they will send requests to it, valid and invalid, and check the responses.

If training needs a manual step you forgot to document, or the service does not start, the assessors cannot see the rest of your work. So test this yourself: clone your repository into a fresh folder and run the commands from the README, exactly as written, before you submit.

Your service must be reproducible, tested and explainable. Reproducible: the same commands give the same metrics. Tested: there are automated tests for the features, the pipeline and the API. Explainable: you can show why the model made any given prediction.

*On screen: the model card template with its sections.*

The model card is as important as the model. It is a short document that anyone deploying or relying on the model should read. It states:

The intended use, and uses it is not suitable for.

The data: where it came from, the time period and any known gaps.

The evaluation results, overall and by group, with the metrics you chose and why.

The limitations: where the model performs worse, what it cannot know and the assumptions it relies on.

And the monitoring plan: what is monitored, the thresholds and the retraining policy.

A strong model card is honest. If the model performs worse for older customers, say so, and say what you did about it.

*On screen: the starter repository with its folder structure and Makefile.*

Let me show you the starter repository. Clone it now and follow along.

The Makefile has six targets. make setup installs the pinned dependencies. make train runs the training script, logs to MLflow and saves the pipeline. make test runs the test suite. make serve starts the API. make batch runs the batch scoring job. And make monitor produces the drift report. Some targets are stubs for you to complete.

The data folder contains the raw telecoms data: customers, monthly usage, support calls and the churn outcomes. It is synthetic, so you can share your work freely.

The docs folder contains templates for the problem statement, the data report and the model card.

*On screen: a stakeholder presentation slide with the headline result and a recommendation.*

You will also prepare a short presentation for the retention team's manager, who is not technical. It should explain what the service does, how well it works in terms they understand, such as "of the five hundred customers we would ask you to call, about two hundred and ten are likely to leave", what its limitations are and what you recommend.

Plan your time carefully, and leave at least a quarter of it for evaluation, the model card and the presentation. Your AI tutor can explain concepts, help you debug and challenge your reasoning, but the work must be your own. Good luck.

#### Visual direction

- Project architecture diagram: data, training pipeline, MLflow, registry, API, batch job, monitoring report.
- Model card template with each section highlighted.
- Assessment flow: clone, train, serve, test, review.

#### Demonstration

Demonstrate the starter repository with its Makefile targets (setup, train, test, serve, batch, monitor), the data folder and the model card template.

#### Practical exercise

Set up the starter repository, run the baseline target and submit your problem framing from Lesson 02, updated with what you have learned since.

#### Knowledge check

1. What must assessors be able to do with your repository?

2. Name four sections of a model card.

3. Why must the project be reproducible from a clean clone?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Clone it, train the model with one command, start the service with another and send requests that return versioned predictions.
2. Any four of: intended use, training data, evaluation results, results by group, limitations, ethical considerations, monitoring plan.
3. It proves the result does not depend on hidden local state and that others can rebuild and maintain it.

**Competency:** `AI_ML_OPS_01`

**Evidence:** Student submits an updated framing and a working starter repository.

## 5. Module project: churn prediction service

### Scenario

A mobile network provider loses about 2% of its prepaid and contract customers each month. Its retention team can contact 500 customers a week with a retention offer. The company wants a service that produces a weekly ranked contact list and can also score individual customers on demand.

### Functional requirements

1. A training pipeline that takes the raw extracts (customers, monthly usage, support tickets), builds time-correct features as of a given date and trains a model with cross-validation.
2. Experiment tracking with MLflow and a registered production model.
3. A FastAPI service with `/predict` (single customer) and `/health`, returning probability, decision and model version, with input validation.
4. A batch job that writes the weekly top 500 with run ID and timestamp, safe to re-run.
5. A monitoring report with PSI for every input feature and for predictions, comparing the latest week with the training data.
6. A model card including performance by age band and province.

### Non-functional requirements

- One-command training and serving (Makefile or task runner), Docker image for the API.
- At least 20 tests covering features, pipeline, API and batch job.
- No leakage: features use only data before the prediction date, and splits are time-based.
- Precision at 500 on the held-out final month must beat the rule-based baseline.

### Deliverables

- Git repository with README, lock file, code, tests, Dockerfile and model card.
- A 5-minute recorded walkthrough or live demonstration.
- A one-page summary for the retention manager.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Problem framing, baseline and metric choice | 10 |
| Data preparation and leakage prevention | 15 |
| Modelling, tuning and comparison with baseline | 15 |
| Evaluation quality: right metrics, held-out test, fairness slices | 15 |
| Reproducibility and experiment tracking | 10 |
| API and batch job: correctness, validation, tests, Docker | 20 |
| Monitoring and retraining policy | 10 |
| Model card and stakeholder summary | 5 |

Total: 100 marks.

## 7. Automated tests

- Clean-clone build: `make setup train` completes and logs a run to MLflow.
- Leakage test: features are recomputed with a prediction date, and the platform checks that no record after that date contributes.
- Hidden test month: the platform scores the hidden final month and computes precision at 500, which must beat the baseline.
- API contract tests: valid requests return probability, decision and model version; invalid requests return 422; `/health` returns 200.
- Batch idempotency: running the batch job twice for the same week produces the same 500 rows with no duplicates.
- Monitoring: the report runs on a drifted sample supplied by the platform and flags the drifted features.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: metrics, validation, leakage, model families | 15 |
| B | Short answers: choose metrics for three scenarios, explain a confusion matrix, design a split strategy | 20 |
| C | Case study: diagnose an ML system with falling performance from supplied monitoring data, and propose fixes and a retraining plan | 25 |

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_ML_DATA_01` | 01, 02, 03, 04, 05, 06 | Student maps lifecycle stages to artefacts and risks for a new case. Student produces a framing with a precise target, action, metrics and baseline. Student's EDA report links each finding to a modelling decision. Student engineers time-correct features and measures their effect. Student prepares mixed data types with justified choices. Student finds and fixes leakage and reports corrected performance. |
| `AI_ML_MODELLING_01` | 07, 08, 11, 13 | Student builds baselines, tunes regularisation and interprets coefficients. Student compares tree-based models and diagnoses overfitting from train and validation scores. Student tunes a model with cross-validation and reports mean and variability. Student delivers a cross-validated pipeline saved with its version information. |
| `AI_ML_EVALUATION_01` | 09, 10, 12, 14, 15 | Student evaluates a model with appropriate metrics and links the choice to the business action. Student reports regression errors in business units and identifies a systematic error from residuals. Student compares imbalance techniques and recommends one using costs. Student produces global and local explanations and communicates them without causal claims. Student produces a sliced fairness analysis with a documented mitigation. |
| `AI_ML_OPS_01` | 16, 17, 18, 19, 20 | Student's best model is registered and reproducible from a clean clone with one command. Student's containerised API passes its test suite and returns versioned predictions. Student implements an idempotent batch scoring job with run tracking. Student implements drift monitoring and a documented retraining policy. Student submits an updated framing and a working starter repository. |

## 10. AI tutor notes

- **Leakage first:** when a student reports a surprisingly high score, the tutor asks leakage questions before celebrating: how was the split made, when were features recorded, where was preprocessing fitted.
- **Metric reasoning:** the tutor asks what action the prediction drives before discussing which metric to use.
- **Debugging pipelines:** for ColumnTransformer errors, the tutor asks for the column lists and dtypes, and explains the cause.
- **Fairness:** the tutor supports students in choosing relevant groups and lawful attributes, and in writing limitations honestly.
- **Project integrity:** the tutor reviews designs and code the student has written, explains concepts and suggests tests, but does not produce the project solution.

## 11. Production notes

- **Demonstrations:** model training demos are pre-run so video shows results without waiting. Code is shown in the editor and output in the terminal; long-running steps are cut with a visible time skip label.
- **Reusable visuals:** confusion matrix, precision-recall curve, drift histogram and pipeline diagram components are built once in Remotion and reused in AI 04 and AI 09.
- **Datasets:** the telecoms, fraud and bakery datasets are synthetic, generated with known drift and leakage traps for teaching.
- **Voice:** pronunciation entries for scikit-learn, MLflow, XGBoost, LightGBM, SHAP and PSI.

## 12. Completion criteria

A student completes AI 03 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 02, 06, 09, 13, 16, 17 and 19.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
