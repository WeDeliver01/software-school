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

@@LESSON_TABLE@@

## 4. Detailed instructional design

=== 01 | The Machine Learning Project Lifecycle | Foundation · 35-45 minutes | AI_ML_DATA_01
O: Describe the stages of an ML project from framing to monitoring.
O: Explain why most ML effort goes into data and deployment rather than modelling.
O: Identify the artefacts each stage produces.
N: A model in a notebook is not a product. Machine learning engineering is the discipline of turning a promising model into a reliable system.
N: The lifecycle runs from framing the problem and defining success, through data collection and preparation, modelling and evaluation, to deployment, monitoring and retraining. Teams loop back often: monitoring reveals drift, which leads to new data and a new model.
N: In real projects, the model code is a small part of the system. Data pipelines, validation, serving, monitoring and configuration take most of the effort and cause most of the failures.
N: Each stage produces artefacts that others can inspect: a problem statement, a data report, a versioned dataset, an experiment log, a model card, an API and a monitoring dashboard. You will produce all of them in this module.
V: Lifecycle loop diagram with stages lighting up in order and a feedback arrow from monitoring back to data.
V: Proportional diagram of an ML system where the model is a small box surrounded by data, serving and monitoring components.
V: Artefact shelf filling up with one document or file per stage.
D: Walk through the module project, churn prediction for a telecoms company, and name the artefact each stage will produce.
P: For a fraud detection system at a small online shop, list each lifecycle stage, the artefact it produces and one risk at that stage.
Q: Why is a trained model in a notebook not yet a product?
A: It lacks reliable data pipelines, validation, serving, monitoring and retraining, which are needed for it to work consistently for users.
Q: Which stage often sends a team back to data collection?
A: Monitoring, when it reveals drift or falling performance.
Q: Name three artefacts of an ML project.
A: Any three of: problem statement, data quality report, versioned dataset, experiment log, model card, API, monitoring dashboard.
E: Student maps lifecycle stages to artefacts and risks for a new case.

=== 02 | Framing ML Problems and Success Metrics | Foundation · 45-55 minutes | AI_ML_DATA_01
O: Translate a business goal into a prediction target.
O: Define offline metrics and business metrics, and how they relate.
O: Decide whether ML is justified using a baseline.
N: Projects fail most often because the wrong problem was solved. "Reduce churn" is a goal. "Predict which customers will cancel in the next 30 days, so the retention team can contact the top 500 each week" is an ML problem.
N: A good framing states the prediction target, the time window, who acts on the prediction and how. That action determines which errors matter. If the team can only call 500 customers, precision among the top 500 matters more than overall accuracy.
N: Define two kinds of metric: offline metrics you can compute on historical data, such as recall at the top 500, and business metrics you track after launch, such as churn rate among contacted customers.
N: Before any model, build a baseline. A simple rule, such as "customers whose usage dropped by half last month", sets the bar. If ML cannot beat it clearly, do not ship ML.
V: Funnel from vague goal to precise ML problem statement with each clarifying question shown.
V: Two-row table connecting offline metrics to business metrics with arrows.
V: Bar chart comparing a rule baseline and a model, with the minimum useful improvement marked.
D: Rewrite three vague goals as ML problem statements: reduce churn, speed up loan decisions, improve stock availability. For each, identify the target, window, action and metric.
P: Write a one-page problem framing for the module project, including the target definition, the action, an offline metric, a business metric and a rule-based baseline.
Q: What four elements should an ML problem framing include?
A: The prediction target, the time window, who acts on the prediction and how, and the metric that reflects that action.
Q: Why build a rule-based baseline first?
A: It sets a reference point. If a model cannot beat a simple rule meaningfully, its extra cost and complexity are not justified.
Q: What is the difference between an offline metric and a business metric?
A: An offline metric is computed on historical data before launch. A business metric measures real outcomes after the model is used.
E: Student produces a framing with a precise target, action, metrics and baseline.

