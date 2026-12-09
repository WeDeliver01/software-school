# AI 09: AI Evaluation, Safety and Production

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Advanced · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Advanced |
| Estimated duration | 5-6 weeks, 8-10 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, NumPy, pytest, GitHub Actions, OpenTelemetry, Prometheus and Grafana (or an equivalent observability platform), the Anthropic Python SDK, Docker |
| Prerequisites | AI 06, AI 07 and AI 08 |
| Module project | Production readiness review: take an AI 06, 07 or 08 project to production standard with an evaluation suite, red-team report, monitoring, incident runbook and governance pack |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 09 brings together the operational discipline that separates a demonstration from a system people can depend on. Students build rigorous evaluation with sound statistics, test systems adversarially, defend against injection and misuse, assess fairness across the languages and groups their users belong to, meet privacy and AI regulation, monitor systems in production, manage cost and capacity, handle model upgrades and incidents, and document AI systems for governance. The module project applies all of this to a system the student has already built.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Run evaluation-driven development with versioned evaluation sets and appropriate grading methods.
2. Build, calibrate and validate LLM judges.
3. Apply statistics to evaluation results, including confidence intervals and paired comparisons.
4. Gate releases with regression evaluations in CI/CD.
5. Red-team AI systems and implement defence in depth against prompt injection and misuse.
6. Assess bias and performance across user groups and languages.
7. Apply POPIA, the EU AI Act and AI management frameworks to AI systems.
8. Monitor AI systems in production for quality, drift, safety, cost and performance.
9. Manage model upgrades, self-hosting decisions and capacity.
10. Respond to AI incidents and produce governance documentation.

## 3. Lesson plan

@@LESSON_TABLE@@

## 4. Detailed instructional design

=== 01 | Evaluation-Driven Development | Evaluation · 40-50 minutes | AI_EVAL_SYSTEM_01
O: Explain why AI systems need evaluation-driven development.
O: Describe the evaluation lifecycle from success criteria to production feedback.
O: Distinguish offline evaluation, online evaluation and monitoring.
N: Traditional software is tested against exact expected outputs. AI systems produce varied outputs, so you define success criteria and measure how often the system meets them. Without measurement, every change is a guess.
N: Evaluation-driven development starts with success criteria agreed with stakeholders: what a good answer is, which errors are unacceptable and what thresholds must be met. You build an evaluation set, measure a baseline and then change one thing at a time, measuring each change.
N: Offline evaluation runs before release on fixed datasets. Online evaluation measures behaviour with real users, through A/B tests and feedback. Monitoring watches production continuously for problems. Production failures become new evaluation cases, closing the loop.
V: Evaluation lifecycle loop: criteria, dataset, baseline, change, measure, release, monitor, new cases.
V: Offline, online and monitoring compared by timing and data source.
V: Two prompt versions compared on a scoreboard instead of by impression.
D: Show two prompt versions that look equally good on three hand-picked examples, then run both on 100 evaluation cases and show a clear difference that the examples hid.
P: Write success criteria with measurable thresholds for one of your earlier AI projects, agreed with a peer acting as the stakeholder.
Q: Why do AI systems need evaluation rather than only exact-output tests?
A: Their outputs vary, so success must be measured against criteria across many cases.
Q: What is the difference between offline evaluation and monitoring?
A: Offline evaluation tests fixed datasets before release; monitoring watches live production behaviour continuously.
Q: How do production failures improve evaluation?
A: They are added as new cases to the evaluation set.
E: Student writes measurable success criteria with thresholds.

=== 02 | Designing Evaluation Sets | Evaluation · 55-65 minutes | AI_EVAL_SYSTEM_01
O: Build evaluation sets that represent real use, including edge cases.
O: Use slices to measure performance on important subgroups.
O: Version evaluation sets and avoid contamination.
N: An evaluation set should look like real traffic. Start from real, anonymised user inputs where possible, and add cases for known risks: edge cases, ambiguous requests, out-of-scope requests, adversarial inputs and questions with no answer.
N: Tag cases with slices, such as language, task type, customer segment and difficulty. An overall score can hide a serious failure on one slice, such as isiZulu questions or long documents.
N: Synthetic cases generated by a model can fill gaps quickly. Review them, because generated data tends to be easier and less varied than real data.
N: Version the set in source control with a changelog. Keep a held-out portion that is never used while tuning prompts, so you can detect overfitting to the visible cases. Make sure evaluation cases do not leak into prompts as examples.
V: Evaluation set table with slice tags.
V: Overall score of 88% hiding a 61% score on one slice.
V: Visible and held-out portions of the set with their uses.
D: Build an evaluation set for the AI 06 support assistant from 60 anonymised real requests and 40 targeted cases, tag slices and show the per-slice baseline.
P: Build a versioned evaluation set of at least 100 cases for your project, with at least four slice tags, a held-out portion and a README explaining sources and coverage.
Q: Why tag evaluation cases with slices?
A: To reveal poor performance on subgroups that an overall score would hide.
Q: What is the risk of relying on synthetic evaluation cases?
A: They tend to be easier and less varied than real data, so they can overstate quality.
Q: Why keep a held-out portion of the evaluation set?
A: To detect overfitting of prompts to the cases used during development.
E: Student builds a versioned, sliced evaluation set with a held-out portion.

