# AI 02 project: mathkit and the chatbot prompt decision

Two parts. Part A: implement `mathkit`, a small, tested Python package of core methods from AI 02, from scratch with NumPy. Part B: use it to analyse an A/B test of two chatbot prompts and recommend one. The full brief is in AI 02, section 5.

## Get started

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python -m pytest
```

Most tests fail at first. Start with the provided failing test, `test_norm_matches_numpy`, then submit your project plan listing the functions you will implement first.

## Part A: the package

| Module | Functions |
|---|---|
| `mathkit.vectors` | `norm`, `normalise`, `dot` (done, as an example) |
| `mathkit.similarity` | `cosine_similarity`, `top_k_similar` |
| `mathkit.optim` | `numeric_gradient`, `gradient_descent` |
| `mathkit.stats` | `describe`, `bootstrap_ci` |
| `mathkit.models` | `LinearRegressionGD`, `LogisticRegressionGD` |
| `mathkit.reduce` | `pca` |

The docstrings in `src/mathkit/` define each function's arguments, return values and errors. Keep those signatures: the hidden tests call them.

Rules:

- Use NumPy, not SciPy or scikit-learn, inside the package. Use the libraries in your tests to check your results.
- Vectorise. `top_k_similar` must search 100,000 vectors of 384 dimensions within a time limit, which rules out Python loops over rows.
- Raise `ValueError` with a clear message for zero vectors, empty inputs and mismatched shapes.
- Write at least 30 tests. Compare with library results using relative tolerances (`numpy.testing.assert_allclose`), check gradients numerically and cover edge cases.

## Part B: the analysis

`data/chatbot_ab_test.csv` has one row per conversation: `conversation_id`, `variant` (A or B), `started_at`, `resolved` (yes or no), `rating` (1 to 5, often missing) and `tokens_used`. The price is R0.06 per 1,000 tokens.

Work in `notebooks/part_b_analysis.ipynb`. It must run from top to bottom and write `reports/summary.csv` in the format the notebook describes. Then write a report of at most 1,200 words with your recommendation.

## How it is assessed

- Hidden tests compare every function with NumPy, SciPy or scikit-learn on random inputs, test edge cases, time `top_k_similar` and check that both regression models reach a loss within 1% of the library solution on hidden (standardised) datasets.
- The notebook is executed and its summary table checked.
- The rubric in AI 02, section 6, covers test quality, code quality, the statistical analysis and the recommendation.