=== 03 | Exploratory Data Analysis for ML | Data · 55-65 minutes | AI_ML_DATA_01
O: Profile a dataset systematically.
O: Examine the target distribution and its relationship with features.
O: Record findings that affect modelling decisions.
N: Exploratory data analysis, EDA, is how you learn what the data can and cannot support before you trust any model built on it.
N: Work systematically: size and types, missing values, distributions of each feature, the target distribution, relationships between features and the target, and time patterns.
N: Look especially for warning signs: a feature that predicts the target almost perfectly may contain information from the future, categories with very few rows, values that changed meaning over time and duplicated customers.
N: Write findings down as decisions. "Monthly charges are skewed, so use a tree model or log transform" is useful. A notebook full of charts with no conclusions is not.
V: EDA checklist on screen, ticked off as each step runs.
V: Churn rate by contract type as a bar chart, with the strong effect highlighted.
V: A suspiciously perfect feature flagged with a warning icon.
D: ```python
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
P: Perform EDA on the telecoms churn dataset and write an EDA report with at least eight findings, each followed by the modelling decision it implies.
Q: Why examine the target distribution early?
A: It reveals class imbalance, which affects the choice of metrics, splits and models.
Q: What might a feature that predicts the target almost perfectly indicate?
A: Data leakage, such as information recorded after the outcome occurred.
Q: Why should EDA findings be written as decisions?
A: So the analysis directly informs modelling choices and can be reviewed and reproduced.
E: Student's EDA report links each finding to a modelling decision.

=== 04 | Feature Engineering | Data · 55-65 minutes | AI_ML_DATA_01
O: Create informative features from raw columns.
O: Build time-based and aggregate features correctly.
O: Explain why feature quality often matters more than model choice.
N: Models only see the features you give them. Turning raw data into informative features is often the biggest lever on performance.
N: Common techniques include ratios, such as charges per month of tenure, differences, such as usage change from last month, counts and aggregates, such as support calls in the last 90 days, and date parts, such as day of week.
N: Time-based features must only use information available at prediction time. If you predict churn on the first of the month, every feature must be calculated from data before that date. This "as of" discipline prevents leakage.
N: Domain knowledge is a feature engineer's best tool. Ask the people who run the business which signals they watch.
V: Raw usage table transformed into engineered features with arrows showing each calculation.
V: Timeline with a prediction date marker; data to the left is allowed, data to the right is crossed out.
V: Model score improving more from new features than from switching algorithm.
D: ```python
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
P: Engineer at least six features for the churn dataset, including two time-window aggregates, and show their effect on a baseline logistic regression score.
Q: What does "as of" discipline mean in feature engineering?
A: Every feature is calculated only from data available before the prediction time.
Q: Give two examples of engineered features for churn prediction.
A: For example: change in usage over the last month, support calls in the last 90 days, charges per month of tenure or days since last top-up.
Q: Why consult domain experts when engineering features?
A: They know which behaviours signal the outcome and can suggest features the data alone would not reveal.
E: Student engineers time-correct features and measures their effect.

