---
name: sql-analysis
description: Correct, repeatable SQL for business analysis — defining metrics, checking data, joins without double counting, time zones, NULLs, funnels, cohorts and experiment results. Use when answering a question from company data with SQL or spreadsheets.
---

# SQL analysis

## Before writing SQL
1. Write the question and the **exact metric definition** (what counts, which time window, which time zone, which users are excluded such as staff and test accounts).
2. Check the tables: row counts, date ranges, duplicates on the key you will join or count by, and NULL rates in the columns you need.

## Writing the query
- Build in steps with CTEs (`WITH ...`), one idea per step, so each step can be checked.
- **Joins:** know the grain of each table. Joining orders to order items multiplies order rows; aggregate to the right grain before joining, or count `DISTINCT` on the correct key.
- **NULLs:** `COUNT(column)` skips NULLs; `AVG` ignores them; `NOT IN` with a NULL returns nothing. Handle them on purpose (`COALESCE`, `IS NULL`).
- **Time:** store and compare in UTC; convert to the business time zone (for example Africa/Lagos) only for daily grouping. State the zone in the result.
- **Money:** sum integers in the smallest unit, then convert for display; never mix currencies in one sum.
- Read-only access. Never `UPDATE`, `DELETE` or `DROP` in analysis work.

## Common analyses
- **Funnel:** count distinct users reaching each step in order within a window; report the drop between steps.
- **Retention cohort:** group users by first-activity week, then count who is active in each later week; show as percentages of the cohort size.
- **A/B test:** compare conversion with sample sizes and a confidence interval or significance test (two-proportion z-test for conversion rates). Too small a sample means "no conclusion yet", not a winner. Decide the metric before looking.

## Sanity checks
- Totals reconcile with a known number (dashboard, finance figure, row count).
- Spot-check 5 rows by hand.
- If a number changed a lot from last time, explain why before reporting it.

## Report
Question · Data used (tables, dates, filters) · Method (include the SQL) · Results · Caveats. Do arithmetic in SQL or code, never in your head.