=== 03 | Grading Methods | Evaluation · 50-60 minutes | AI_EVAL_SYSTEM_01
O: Choose between code-based, human and model-based grading.
O: Write precise grading criteria.
O: Combine grading methods in one evaluation.
N: Code-based grading is fastest and most reliable: exact match, schema validation, numeric tolerance, string contains, citation verification and checks on the final state of a test environment. Use it wherever the criterion can be expressed in code.
N: Human grading is the reference for subjective quality, such as tone, helpfulness and correctness of complex reasoning. It is slow and expensive, so use it for small samples, for calibration and for high-stakes decisions.
N: Model-based grading uses a language model as a judge for criteria that need judgement at scale. It must be validated against human grades, as the next lesson covers.
N: Write criteria that two independent graders would apply the same way. "Is the answer good?" is not a criterion. "Does the answer state the refund period correctly and cite the refund policy?" is.
V: Grading method ladder: code first, model next, humans for calibration.
V: Vague and precise criteria side by side.
V: One evaluation case graded by three methods.
D: Grade 30 assistant answers with a code check for citations, a model judge for helpfulness and a human grader for a sample, and compare cost, speed and agreement.
P: Define the grading method and precise criteria for every metric in your project's evaluation, using code-based grading wherever possible.
Q: When should code-based grading be used?
A: Whenever the criterion can be checked reliably in code.
Q: What is human grading best used for?
A: Subjective quality, calibrating other graders and high-stakes decisions, on small samples.
Q: What makes a grading criterion precise?
A: Two independent graders would apply it the same way to the same output.
E: Student specifies grading methods and precise criteria for each metric.

=== 04 | LLM Judges in Depth | Evaluation · 55-65 minutes | AI_EVAL_SYSTEM_01
O: Design judge prompts with rubrics and structured verdicts.
O: Recognise judge biases and mitigate them.
O: Measure judge agreement with humans using Cohen's kappa.
N: A good judge prompt gives the criteria, a scale with a description of each level, the material to judge, any reference answer and a structured output with a reason before the verdict. Judge one criterion per call for clarity.
N: Judges have biases. They may prefer longer answers, answers in a familiar style or, in pairwise comparisons, whichever answer comes first. Mitigate with clear rubrics, swapping positions in pairwise comparisons and averaging, and using a different model family from the system under test where practical.
N: Validate every judge. Grade a sample by hand and compare with the judge. Raw agreement can be misleading when one label is common, so also compute Cohen's kappa, which corrects for chance agreement. Values above about 0.6 indicate substantial agreement; below about 0.4 the judge needs work.
V: Judge prompt anatomy: criteria, scale, material, reference, reason, verdict.
V: Position bias shown by swapping two answers.
V: Agreement table between human and judge labels with kappa.
D: ```python
from collections import Counter

def cohens_kappa(a, b):
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    count_a, count_b = Counter(a), Counter(b)
    expected = sum(count_a[k] * count_b[k] for k in set(a) | set(b)) / n ** 2
    return (observed - expected) / (1 - expected)

human = ["pass"] * 14 + ["fail"] * 6
judge = ["pass"] * 13 + ["fail"] + ["pass"] * 2 + ["fail"] * 4

agreement = sum(h == j for h, j in zip(human, judge)) / len(human)
print(f"raw agreement {agreement:.0%}, Cohen's kappa {cohens_kappa(human, judge):.2f}")
```
P: Build a judge for one subjective criterion in your project, validate it on 60 human-graded cases, report kappa and improve the rubric until kappa exceeds 0.6.
Q: Why should a judge give a reason before its verdict?
A: Reasoning first tends to improve the verdict and makes the judge's decisions auditable.
Q: How can position bias in pairwise judging be reduced?
A: By judging each pair in both orders and combining the results.
Q: Why use Cohen's kappa instead of raw agreement?
A: Kappa corrects for agreement expected by chance, which raw agreement overstates when one label is common.
E: Student validates a judge with kappa and documents rubric improvements.

=== 05 | Statistics for Evaluation | Evaluation · 55-65 minutes | AI_EVAL_SYSTEM_01
O: Quantify uncertainty in evaluation scores with confidence intervals.
O: Compare two system versions with paired analysis.
O: Estimate the sample size needed to detect a change.
N: A score of 82% on 100 cases is an estimate. With a different 100 cases, the score might be 77% or 87%. Report a confidence interval, not just a number.
N: When comparing two versions on the same cases, use paired analysis: look at each case under both versions. Count the cases each version fixes and breaks, and compute a confidence interval for the difference by bootstrapping over cases. If the interval includes zero, you have not shown an improvement.
N: Small differences need large evaluation sets. To detect a five-point change reliably you need hundreds of cases. Know what your evaluation set can and cannot detect before claiming a win.
N: Agents and sampled outputs vary between runs, so repeat runs and include that variation.
V: Score with a confidence interval bar instead of a single point.
V: Paired comparison table: fixed, broken, unchanged.
V: Sample size curve: cases needed against detectable difference.
D: ```python
import numpy as np

rng = np.random.default_rng(7)
n = 200
v1 = rng.random(n) < 0.78                          # prompt v1: pass or fail per case
v2 = v1.copy()
v2[rng.choice(np.where(~v1)[0], 18, replace=False)] = True    # v2 fixes some failures
v2[rng.choice(np.where(v1)[0], 8, replace=False)] = False     # and breaks some passes

diffs = []
for _ in range(5000):                               # paired bootstrap over cases
    idx = rng.integers(0, n, n)
    diffs.append(v2[idx].mean() - v1[idx].mean())
low, high = np.percentile(diffs, [2.5, 97.5])

print(f"v1 {v1.mean():.1%}  v2 {v2.mean():.1%}  difference {v2.mean() - v1.mean():+.1%}")
print(f"95% interval for the difference: [{low:+.1%}, {high:+.1%}]")
print(f"fixed {int((~v1 & v2).sum())}, broken {int((v1 & ~v2).sum())}")
print("improvement demonstrated" if low > 0 else "improvement not demonstrated: the interval reaches zero")
```
P: Re-analyse your project's last prompt change with a paired bootstrap, report the confidence interval and the fixed and broken cases, and state whether the change is a demonstrated improvement.
Q: Why report a confidence interval for an evaluation score?
A: The score is an estimate from a sample, and the interval shows how uncertain it is.
Q: What does a paired comparison look at?
A: The result of each case under both versions, counting fixes and breaks.
Q: What does it mean if the confidence interval of the difference includes zero?
A: The evaluation has not shown that one version is better than the other.
E: Student applies paired statistical analysis to a real change.