=== 05 | Missing Data, Categorical and Text Features | Data · 55-65 minutes | AI_ML_DATA_01
O: Choose imputation strategies and add missing indicators.
O: Encode categorical features with one-hot and ordinal encoding.
O: Turn short text into features with TF-IDF.
N: Real data has gaps. You can drop rows, impute a value such as the median or a constant, or let the model handle missing values. Adding a flag that records whether a value was missing often helps, because missingness itself can be informative.
N: Models need numbers. One-hot encoding creates a column per category and suits categories without order, such as province. Ordinal encoding maps ordered categories, such as contract length, to numbers. Categories with hundreds of values need grouping or target-aware techniques used carefully.
N: Short text, such as the reason a customer gave when calling support, can be converted to features with TF-IDF, which weighs words by how distinctive they are. In AI 05 to AI 07 you will use embeddings for richer text representations.
N: Every one of these transformations must be learned from the training data only, then applied to validation and test data. The next lessons show how pipelines enforce this.
V: Table with gaps filled by median imputation, and a new "was missing" column appearing.
V: Province column expanding into one-hot columns.
V: Support notes turning into a sparse TF-IDF matrix with distinctive words highlighted.
D: ```python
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
P: Prepare the churn dataset's missing values, categorical columns and support notes, justifying each choice in a short table.
Q: Why add a missing-value indicator?
A: Whether a value was missing can itself carry information that predicts the target.
Q: When is one-hot encoding preferred over ordinal encoding?
A: When categories have no natural order, such as province or payment method.
Q: Why must imputation values be learned only from the training data?
A: Using statistics from validation or test data leaks information and gives optimistic results.
E: Student prepares mixed data types with justified choices.

=== 06 | Splits, Validation and Data Leakage | Evaluation · 50-60 minutes | AI_ML_DATA_01
O: Create train, validation and test splits, including time-based and grouped splits.
O: Identify common sources of leakage.
O: Explain why the test set is used once.
N: The training set fits the model. The validation set is used to compare models and tune settings. The test set is held back and used once at the end to estimate real performance.
N: The split must match how the model will be used. For predictions about the future, split by time: train on earlier months, test on later ones. If one customer appears many times, split by customer so the same customer is not in both training and test data.
N: Leakage is any way information unavailable at prediction time reaches the model. Examples include features recorded after the outcome, preprocessing fitted on all data and duplicates across splits. Leakage creates models that look excellent and fail in production.
N: Each time you look at the test set and change something, it becomes less trustworthy. Treat it as a final exam taken once.
V: Dataset bar split into train, validation and test with their roles labelled.
V: Time-based split on a timeline, with a random split shown leaking future rows into training.
V: Leakage detective board with three suspects: future features, global preprocessing, duplicate rows.
D: ```python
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
P: Review the provided notebook, which reports 99% accuracy, find the three leakage problems it contains, fix them and report the corrected performance.
Q: What is the purpose of the validation set?
A: To compare models and tune hyperparameters without touching the test set.
Q: When should data be split by time?
A: When the model will predict future outcomes, so evaluation reflects performance on later data.
Q: Give two common causes of data leakage.
A: Any two of: features recorded after the outcome, preprocessing fitted on all data, duplicates or the same entity across splits, target information encoded in identifiers.
E: Student finds and fixes leakage and reports corrected performance.

=== 07 | Baselines and Linear Models with scikit-learn | Modelling · 50-60 minutes | AI_ML_MODELLING_01
O: Use the scikit-learn fit and predict interface.
O: Build dummy and logistic regression baselines.
O: Interpret linear model coefficients and regularisation.
N: scikit-learn gives every model the same interface: fit on training data, predict or predict_proba on new data. Learning it once lets you try many models quickly.
N: Start with a dummy model that always predicts the most common class. On imbalanced data, it can show surprisingly high accuracy, which is a reminder that accuracy alone can mislead.
N: Logistic regression is the standard first real model for classification. It is fast, stable and its coefficients show how each standardised feature pushes the prediction.
N: Regularisation adds a penalty for large coefficients, which reduces overfitting. In scikit-learn, smaller values of C mean stronger regularisation. L1 regularisation can shrink some coefficients to exactly zero, which acts as feature selection.
V: fit and predict interface drawn as a common socket that different model plugs fit into.
V: Dummy model accuracy shown at 80% on imbalanced data, with recall at zero.
V: Coefficient bar chart shrinking as regularisation strength increases.
D: ```python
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
P: Train logistic regression on the churn features with C values from 0.001 to 100, plot validation performance against C and interpret the three largest coefficients.
Q: Why can a dummy classifier achieve high accuracy on imbalanced data?
A: Always predicting the majority class is correct for most examples, even though it never finds the minority class.
Q: In scikit-learn's LogisticRegression, what does a smaller C mean?
A: Stronger regularisation.
Q: What can L1 regularisation do to coefficients?
A: Shrink some exactly to zero, effectively removing those features.
E: Student builds baselines, tunes regularisation and interprets coefficients.

=== 08 | Decision Trees and Ensembles | Modelling · 60-70 minutes | AI_ML_MODELLING_01
O: Explain how decision trees split data.
O: Explain bagging (random forests) and boosting (gradient-boosted trees).
O: Train and compare tree-based models.
N: A decision tree asks a sequence of yes or no questions about features, such as "is the contract month-to-month?", choosing at each step the split that best separates the classes. Trees handle non-linear relationships and mixed feature types, but a single deep tree overfits easily.
N: A random forest trains many trees on random samples of rows and features and averages their votes. This is bagging, and it reduces overfitting.
N: Gradient boosting builds trees one after another, each correcting the errors of the ones before. Implementations such as HistGradientBoostingClassifier, XGBoost and LightGBM are often the strongest choice for tabular business data.
N: Stronger models are harder to explain and easier to overfit, so compare them against your baseline on validation data and keep the simplest model that meets the need.
V: A tree growing split by split on a two-feature scatter plot, with the decision regions shown.
V: Forest of trees voting on one example.
V: Boosting sequence where each new tree focuses on the points the previous ones got wrong.
D: ```python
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
P: Compare logistic regression, a random forest and gradient boosting on the churn data. Report training and validation scores and explain any overfitting you see.
Q: Why does a single deep decision tree tend to overfit?
A: It can keep splitting until it fits individual training examples, including noise.
Q: What is the difference between bagging and boosting?
A: Bagging trains models independently on random samples and averages them. Boosting trains models sequentially, each correcting the previous ones' errors.
Q: Which model family is often strongest on tabular business data?
A: Gradient-boosted decision trees.
E: Student compares tree-based models and diagnoses overfitting from train and validation scores.

