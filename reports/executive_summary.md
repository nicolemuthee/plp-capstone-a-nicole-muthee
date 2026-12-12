# Executive Summary — PesaPap Growth Analytics
**Track A | Prepared by Nicole Muthee | 12 December 2026**

## Big Idea
A digital-financial-services growth team needs to decide where to focus its next growth experiment. This capstone demonstrates how customer acquisition, activation, transaction value and onboarding conversion can be assessed in one reproducible workflow. All data is synthetic and does not represent actual PesaPap customers or performance.

## Key findings
- The seed-77 generator creates 3,000 synthetic users and 12,000 transaction events.
- 3,737 transactions (31.14%) pre-date the linked user's signup date. These fail chronology validation and should not be included in post-registration activation or customer-value analysis.
- After chronology filtering, 8,263 transactions contribute KES 10,956,778 in simulated transaction value; 2,716 of 3,000 users have at least one valid transaction (90.53%).
- The simulated onboarding experiment produces 13.81% conversion in Group B and 10.46% in Group A. The analysis notebook recomputes the two-proportion comparison, confidence interval and chi-square result from the reproducible generator.

## Recommendations
1. Treat chronology validation as a required control in any customer transaction pipeline; investigate source-system timing before correcting invalid real records.
2. Run a properly randomised, pre-registered onboarding test on real, consented and appropriately governed data before rollout. Monitor conversion alongside activation, retention, complaints and operational cost.
3. Use aggregated cohort and segment reporting to prioritise retention hypotheses, while avoiding individual-level targeting based solely on this synthetic demonstration.
4. Review acquisition channel quality using cost and downstream value, not registrations alone; cost data is not present in this dataset.

## Business impact
If validated with real operational data, this workflow can help stakeholders distinguish acquisition volume from meaningful activation, understand transaction-value drivers and make better-controlled product decisions. No monetary benefit or real-world uplift is claimed from the synthetic results.

## Limitations
The dataset is generated, not observed. Geography, channel, transaction values and experiment outcomes are artificial. The experiment is an illustrative simulation, not a field trial; the notebook's statistical significance does not imply an effect in a real population. No acquisition costs, fees, profit, customer consent, complaints or service-quality measures are available. A live BI dashboard and exported PDF/XLSX deliverables require final publication/export in the user's chosen tools; this repository includes an SVG visual report, CSV stakeholder table and presentation storyboard as editable substitutes.