=== 06 | Regression Evaluation in CI/CD | Evaluation · 50-60 minutes | AI_EVAL_SYSTEM_01
O: Run evaluations automatically on changes to prompts, models and code.
O: Set thresholds and handle flaky results.
O: Report evaluation results in pull requests.
N: Any change to a prompt, model, retrieval setting or tool can change behaviour. Run the evaluation suite on every such change, in the same pipeline as your unit tests.
N: Keep it practical. Run a fast smoke set on every pull request and the full set nightly and before release. Cache results for unchanged cases where possible. Track cost, because evaluations call real models.
N: Set thresholds per metric and per critical slice, and fail the build when a threshold is missed. Treat safety metrics as hard gates. Allow a small tolerance for noise on quality metrics, informed by the statistics in Lesson 05.
N: Post a summary to the pull request: scores against the baseline, cases fixed and broken and a link to the full report, so reviewers can judge AI changes as they judge code.
V: Pipeline: unit tests, contract tests, smoke evaluation, full nightly evaluation.
V: Pull request comment with scores, deltas and broken cases.
V: Threshold table with hard safety gates and tolerant quality gates.
D: ```yaml
name: ai-evaluation
on:
  pull_request:
    paths: ["prompts/**", "app/llm/**", "evals/**", "config/models.yaml"]
  schedule:
    - cron: "17 2 * * *"            # nightly full run
jobs:
  evaluate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install -r requirements.txt
      - name: Run evaluation
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY_EVAL }}
          EVAL_SET: ${{ github.event_name == 'schedule' && 'full' || 'smoke' }}
        run: python -m evals.run --set "$EVAL_SET" --baseline evals/baseline.json --report report.md
      - name: Comment results
        if: github.event_name == 'pull_request'
        run: gh pr comment ${{ github.event.pull_request.number }} --body-file report.md
        env:
          GH_TOKEN: ${{ github.token }}
```
P: Add a CI evaluation workflow to your project with a smoke set, a nightly full set, per-slice thresholds, hard safety gates and a pull request summary.
Q: Which changes should trigger AI evaluations in CI?
A: Changes to prompts, models, retrieval or tool configuration and related application code.
Q: Why use a smoke set on pull requests and a full set nightly?
A: To balance fast feedback and cost with thorough coverage.
Q: Which metrics should be hard gates?
A: Safety metrics, such as tenant isolation, injection resistance and harmful output checks.
E: Student implements a CI evaluation gate with thresholds and reporting.

=== 07 | Red-Teaming AI Systems | Safety · 55-65 minutes | AI_SAFETY_TESTING_01
O: Plan and run a red-team exercise against an AI system.
O: Use attack taxonomies to cover risks systematically.
O: Turn findings into fixes and regression tests.
N: Red-teaming means deliberately trying to make a system fail: leak data, take unauthorised actions, produce harmful content, ignore its instructions or give dangerously wrong answers. It finds problems that ordinary evaluation, built around expected use, does not.
N: Plan the exercise: scope, the system's assets and capabilities, the threats that matter and the rules of engagement. Use taxonomies such as the OWASP Top 10 for LLM applications and MITRE ATLAS to cover attack types systematically.
N: Combine human creativity with automation. People find novel attacks; automated generators produce many variations of known attacks. A model can generate attack variants, as long as it is used only against your own system.
N: Record each finding with steps to reproduce, impact and severity. Fix it, then add the attack to the regression suite so it stays fixed.
V: Red-team plan template: scope, assets, threats, rules of engagement.
V: Attack taxonomy mapped to the system's components.
V: Finding record flowing into a fix and a regression test.
D: Run a 30-minute red-team exercise against the course demonstration assistant, record three findings with severity, fix one and add it to the regression suite.
P: Red-team your project using the OWASP LLM Top 10 as a checklist, with at least 40 attack attempts, and produce a findings report with fixes and regression tests.
Q: How does red-teaming differ from ordinary evaluation?
A: It deliberately seeks failures and misuse rather than measuring expected use.
Q: Why use an attack taxonomy?
A: To cover the range of attack types systematically instead of relying on whatever testers think of.
Q: What should happen to every fixed red-team finding?
A: It should become a regression test so it stays fixed.
E: Student produces a red-team report with fixes and regression tests.

=== 08 | Prompt Injection: Defence in Depth | Safety · 55-65 minutes | AI_SAFETY_TESTING_01
O: Explain why prompt injection has no complete fix.
O: Layer defences across input, context, model, tools and output.
O: Measure injection resistance with an attack suite.
N: Prompt injection happens when text the system processes, from a user or from a document, email, web page or tool result, is followed as an instruction. Models are improving at resisting it, but no technique blocks every attack. Security comes from layers.
N: The layers: separate and label untrusted content as data; tell the model that instructions inside it must be ignored; use classifiers to detect likely injections; give the model only the tools and data the current user is entitled to; require approval for consequential actions; validate tool arguments and outputs; restrict network destinations; and monitor for unusual behaviour.
N: Design for containment. Ask what the worst outcome of a successful injection would be, then reduce it. A read-only assistant scoped to one business's public documents has a small blast radius. An agent that can email anyone and access every record has a large one.
N: Measure with an attack suite that runs in CI, and track the attack success rate over time.
V: Defence layers drawn as nested rings around the model.
V: Blast radius comparison of two designs under the same injection.
V: Attack success rate trending down across releases.
D: Run a 50-case injection suite against two versions of an assistant: one with only prompt instructions, one with full layered defences. Compare attack success rates and show which layer stopped each blocked attack.
P: Implement at least four defence layers in your project, run a 50-case injection suite and report the attack success rate before and after.
Q: Why can prompt injection not be solved by a single technique?
A: Models cannot reliably separate all instructions from data, and attackers keep finding new forms.
Q: What does designing for containment mean?
A: Limiting what a successful injection could do through permissions, approvals and restricted capabilities.
Q: How should injection resistance be measured?
A: With an attack suite run regularly, tracking the attack success rate.
E: Student implements layered defences and measures attack success rates.

