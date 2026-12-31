---
name: growth-review
description: Answers questions about an app’s growth with its MotionMedia data. Use when someone with a MotionMedia account asks how their app is doing, why revenue, trials or installs changed, which campaigns to raise or stop, what they will earn, or wants a weekly or monthly review.
---

# Review an app’s growth

Start with `get_overview`. If a number is missing or looks broken, call `check_setup`. Then pick the tool by the question. Table IDs come from `get_overview` and `get_data`.

| Question | Tool |
| --- | --- |
| How are we doing? | `full_analysis` on net proceeds, with trials and new users as drivers |
| What changed? | `scan` |
| Is it really up or down? | `compare_periods` |
| Why is it up or down? | `explain_change` |
| When did it start? | `find_changes` |
| Did the launch, price or paywall work? | `measure_effect` with the day it began |
| Which campaign to raise, keep or stop? | `rank_spend`, by customers or return and not by installs |
| How do I split the budget? | `split_budget` |
| What if we spend more? | `spend_curve` |
| Where will we end up? | `forecast` |
| How big can this get? | `project_subscribers` |
| What is a customer worth? | `project_retention` |
| Is one version or product better? | `compare_groups` |
| How long must a test run? | `plan_test` |

Rules:

- Take every figure from a tool. `query_data` adds and divides.
- Two totals next to each other don’t show a trend. Run a tool before you say that something rose, fell or is better.
- Keep the verdict and its likely range. “It could be chance” is a full answer.
- A change next to another change isn’t proof of a cause.
- It’s too early to judge a campaign with fewer than about 20 installs, or customers under 7 days old.
- Say the period, and whose figure it is: the ad network’s claim or Relay’s match.

Answer in this order: what happened, how sure that is, why, and one thing to look at next. Money decisions belong to the person. No tool here changes ads or budgets.