=== 09 | Classification Metrics | Evaluation · 60-70 minutes | AI_ML_EVALUATION_01
O: Build and read a confusion matrix.
O: Compute precision, recall, F1, ROC AUC and average precision.
O: Choose metrics that match the business action.
N: A confusion matrix counts true positives, false positives, true negatives and false negatives. Every classification metric is built from it.
N: Precision asks: of the customers we flagged, how many really churned? Recall asks: of the customers who churned, how many did we flag? Improving one usually lowers the other. F1 is their harmonic mean.
N: ROC AUC measures how well the model ranks positives above negatives across all thresholds. On heavily imbalanced data, the precision-recall curve and average precision are more informative, because ROC AUC can look good even when precision is poor.
N: Choose the metric from the action. If the retention team can call 500 customers, measure precision at 500. If missing a fraud case is very costly, prioritise recall.
V: Confusion matrix grid filling in as predictions are compared with reality.
V: Precision and recall shown as two different denominators on the same matrix.
V: ROC and precision-recall curves side by side for an imbalanced problem.
D: ```python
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
P: Evaluate your best churn model with a confusion matrix, precision, recall, PR AUC and precision at the top 500. Recommend a threshold or list size, with reasons.
Q: Define precision and recall.
A: Precision is true positives divided by all predicted positives. Recall is true positives divided by all actual positives.
Q: Why is the precision-recall curve preferred over ROC on highly imbalanced data?
A: ROC AUC can remain high when false positives are numerous relative to the rare positives. Precision directly reflects that problem.
Q: What metric suits a team that can contact only the top 500 customers each week?
A: Precision at 500 (or recall at 500), measured on the top 500 ranked customers.
E: Student evaluates a model with appropriate metrics and links the choice to the business action.

=== 10 | Regression Metrics | Evaluation · 40-50 minutes | AI_ML_EVALUATION_01
O: Compute MAE, RMSE, MAPE and R squared.
O: Choose a regression metric for a business context.
O: Analyse residuals to find systematic errors.
N: For predicting numbers, such as delivery times or demand, the metric must reflect what errors cost.
N: Mean absolute error is the average size of the error in the original units: "on average we are 2.3 days off". Root mean squared error penalises large errors more. Mean absolute percentage error expresses errors relative to the true value but breaks down near zero. R squared shows the share of variance explained.
N: Always plot residuals, the differences between predictions and truth. Patterns in residuals, such as consistent under-prediction for large orders, show where the model is systematically wrong.
N: Report errors in business terms. A stock planner understands "we over-order by about 40 loaves a day" better than "RMSE 52.3".
V: Error bars on predictions with MAE and RMSE calculated live.
V: Residual plot with a funnel shape revealing larger errors for larger values.
V: Metric card translating RMSE into loaves of bread per day.
D: ```python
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
P: Train a bakery demand model on the provided data, report MAE and RMSE in loaves, plot residuals by day of week and identify one systematic error.
Q: Which metric penalises large errors most heavily: MAE or RMSE?
A: RMSE, because errors are squared before averaging.
Q: Why does MAPE fail when true values are near zero?
A: Dividing by a value near zero makes percentage errors extremely large or undefined.
Q: What does a pattern in a residual plot indicate?
A: A systematic error the model has not captured, such as bias for certain ranges or groups.
E: Student reports regression errors in business units and identifies a systematic error from residuals.