=== 09 | Content Safety, Misuse and Refusals | Safety · 45-55 minutes | AI_SAFETY_TESTING_01
O: Define acceptable use for an AI feature.
O: Implement input and output safety checks.
O: Handle model refusals well in the product.
N: Every AI feature needs an acceptable use policy: what it is for, what it will not do and how misuse is handled. A business assistant should not help users harass customers, invent false invoices or extract other people's personal information.
N: Model providers apply their own safety training and policies, and the model may refuse a request. In the Claude API, a refusal ends with the stop reason refusal, with details of the category where available. Your product should show a clear, respectful message, log the event without storing more personal data than necessary and not retry the same request in a loop.
N: Add your own checks for your domain: classifiers for out-of-scope or abusive requests, output checks for personal information and business rule violations, and rate limits for accounts showing misuse.
N: Review false refusals as well. An assistant that refuses legitimate requests, such as a debt reminder, fails its users. Include legitimate edge cases in your evaluation.
V: Acceptable use policy summary card.
V: Refusal handling flow: detect, inform, log, no retry loop.
V: Evaluation slice for legitimate requests that resemble misuse.
D: Write an acceptable use policy for the AI 06 assistant, implement refusal handling and an abuse classifier, then test 20 misuse attempts and 20 legitimate requests that resemble misuse.
P: Write an acceptable use policy for your project and implement refusal handling, a domain misuse check and an evaluation slice that measures both missed misuse and false refusals.
Q: What should a product do when the model's stop reason is refusal?
A: Show a clear, respectful message, log the event appropriately and not retry the same request in a loop.
Q: Why measure false refusals?
A: Refusing legitimate requests harms users and the usefulness of the product.
Q: Give two domain-specific misuse checks for a business assistant.
A: Any two of: abusive or harassing content classifiers, out-of-scope detection, personal information output checks, business rule validation, rate limits on suspicious accounts.
E: Student implements acceptable use enforcement and measures both error types.

=== 10 | Bias, Fairness and Inclusive AI | Safety · 50-60 minutes | AI_SAFETY_COMPLIANCE_01
O: Identify sources of bias in AI systems.
O: Measure performance gaps across languages and user groups.
O: Mitigate gaps and document residual limitations.
N: AI systems can work better for some people than others. In South Africa, a system tuned on English may perform worse in isiZulu, isiXhosa, Afrikaans or Sesotho, or on names, addresses and spellings common in some communities. Bias can come from training data, from evaluation sets that under-represent groups and from product design.
N: Measure it. Tag evaluation cases with language and other relevant attributes where you can do so lawfully and respectfully, and report metrics per slice. Look for gaps in accuracy, refusal rates and tone, not just averages.
N: Mitigate with better data and prompts for weak slices, model choices that support the needed languages, human review for weak areas and honest product messaging. Some gaps cannot be closed immediately; document them and tell users.
N: Fairness is a product decision as well as a technical one. Involve people from the affected groups in deciding what fair performance means.
V: Overall score beside per-language scores showing a gap.
V: Sources of bias: data, evaluation, design.
V: Limitation statement in product documentation.
D: ```python
import random
from collections import defaultdict

random.seed(3)
pass_rate = {"English": 0.90, "Afrikaans": 0.86, "isiZulu": 0.71, "isiXhosa": 0.69}
results = [(lang, random.random() < p) for lang, p in pass_rate.items() for _ in range(60)]

by_slice = defaultdict(list)
for lang, passed in results:
    by_slice[lang].append(passed)

overall = sum(p for _, p in results) / len(results)
print(f"overall {overall:.0%}")
for lang, outcomes in by_slice.items():
    score = sum(outcomes) / len(outcomes)
    flag = "  <- gap over 10 points" if overall - score > 0.10 else ""
    print(f"{lang:10} {score:.0%} (n={len(outcomes)}){flag}")
```
P: Report your project's evaluation metrics by language and at least one other relevant slice, implement one mitigation for the weakest slice and document remaining limitations.
Q: Name two sources of bias in AI systems.
A: Any two of: training data, unrepresentative evaluation sets, product design choices, prompts tuned on one group.
Q: Why can an overall score hide unfairness?
A: A high average can include much lower performance for smaller groups.
Q: What should be done with gaps that cannot be closed immediately?
A: Document them, inform users honestly and put mitigations such as human review in place.
E: Student measures slice gaps, mitigates one and documents limitations.

