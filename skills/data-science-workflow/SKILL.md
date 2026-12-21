---
name: data-science-workflow
description: Doing data science with a strict method — framing the question, auditing data, exploring before modelling, splits without leakage, baselines, metrics that match the cost of mistakes, A/B tests, forecasting, classical models, uncertainty, honest reporting and an experiment journal. Use when answering a question with statistics or building a predictive model from data.
---

# Data science workflow

## 1. Frame the question
- Write the decision the answer will change, and what a wrong answer costs.
- Say what kind of question it is: describe (what happened), explain (why, which needs a causal design), predict (what will happen), or decide (which option is better).
- Name the unit (user, order, day) and the target, and write a design note before touching models: data, split, metric, baseline, what would count as success.

## 2. Audit the data
- Rows, columns, types, time range, units and currencies; missing values and where they cluster; duplicates; impossible values (negative amounts, future dates).
- Where each column comes from and when it is known. A column filled in after the outcome is a leak.
- Do not drop, fill or clip values silently: record every cleaning step and why.

## 3. Explore before modelling
Distributions, the target's balance, relationships with the target, differences between segments and over time. Plot first; summary numbers hide shapes. Write down what you saw and the questions it raises.

## 4. Split without leakage
- Hold out a test set before any tuning and look at it once, at the end.
- Split by time for anything that predicts the future; by user or entity when one entity has many rows.
- Fit every preprocessing step (scaling, encoding, imputation, feature selection) inside the training folds only, as one pipeline (for example scikit-learn `Pipeline`).

## 5. Baseline first
Measure a dumb baseline on the same split: the majority class, last value or seasonal naive for forecasts, a simple rule, or a linear model. A model that does not beat it clearly is not worth shipping.

## 6. Metrics that match the cost
- Imbalanced classes: precision, recall, PR-AUC, or cost per decision, never accuracy alone. Choose the decision threshold from the cost of each kind of mistake.
- Probabilities used for decisions should be calibrated; check a calibration plot.
- Forecasts: MAE or MAPE against the naive baseline, over several back-test windows.
- Report results by segment (new vs returning users, region, device), not only overall.

## 7. Models
Start simple and interpretable (linear or logistic regression, gradient-boosted trees). Use cross-validation for choices; tune a few important settings, not everything. Feature importance shows what the model uses, not what causes the outcome.

## 8. A/B tests
- Before: one primary metric, the minimum effect worth detecting, the sample size and run time (full weeks), and guardrail metrics.
- During: no stopping early because it looks good (peeking inflates false wins); check the split is the planned ratio (sample ratio mismatch means something is broken).
- After: effect size with a confidence interval, not only a p-value; beware many metrics and many segments (some will "win" by chance).

## 9. Explaining "why"
Correlation in observational data is not a cause. For causal claims use an experiment, or say clearly which method (before/after with a control, difference-in-differences, matching) and what it assumes.

## 10. Report honestly
Lead with the answer and the recommended decision, then the method, then the uncertainty (intervals, sample sizes), then caveats and what would change the conclusion. Never invent or round away numbers; say when the data cannot answer the question. Keep a journal of every experiment: design note, result, and ideas that came out of it.

*Ideas adapted from probabl-ai/skore-skills (BSD-3-Clause) and personamanagmentlayer/pcl data-science-expert, rewritten for this library.*

## Checklist
- [ ] Decision, question type, unit and target written down before modelling
- [ ] Data audited; every cleaning step recorded
- [ ] Test set held out; split by time or entity; preprocessing inside the pipeline
- [ ] Baseline measured; metric matches the cost of mistakes; segments reported
- [ ] A/B tests planned with sample size, no peeking, interval reported
- [ ] Report leads with the answer and states uncertainty and caveats