=== 11 | Cross-Validation and Hyperparameter Tuning | Modelling · 55-65 minutes | AI_ML_MODELLING_01
O: Use k-fold and stratified cross-validation.
O: Tune hyperparameters with grid and randomised search.
O: Avoid overfitting to the validation data.
N: A single validation split can be lucky or unlucky. K-fold cross-validation splits the training data into k parts, trains k times, each time validating on a different part, and averages the scores. Stratified folds keep the class balance in each fold. For time-ordered data, use time series splits.
N: Hyperparameters are settings you choose rather than learn, such as tree depth or learning rate. Grid search tries every combination. Randomised search samples combinations and usually finds good settings faster.
N: Tuning many settings on the same validation data can overfit to it. Keep the test set untouched until the end, and prefer modest, well-understood search spaces.
N: Record the mean and the standard deviation across folds. A model that scores 0.86 plus or minus 0.01 is more trustworthy than one that scores 0.87 plus or minus 0.05.
V: Five-fold diagram with the validation fold moving across the data.
V: Grid search heat map of scores over two hyperparameters.
V: Time series split diagram with the training window expanding forward.
D: ```python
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
P: Tune your churn model with randomised search and 5-fold stratified cross-validation, report the mean and standard deviation of the score and compare it with the untuned model.
Q: What problem does k-fold cross-validation solve?
A: It reduces dependence on one lucky or unlucky split by averaging performance over several validation folds.
Q: What is a hyperparameter?
A: A setting chosen before training, such as tree depth or learning rate, rather than learned from the data.
Q: Why report the standard deviation across folds?
A: It shows how stable the performance is, which matters when comparing models.
E: Student tunes a model with cross-validation and reports mean and variability.

=== 12 | Imbalanced Data | Evaluation · 45-55 minutes | AI_ML_EVALUATION_01
O: Recognise the effects of class imbalance.
O: Apply class weights, resampling and threshold tuning.
O: Evaluate imbalanced problems correctly.
N: In many valuable problems, the interesting class is rare: fraud, equipment failure, churn. Models trained naively learn to favour the majority class.
N: The first remedy is the right metric: precision, recall and PR AUC rather than accuracy. The second is class weights, which make errors on the rare class cost more during training. Most scikit-learn models accept class_weight="balanced".
N: Resampling, by oversampling the minority class or undersampling the majority, can also help, but it must happen only inside the training folds. Resampling before splitting leaks duplicated examples into validation data.
N: Often the simplest and most effective step is threshold tuning: keep the model's probabilities and choose the decision threshold that best meets the business costs.
V: Pie chart with a thin fraud slice, then a model ignoring that slice.
V: Class weight dial increasing the penalty on minority errors.
V: Threshold slider on a precision-recall curve with the chosen operating point marked.
D: ```python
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
P: On the fraud dataset, compare class weighting, random undersampling inside the training folds and threshold tuning. Recommend one approach given that a missed fraud costs R4,000 and a review costs R60.
Q: Why should resampling happen only on training data?
A: Resampling before splitting can place copies of the same examples in validation data, which inflates scores.
Q: What does class_weight="balanced" do?
A: Weights each class inversely to its frequency, so errors on the rare class count more during training.
Q: Why is threshold tuning often effective for imbalanced problems?
A: The model may rank examples well already. Choosing a threshold that matches the costs of errors improves decisions without retraining.
E: Student compares imbalance techniques and recommends one using costs.