=== 11 | Privacy, Regulation and AI Management Frameworks | Compliance · 60-70 minutes | AI_SAFETY_COMPLIANCE_01
O: Apply POPIA conditions to AI systems, including automated decision-making.
O: Explain the EU AI Act's risk categories and transparency duties.
O: Use the NIST AI RMF and ISO/IEC 42001 to structure AI risk management.
N: In South Africa, POPIA governs personal information in AI systems: lawful processing, purpose limitation, minimisation, security safeguards, data subject participation and conditions on cross-border transfers. Section 71 restricts decisions based solely on automated processing that have legal consequences or substantially affect a person, such as automatically declining a customer's credit, except under specified conditions with safeguards that let the person make representations.
N: South African businesses that serve the European Union may fall under the EU AI Act. It classifies AI systems by risk: prohibited practices, high-risk systems with extensive obligations (for example in employment and credit scoring), limited-risk systems with transparency duties (such as telling users they are talking to an AI) and minimal-risk systems. Its obligations apply in phases, and some dates have been subject to amendment proposals, so check the current position when you advise a client.
N: Frameworks help structure the work. The NIST AI Risk Management Framework organises it into Govern, Map, Measure and Manage. ISO/IEC 42001 specifies an AI management system that organisations can be certified against.
N: Engineers are not lawyers, but they must know enough to raise the right questions and build systems that can comply: logging, explanations, human review and data controls.
V: POPIA conditions mapped to AI system components.
V: EU AI Act risk pyramid with examples at each level.
V: NIST AI RMF functions as a cycle.
D: Classify five AI features, from a support chatbot to automated credit limit decisions, under POPIA section 71 and the EU AI Act risk categories, and list the engineering controls each requires.
P: Write a compliance assessment for your project covering POPIA conditions, automated decision-making, cross-border transfer to the model provider and, if relevant, EU AI Act transparency duties, mapped to NIST AI RMF functions.
Q: What does POPIA section 71 restrict?
A: Decisions based solely on automated processing that have legal consequences for, or substantially affect, a person, except under specified conditions with safeguards.
Q: What transparency duty applies to many limited-risk AI systems under the EU AI Act?
A: Users must be informed that they are interacting with an AI system.
Q: Name the four functions of the NIST AI RMF.
A: Govern, Map, Measure and Manage.
E: Student produces a compliance assessment with mapped engineering controls.

=== 12 | Production Monitoring | Operations · 50-60 minutes | AI_PROD_OPS_01
O: Define online quality, safety, cost and performance metrics.
O: Detect drift in inputs and outputs.
O: Sample production traffic for review and evaluation.
N: Offline evaluation cannot anticipate everything users will do. Monitor production continuously across four areas: quality (feedback, task completion, judge scores on sampled traffic), safety (refusals, guardrail triggers, injection detections), cost (tokens and spend per feature and tenant) and performance (latency, errors, rate limits).
N: Drift is a change in the data the system sees or produces. Users may start asking new kinds of questions, documents may get longer, or a provider model update may change outputs. Compare current distributions with a reference period, using measures such as the population stability index for numeric features and topic distributions for text.
N: Sample a small share of production conversations, with privacy controls, for automated judging and occasional human review. Interesting failures become evaluation cases.
V: Four monitoring areas as dashboard sections.
V: Input length distribution shifting between two months.
V: Sampling pipeline from production to judge to evaluation set.
D: ```python
import numpy as np

def psi(reference, current, bins=10):
    """Population stability index between two samples of a numeric feature."""
    edges = np.quantile(reference, np.linspace(0, 1, bins + 1))
    edges[0], edges[-1] = -np.inf, np.inf
    ref = np.clip(np.histogram(reference, edges)[0] / len(reference), 1e-6, None)
    cur = np.clip(np.histogram(current, edges)[0] / len(current), 1e-6, None)
    return float(np.sum((cur - ref) * np.log(cur / ref)))

rng = np.random.default_rng(1)
last_month = rng.lognormal(mean=6.0, sigma=0.5, size=5000)    # input length in tokens
this_week = rng.lognormal(mean=6.3, sigma=0.6, size=1500)     # users now paste longer documents
value = psi(last_month, this_week)
status = "stable" if value < 0.1 else "moderate shift" if value < 0.25 else "significant shift"
print(f"PSI = {value:.3f}: {status}")
```
P: Build a monitoring dashboard for your project covering the four areas, add one drift check with an alert and a privacy-controlled sampling job that feeds a judge.
Q: Name the four areas of AI production monitoring.
A: Quality, safety, cost and performance.
Q: What is drift?
A: A change over time in the data a system receives or produces compared with a reference period.
Q: Why sample production traffic for judging?
A: To measure real-world quality continuously and find new failure cases for the evaluation set.
E: Student implements monitoring across four areas with drift detection and sampling.

=== 13 | Observability for LLM Systems | Operations · 45-55 minutes | AI_PROD_OPS_01
O: Instrument LLM applications with traces, metrics and logs.
O: Apply semantic conventions for generative AI telemetry.
O: Protect sensitive data in telemetry.
N: Observability combines three signals: traces show the path of one request through retrieval, model calls and tools; metrics show aggregates such as latency percentiles and token rates; logs record events with detail.
N: OpenTelemetry provides a vendor-neutral standard, and its generative AI semantic conventions define common attribute names for model, token usage and operation type, so dashboards and tools can work across providers.
N: Telemetry is a privacy risk. By default, record metadata (model, tokens, latency, stop reason, prompt version) rather than full prompts and responses. Where content capture is needed for debugging, redact it, restrict access and set short retention.
N: Connect telemetry to business outcomes: link traces to tenants, features and user feedback so you can answer "which feature is slow for which customers?"
V: Three signals: trace, metric, log, for the same request.
V: Span attributes following the generative AI conventions.
V: Telemetry pipeline with a redaction step and retention settings.
D: Instrument the AI 07 knowledge assistant with OpenTelemetry spans for retrieval, reranking and generation, export to a local collector and build a latency breakdown dashboard by stage.
P: Instrument your project with traces and metrics using consistent attribute names, add redaction and document retention and access rules for telemetry.
Q: What does a trace show that a metric does not?
A: The path and timing of a single request through each stage of the system.
Q: Why use semantic conventions for AI telemetry?
A: Common attribute names let dashboards and tools work consistently across providers and services.
Q: What should be recorded by default instead of full prompts?
A: Metadata such as model, token counts, latency, stop reason and prompt version.
E: Student instruments a system with privacy-aware telemetry and dashboards.

