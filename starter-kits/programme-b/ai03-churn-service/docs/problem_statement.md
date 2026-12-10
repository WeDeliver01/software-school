# Problem statement

**Decision supported:** who the retention team contacts each week (500 customers).

**Prediction:** the probability that an active customer churns during the month starting on the prediction date.

**Success metric and why:**

**Baseline to beat:** the rule in `src/churn/baseline.py`, measured by precision at 500.

**Constraints:** (contact capacity, latency for on-demand scoring, data available at prediction time)

**Risks and fairness considerations:**