=== 13 | scikit-learn Pipelines | Modelling · 55-65 minutes | AI_ML_MODELLING_01
O: Combine preprocessing and models in a Pipeline and ColumnTransformer.
O: Explain how pipelines prevent leakage during cross-validation.
O: Save and load a fitted pipeline.
N: A pipeline chains preprocessing steps and a model into one object. When you call fit, each step is fitted on the training data only, then applied in order. When you call predict, the same fitted steps transform new data.
N: ColumnTransformer applies different preprocessing to different columns: imputation and scaling for numbers, imputation and one-hot encoding for categories, TF-IDF for text.
N: Pipelines prevent leakage automatically in cross-validation, because preprocessing is refitted inside each fold. They also prevent training and serving skew: the exact same transformations run in production as in training.
N: A fitted pipeline can be saved with joblib and loaded by the API. Save the library versions with it, because a pipeline saved with one version may not load correctly with another.
V: Pipeline drawn as connected stages: imputer, encoder, scaler, model.
V: ColumnTransformer splitting the table into numeric, categorical and text branches that merge again.
V: Training pipeline and serving pipeline shown as the same object, with a mismatched hand-written version crossed out.
D: ```python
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
P: Rebuild your churn solution as a single pipeline with a ColumnTransformer, run cross-validation on the whole pipeline and save it together with a versions file.
Q: How do pipelines prevent leakage during cross-validation?
A: Preprocessing steps are fitted inside each training fold only, so validation data never influences them.
Q: What is training and serving skew?
A: Differences between how data is transformed in training and in production, which make predictions wrong.
Q: Why save library versions alongside a saved pipeline?
A: A pipeline saved with one library version may fail to load or behave differently with another.
E: Student delivers a cross-validated pipeline saved with its version information.

=== 14 | Model Interpretability | Evaluation · 50-60 minutes | AI_ML_EVALUATION_01
O: Compute permutation feature importance.
O: Explain individual predictions with SHAP values.
O: Use explanations to debug models and communicate with stakeholders.
N: Stakeholders will ask why the model made a prediction, and you need to know whether it learned something sensible.
N: Permutation importance measures how much a model's score drops when one feature's values are shuffled. Features whose shuffling hurts most matter most to the model. It works for any model.
N: SHAP values explain individual predictions, showing how much each feature pushed this customer's churn probability up or down from the average.
N: Explanations are also a debugging tool. If customer ID is the most important feature, something is wrong. Remember that explanations describe what the model uses, not what causes churn in the real world.
V: Bar chart of permutation importances with error bars.
V: SHAP waterfall chart for one customer, from the average prediction to the final probability.
V: Suspicious importance chart where an ID column ranks first, flagged as a bug.
D: ```python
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
P: Produce permutation importances and SHAP explanations for three customers in your churn model, and write a half-page explanation for the retention manager that avoids causal claims.
Q: How does permutation importance work?
A: It shuffles one feature's values and measures how much the model's score drops.
Q: What do SHAP values describe for a single prediction?
A: How much each feature contributed to moving the prediction away from the average prediction.
Q: Do feature importances show what causes the outcome?
A: No. They show what the model relies on, which may reflect correlations rather than causes.
E: Student produces global and local explanations and communicates them without causal claims.