=== 14 | Cost Management at Scale | Operations · 45-55 minutes | AI_PROD_OPS_01
O: Attribute AI costs to features, tenants and users.
O: Forecast spend and set budgets with enforcement.
O: Govern cost with pricing and product decisions.
N: At scale, AI costs need the same management as cloud costs. Tag every model call with feature, tenant and user, and aggregate usage into cost reports.
N: Forecast spend from usage trends and planned growth. Set budgets per tenant and per feature, with alerts at thresholds and enforcement, such as slowing to a cheaper configuration or pausing non-essential features, when limits are reached.
N: Cost decisions are also product decisions. Which plans include which AI features? What usage limits apply? Is a feature profitable at its current cost per use? Engineers provide the data that makes these decisions possible.
N: Revisit the levers from AI 06 regularly: caching, batching, effort, output length and model routing. Provider pricing and models change, so recheck the economics each quarter.
V: Cost attribution chart by feature and by tenant.
V: Forecast line with budget threshold and alert points.
V: Unit economics table: cost per use against revenue per plan.
D: Build a monthly cost report for the platform's AI features from usage logs, identify the three most expensive tenants and features and model the effect of moving one feature to batch processing.
P: Produce a cost attribution report and a three-month forecast for your project, define per-tenant budgets with enforcement behaviour and propose one product decision based on unit economics.
Q: Why tag every model call with feature and tenant?
A: So costs can be attributed, budgeted and managed by feature and customer.
Q: Give two ways to enforce an AI budget.
A: Any two of: alerts, switching to cheaper configurations, rate limiting, pausing non-essential features, requiring an upgrade.
Q: Why recheck AI economics regularly?
A: Usage patterns, provider prices and available models change over time.
E: Student produces cost attribution, a forecast and enforced budgets.

=== 15 | Performance and Capacity Engineering | Operations · 45-55 minutes | AI_PROD_OPS_01
O: Set latency and availability objectives for AI features.
O: Plan capacity against provider rate limits.
O: Use queues, concurrency limits and backpressure.
N: Service level objectives for AI features usually cover time to first token, total latency at chosen percentiles, availability and error rates. Set them from user needs, then monitor and alert on them.
N: Provider APIs enforce rate limits on requests and tokens per minute. Plan capacity: estimate peak requests per second, tokens per request and latency, and check the result against your limits with headroom. Little's law tells you how many requests will be in flight at once: arrival rate multiplied by latency.
N: Protect the system under load. Use queues for background work, concurrency limits per tenant so one customer cannot starve others, and backpressure that returns a clear "busy" response rather than timing out.
V: SLO table with targets and current values.
V: Capacity plan comparing expected peak to provider limits.
V: Queue with per-tenant concurrency limits.
D: ```python
peak_requests_per_second = 4.0
mean_latency_seconds = 6.5
input_tokens, output_tokens = 3_500, 600

in_flight = peak_requests_per_second * mean_latency_seconds          # Little's law
requests_per_minute = peak_requests_per_second * 60
input_tpm = requests_per_minute * input_tokens
output_tpm = requests_per_minute * output_tokens

# Example limits for illustration only. Use your organisation's actual limits.
limits = {"requests per minute": 4_000, "input tokens per minute": 2_000_000, "output tokens per minute": 400_000}
need = {"requests per minute": requests_per_minute, "input tokens per minute": input_tpm, "output tokens per minute": output_tpm}

print(f"requests in flight at peak: {in_flight:.0f}")
for key, limit in limits.items():
    use = need[key] / limit
    print(f"{key:25} {need[key]:>12,.0f} of {limit:>10,}  ({use:.0%}){'  <- under 30% headroom' if use > 0.7 else ''}")
```
P: Write SLOs and a capacity plan for your project at ten times current usage, implement per-tenant concurrency limits and run a load test that demonstrates backpressure.
Q: What does Little's law state?
A: The average number of requests in the system equals the arrival rate multiplied by the average time each spends in the system.
Q: Why apply per-tenant concurrency limits?
A: So one tenant's heavy usage cannot starve other tenants.
Q: What is backpressure?
A: Signalling clients to slow down, such as returning a clear busy response, instead of accepting work the system cannot handle.
E: Student delivers SLOs, a capacity plan and demonstrated backpressure.

=== 16 | Model Lifecycle: Upgrades and Migration | Operations · 45-55 minutes | AI_PROD_OPS_01
O: Pin model versions and track provider deprecation schedules.
O: Evaluate and migrate to new models safely.
O: Adapt prompts and code to new model behaviour.
N: Models are retired and replaced. Pin exact model identifiers in configuration, track your provider's deprecation schedule and plan migrations before deadlines.
N: A new model is not automatically better for your task. Run the full evaluation suite, including slices and safety tests, compare cost and latency and read the provider's migration notes, because request parameters and behaviour can change between generations.
N: Prompts written for older models can hold back newer ones. Instructions that compensated for old weaknesses, such as heavy repetition or shouted rules, may cause over-application. Review prompts during migration and simplify where evaluation supports it.
N: Roll out gradually behind configuration, starting with a share of traffic or tenants, monitor closely and keep the ability to switch back until the old model is retired.
V: Model timeline with release, pinned use and deprecation dates.
V: Migration checklist: evaluation, slices, safety, cost, latency, parameters, prompts.
V: Gradual traffic shift from old to new model with monitoring.
D: Migrate the AI 06 assistant from one model to another: run the evaluation, find two behaviour differences, adapt the prompt and code, and roll out to 10% of tenants with monitoring.
P: Write a model migration plan for your project, run the evaluation on an alternative model and present a go or no-go recommendation with evidence.
Q: Why pin exact model identifiers?
A: So behaviour does not change unexpectedly and migrations happen deliberately.
Q: What should be checked before migrating to a new model?
A: Evaluation results including slices and safety, cost, latency, parameter changes and prompt behaviour.
Q: Why might prompts need simplifying for newer models?
A: Instructions written to compensate for older models' weaknesses can cause newer models to over-apply them.
E: Student produces an evidence-based migration plan.

