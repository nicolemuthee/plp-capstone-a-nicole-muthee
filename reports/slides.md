# Demo Day Presentation Storyboard (8 slides; 7-minute story + 3-minute code walkthrough)

## Slide 1 — The decision (45 sec)
**Can we improve digital-finance growth by measuring activation and testing onboarding?** Stakeholder: hypothetical growth lead. Decision: whether to validate a simplified onboarding journey through a real controlled test.

## Slide 2 — Data and scope (50 sec)
3,000 generated users, 12,000 generated transactions, 3,000 experiment assignments. Seed 77. Synthetic educational data; no real customer records.

## Slide 3 — Trust the data first (60 sec)
Six dimensions audited: completeness, uniqueness, validity, consistency, accuracy/plausibility and timeliness. Key control: 3,737 pre-signup transaction dates flagged, not silently repaired.

## Slide 4 — Growth scorecard (60 sec)
Show registered users, activated users, activation rate, valid transaction count, transaction value and average transaction value. Define each metric and denominator.

## Slide 5 — What varies? (60 sec)
Break down transaction value by product and county; acquisition channel registrations and activation. Explain that the generated mix is not representative of Kenya.

## Slide 6 — Onboarding experiment (65 sec)
Compare Group A and B conversion; show absolute percentage-point difference, relative lift, 95% CI and chi-square p-value. Emphasise simulation and no real-world causal claim.

## Slide 7 — Recommendation and limits (60 sec)
Recommend a properly powered, pre-registered real-world test; monitor guardrail metrics; investigate data chronology. State missing cost/profit/retention evidence.

## Slide 8 — Live code walkthrough (3 min)
Run generator; open 01_cleaning to show audit/log and SQLite load; open 02_eda for chart; open 03_analysis for SQL, KPI and statistical test. Finish with limitations and questions.

**Panel Q&A (5 min):** Be ready to explain why pre-signup transactions are excluded, how activation is defined, what the p-value means, and why synthetic findings cannot justify a production rollout.