=== 15 | Fairness Assessment | Evaluation · 50-60 minutes | AI_ML_EVALUATION_01
O: Measure performance across demographic or customer groups.
O: Explain common fairness metrics and their trade-offs.
O: Recommend mitigations and document limitations.
N: A model can perform well on average and poorly for a particular group. Fairness assessment starts by slicing your metrics by group: age band, province, language or other attributes relevant to the context and permitted by law.
N: Common fairness measures compare selection rates across groups, known as demographic parity, or compare error rates, such as false positive or true positive rates, known as equalised odds. These measures can conflict, so the choice depends on the harm you are trying to avoid.
N: Removing a sensitive attribute does not make a model fair, because other features can act as proxies. Postcode can stand in for income or race.
N: Mitigations include better data for under-represented groups, group-aware thresholds where lawful, constraints during training and human review. Document what you measured, what you found and what limitations remain, in a model card.
V: Overall accuracy bar beside per-group bars, one group noticeably lower.
V: Two fairness definitions compared on the same confusion matrices.
V: Postcode feature shown correlating with a removed sensitive attribute.
D: ```python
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
P: Slice your churn model's precision and recall by age band and province, compute selection rates and write a fairness section for its model card with at least one mitigation.
Q: Why is overall accuracy insufficient for assessing fairness?
A: A model can perform well on average while performing much worse for a specific group.
Q: Does removing a sensitive attribute guarantee fairness?
A: No. Other features can act as proxies for it.
Q: What is the difference between demographic parity and equalised odds?
A: Demographic parity compares selection rates across groups. Equalised odds compares error rates, such as true and false positive rates, across groups.
E: Student produces a sliced fairness analysis with a documented mitigation.

=== 16 | Experiment Tracking and Reproducibility | MLOps · 50-60 minutes | AI_ML_OPS_01
O: Track parameters, metrics and artefacts with MLflow.
O: Make training reproducible with fixed seeds, versioned data and pinned dependencies.
O: Register and version models.
N: After a week of experiments, can you say exactly which data, code and settings produced your best model? Without tracking, the answer is usually no.
N: MLflow records each training run: the parameters, the metrics, the code version and artefacts such as the fitted pipeline and plots. You can compare runs in a web interface and promote the best to a model registry with a version number.
N: Reproducibility needs more than tracking. Fix random seeds, version the dataset or record its hash, pin dependency versions in a lock file and keep training code in Git, not only in notebooks.
N: A good test of reproducibility: a teammate clones the repository, runs one command and gets the same metrics.
V: MLflow run table with parameters and metrics, two runs compared side by side.
V: Model registry with versions and stages: candidate, production, archived.
V: Reproducibility checklist: seed, data hash, lock file, Git commit.
D: ```python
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
P: Track at least eight churn experiments in MLflow, register the best model and add a make train command that reproduces its metrics from a clean clone.
Q: What does experiment tracking record?
A: Parameters, metrics, code version, data version and artefacts for each training run.
Q: Name three practices that make training reproducible.
A: Fixed random seeds, versioned or hashed data, pinned dependencies and training code in version control. Any three.
Q: What is a model registry used for?
A: Storing versioned models with their status, such as candidate or production, so deployments are traceable.
E: Student's best model is registered and reproducible from a clean clone with one command.