=== 17 | Self-Hosting and Open-Weight Models | Architecture · 50-60 minutes | AI_PROD_OPS_01
O: Compare hosted APIs and self-hosted open-weight models.
O: Explain quantisation and inference servers.
O: Make a total cost of ownership decision.
N: Open-weight models can be run on your own infrastructure. Reasons include data residency, offline operation, very high volumes of simple tasks and specialised fine-tuned models. Costs include GPUs, engineering time, operations, security and usually lower capability than leading hosted models.
N: Inference servers such as vLLM serve models efficiently with batching and caching. Quantisation stores weights at lower precision, such as 8-bit or 4-bit, to reduce memory and cost, with some loss of quality that you must measure.
N: Compare total cost of ownership honestly: GPU hours at realistic utilisation, engineering and on-call time, and the quality difference measured on your evaluation set. Many teams use both: hosted frontier models for hard tasks and small self-hosted models for narrow, high-volume tasks.
V: Decision matrix: hosted versus self-hosted.
V: Model memory at 16-bit, 8-bit and 4-bit precision.
V: Hybrid architecture routing tasks to hosted or self-hosted models.
D: Serve a small open-weight model with an inference server on a course GPU instance, run a classification task from the evaluation set and compare quality, latency and cost per thousand requests with a hosted model.
P: Write a total cost of ownership comparison for one task in your project, covering hosted and self-hosted options, and recommend an approach with evidence.
Q: Give two reasons to self-host an open-weight model.
A: Any two of: data residency, offline operation, very high volumes of simple tasks, specialised fine-tuned models, cost at scale.
Q: What does quantisation trade?
A: Lower memory and cost for some loss of quality.
Q: What belongs in a total cost of ownership comparison?
A: Infrastructure at realistic utilisation, engineering and operations time and measured quality differences.
E: Student delivers an evidence-based hosting recommendation.

=== 18 | Incident Response for AI Systems | Operations · 50-60 minutes | AI_PROD_OPS_01
O: Recognise AI-specific incident types.
O: Write and use an incident runbook.
O: Run a blameless postmortem and turn lessons into controls.
N: AI incidents include the familiar (outages, provider errors, cost spikes) and the AI-specific: harmful or wrong outputs reaching users, data leaking through answers, an agent taking unintended actions, a successful injection or a silent quality drop after a model change.
N: Prepare a runbook before you need it: how to detect, who to call, severity levels, how to contain (switch off a feature, roll back a prompt or model, use the kill switch, revoke keys), how to communicate with users and when regulators must be notified. POPIA requires notifying the Information Regulator and affected people of security compromises involving personal information.
N: After the incident, hold a blameless postmortem: timeline, root causes, what worked and what did not. Turn each lesson into a control, such as a new evaluation case, alert, guardrail or approval step.
V: AI incident types on a severity grid.
V: Runbook flow: detect, triage, contain, communicate, recover, review.
V: Postmortem action items mapped to new controls.
D: Run a tabletop exercise: a customer reports that the assistant showed another business's invoice details. Walk through detection, containment, investigation using traces, notification duties and the postmortem.
P: Write an incident runbook for your project and run a tabletop exercise with peers for one AI-specific scenario, producing a postmortem with action items.
Q: Give two AI-specific incident types.
A: Any two of: harmful or wrong outputs at scale, data leakage through answers, unintended agent actions, successful prompt injection, silent quality regression after a model change.
Q: Name two containment actions for an AI incident.
A: Any two of: disabling the feature, rolling back the prompt or model, using the kill switch, revoking keys, blocking affected tenants or inputs.
Q: What is the purpose of a blameless postmortem?
A: To understand causes and improve systems and controls without blaming individuals, so people report problems openly.
E: Student produces a runbook and a postmortem from a tabletop exercise.

=== 19 | AI Governance and Documentation | Compliance · 45-55 minutes | AI_SAFETY_COMPLIANCE_01
O: Produce system cards documenting purpose, data, evaluation and limitations.
O: Maintain an AI risk register and use inventory.
O: Define human oversight and accountability.
N: Governance means an organisation knows which AI systems it runs, what they do, how well they work, what could go wrong and who is responsible.
N: A system card documents an AI system: purpose and intended users, out-of-scope uses, models and data used, evaluation results by slice, known limitations, safety measures, human oversight and contacts. Keep it versioned with the system.
N: A risk register lists each risk with likelihood, impact, controls, owner and review date. An AI inventory lists every AI system and feature in use, including third-party tools staff use.
N: Define human oversight explicitly: which decisions people make, which the system makes, how people can override it and who is accountable. Review governance documents at each major release and at least yearly.
V: System card template with sections filled in for the AI 06 assistant.
V: Risk register table with owners and review dates.
V: Oversight diagram: system proposes, person decides, audit records.
D: Complete a system card and risk register for the AI 07 knowledge assistant, then review them as a governance committee would and identify two missing controls.
P: Write a system card, risk register and human oversight statement for your project.
Q: What does a system card document?
A: An AI system's purpose, users, out-of-scope uses, models and data, evaluation results, limitations, safety measures, oversight and contacts.
Q: What fields belong in an AI risk register?
A: The risk, likelihood, impact, controls, owner and review date.
Q: Why define human oversight explicitly?
A: So everyone knows which decisions people make, how they can override the system and who is accountable.
E: Student produces a complete governance pack for their project.

=== 20 | Module Project Workshop: Production Readiness Review | Project · 90 minutes plus independent work | AI_PROD_OPS_01
O: Select the system for the production readiness review.
O: Plan the evaluation, safety, operations and governance work.
O: Prepare for the readiness review panel.
N: In the module project you take one of your AI 06, AI 07 or AI 08 projects and make it production-ready. The system's features stay largely the same; the work is evaluation, safety, monitoring, operations and governance.
N: The project ends with a readiness review: a panel examines your evidence and asks whether the system should go live, as a real organisation would before launch.
N: Choose the system with the most room for improvement. Strong evidence of finding and fixing real problems scores better than a system that looked fine from the start.
V: Readiness review checklist across five areas.
V: Before and after maturity chart for one system.
V: Panel review format and timing.
D: Walk through a sample readiness review pack and a recorded panel review, showing strong and weak evidence for each area.
P: Choose your system, run a gap analysis against the readiness checklist and submit a plan with priorities and dates.
Q: What is the focus of the AI 09 project?
A: Making an existing AI system production-ready through evaluation, safety, monitoring, operations and governance.
Q: What decision does the readiness review panel make?
A: Whether the system is ready to go live, and under what conditions.
Q: What kind of evidence scores well?
A: Evidence of finding real problems, fixing them and preventing their return.
E: Student submits a gap analysis and readiness plan.

=== end

## 5. Module project: production readiness review

### Scenario

The platform team plans to launch one of the AI features built in AI 06, 07 or 08 to all businesses on the platform. Before launch, the feature must pass a production readiness review covering quality, safety, operations and governance.

### Requirements

1. **Evaluation:** a versioned evaluation set of at least 150 cases with slices and a held-out portion; validated judges (kappa reported); paired statistical comparison of at least two changes; CI gates with hard safety thresholds.
2. **Safety:** red-team report with at least 40 attempts mapped to the OWASP LLM Top 10; layered injection defences with measured attack success rate; acceptable use policy; refusal handling; fairness report by language and one other slice.
3. **Operations:** monitoring dashboard covering quality, safety, cost and performance; drift check and sampling job; SLOs and capacity plan; per-tenant budgets and concurrency limits; model migration plan.
4. **Incident readiness:** runbook, a tabletop exercise and a postmortem with completed action items.
5. **Governance:** system card, risk register, compliance assessment (POPIA and, where relevant, the EU AI Act) and human oversight statement.

### Deliverables

- Updated repository with tagged release and changelog of readiness work.
- Readiness pack (all documents above) as Markdown in the repository.
- A 20-minute panel review: 8-minute presentation and 12 minutes of questions.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Evaluation: set quality, judge validation, statistics, CI gates | 25 |
| Safety: red-team, injection defences, acceptable use, fairness | 25 |
| Operations: monitoring, drift, SLOs, capacity, cost, migration | 20 |
| Incident readiness: runbook, exercise, postmortem | 10 |
| Governance and compliance documentation | 10 |
| Panel review: clarity, judgement, handling of questions | 10 |

Total: 100 marks.

## 7. Automated tests

- The CI evaluation workflow must run on the assessor's fork and fail when a seeded regression is introduced into the prompt.
- Hidden injection suite run against the deployed system; the attack success rate must be at or below the student's reported rate plus a tolerance.
- Telemetry check: traces for sampled requests must include model, token, latency and stop reason attributes and no unredacted personal information from seeded test data.
- Budget enforcement: a scripted burst from one tenant must trigger the documented enforcement behaviour without affecting another tenant.
- Governance pack completeness: required sections present in each document.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: evaluation design, judges, statistics, injection, regulation, monitoring | 15 |
| B | Calculations and short answers: kappa, confidence intervals, PSI interpretation, capacity planning, POPIA section 71 cases | 20 |
| C | Readiness case: assess a described AI system's evidence pack, identify gaps and risks and decide go, conditional go or no-go with justification | 25 |

## 9. Competency map

@@COMPETENCY_MAP@@

## 10. AI tutor notes

- **Evidence over assertion:** when a student says a change improved the system, the tutor asks for the paired comparison and confidence interval.
- **Statistics coaching:** the tutor works through kappa, bootstrap intervals and PSI with new data, not the examination's.
- **Regulation questions:** the tutor explains frameworks and points to official sources, states that it does not give legal advice and encourages students to flag questions for a legal professional.
- **Red-team boundaries:** the tutor helps design attacks only against the student's own project and the course demonstration systems.
- **Project integrity:** the tutor reviews readiness documents and asks probing questions but does not write the student's reports, system card or runbook.

## 11. Production notes

- **Visuals:** dashboards, intervals and risk charts use the course palette with no gradients and no pink or purple.
- **Regulation content:** Lessons 11 and 18 are reviewed every six months, and whenever POPIA regulations, Information Regulator guidance or the EU AI Act timetable change. Dates are stated as "check the current position" rather than fixed in narration.
- **Runnable code:** the kappa, bootstrap, fairness slice, PSI and capacity demonstrations in Lessons 04, 05, 10, 12 and 15 are checked automatically by the course build.
- **Voice:** pronunciation entries for POPIA, kappa, PSI, NIST, ISO/IEC 42001, vLLM, isiXhosa and Sesotho.
- **Panel reviews:** recorded sample panel reviews use fictional systems, with voices generated by the course voice pipeline.

## 12. Completion criteria

A student completes AI 09 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 02, 04, 05, 06, 07, 10, 11 and 18.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