=== 17 | Serving Models through an API | MLOps · 60-70 minutes | AI_ML_OPS_01
O: Serve a saved pipeline with FastAPI.
O: Validate inputs with Pydantic and return clear errors.
O: Test the API and package it with Docker.
N: To be useful, a model must be reachable by other software. A small HTTP API is the most common way.
N: FastAPI with Pydantic lets you declare the expected input fields and types. Invalid requests are rejected with a clear 422 error before they reach the model, which protects it from nonsense input.
N: Load the model once when the application starts, not on every request. Return the probability, the decision and the model version, so every prediction can be traced back to the model that made it.
N: Test the API like any backend from Programme A: valid requests, invalid requests and edge cases. Package it in a Docker image with pinned dependencies, so the environment in production matches the one you tested.
V: Request flow: client, FastAPI validation, pipeline, response with probability and model version.
V: Invalid request rejected at the validation gate with a 422 response.
V: Docker image layers: Python base, dependencies, model file, application code.
D: ```python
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
P: Serve your registered churn pipeline with FastAPI, write at least eight pytest tests with FastAPI's TestClient and build a Docker image that passes the tests.
Q: Why load the model at start-up rather than per request?
A: Loading is slow. Loading once keeps responses fast and avoids repeated disk reads.
Q: What does Pydantic validation provide for a model API?
A: It checks field presence, types and ranges, and rejects invalid input with clear errors before it reaches the model.
Q: Why include the model version in every response?
A: So each prediction can be traced to the exact model that produced it for debugging and auditing.
E: Student's containerised API passes its test suite and returns versioned predictions.

=== 18 | Batch and Real-Time Inference | MLOps · 40-50 minutes | AI_ML_OPS_01
O: Compare batch and real-time inference.
O: Choose an inference pattern from latency, volume and cost needs.
O: Implement a scheduled batch scoring job.
N: Not every prediction needs an API. Real-time inference answers one request at a time within milliseconds, which suits decisions made while a user waits, such as fraud checks at checkout.
N: Batch inference scores many records on a schedule, such as every customer each Monday, and stores the results in a table. It is simpler, cheaper and easier to monitor. Weekly churn lists suit batch scoring.
N: Some systems combine both: batch scores updated nightly, and real-time scoring for new customers.
N: Whichever you choose, use the same saved pipeline, log every run and make the job safe to re-run without duplicating results.
V: Two lanes: a single request answered in milliseconds, and a nightly job scoring a large table.
V: Decision matrix: latency needed, volume, cost, freshness.
V: Batch job writing scores with a run ID into a results table.
D: Show a batch scoring script that loads the registered pipeline, scores all active customers from a CSV extract, writes results with a run ID and timestamp and is scheduled with cron or a GitHub Actions schedule.
P: Implement batch scoring for the churn model, writing the top 500 customers with their probability and run ID, and show that re-running the job does not create duplicate records.
Q: When is batch inference more appropriate than real-time inference?
A: When predictions are not needed instantly, such as a weekly contact list, and lower cost and simpler operation matter.
Q: Give an example that requires real-time inference.
A: Fraud screening during checkout, or any decision made while a user waits.
Q: Why should a batch job be safe to re-run?
A: Failures and retries happen. Re-running must not create duplicate or conflicting results.
E: Student implements an idempotent batch scoring job with run tracking.

=== 19 | Monitoring, Drift and Retraining | MLOps · 55-65 minutes | AI_ML_OPS_01
O: Distinguish data drift, concept drift and operational failures.
O: Measure drift with the population stability index and distribution tests.
O: Define a retraining policy and alert thresholds.
N: Models decay. Customer behaviour changes, a new competitor launches or a data source changes format. Monitoring tells you when the model no longer reflects reality.
N: Data drift means the input distributions change. Concept drift means the relationship between inputs and the outcome changes, so the same inputs now lead to different results. Operational failures, such as missing fields or a slow API, are the most common problems of all.
N: Monitor in layers: service health, input data quality, input drift, prediction distribution and, when true outcomes arrive, actual performance. The population stability index, PSI, is a simple drift measure: values above about 0.2 usually deserve investigation.
N: Define a retraining policy in advance: retrain on a schedule, when drift or performance thresholds are crossed, or both, and always validate the new model against the current one before promotion.
V: Two histograms of monthly charges, training month and current month, drifting apart with the PSI value updating.
V: Monitoring layers stacked: health, data quality, drift, predictions, outcomes.
V: Retraining flow: alert, retrain, compare with current model, promote or reject.
D: ```python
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
P: Add a monitoring report to your churn service that computes PSI for each input feature and the prediction distribution weekly, and write a retraining policy with thresholds and an approval step.
Q: What is the difference between data drift and concept drift?
A: Data drift is a change in input distributions. Concept drift is a change in the relationship between inputs and the outcome.
Q: What PSI value commonly triggers investigation?
A: Around 0.2 or more.
Q: Why validate a retrained model against the current one before promotion?
A: A new model can be worse, for example if recent data is noisy or broken. Comparison prevents regressions.
E: Student implements drift monitoring and a documented retraining policy.

=== 20 | Module Project Workshop: Churn Prediction Service | Project · 90 minutes plus independent work | AI_ML_OPS_01
O: Plan the end-to-end churn prediction service.
O: Apply the lifecycle, evaluation and operations practices from the module.
O: Prepare a model card and a stakeholder presentation.
N: The module project brings everything together. You will build a churn prediction service for a telecoms provider, from raw data to a monitored API, as an ML engineer would at work.
N: Your service must be reproducible, tested and explainable. The assessors will clone your repository, run one command to train and another to start the service, and send requests to it.
N: The model card is as important as the model. It states the intended use, the data, the evaluation results by group, the limitations and the monitoring plan.
V: Project architecture diagram: data, training pipeline, MLflow, registry, API, batch job, monitoring report.
V: Model card template with each section highlighted.
V: Assessment flow: clone, train, serve, test, review.
D: Demonstrate the starter repository with its Makefile targets (setup, train, test, serve, batch, monitor), the data folder and the model card template.
P: Set up the starter repository, run the baseline target and submit your problem framing from Lesson 02, updated with what you have learned since.
Q: What must assessors be able to do with your repository?
A: Clone it, train the model with one command, start the service with another and send requests that return versioned predictions.
Q: Name four sections of a model card.
A: Any four of: intended use, training data, evaluation results, results by group, limitations, ethical considerations, monitoring plan.
Q: Why must the project be reproducible from a clean clone?
A: It proves the result does not depend on hidden local state and that others can rebuild and maintain it.
E: Student submits an updated framing and a working starter repository.

=== end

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

@@COMPETENCY_MAP@@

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
