# Data documentation, provenance and ethics

## Source, licence and access date

The project dataset is generated locally by the repository's `generate_data.py` script using NumPy's random generator with seed 77. It is not scraped, purchased or supplied by PesaPap, and contains no real customer records. There is no external source-data licence; the synthetic data and generator are provided for educational reuse with this repository. Date prepared/accessed: 12 December 2026.

To regenerate, run `python generate_data.py` from the repository root. The script writes `users.csv`, `transactions.csv` and `experiment.csv` into `data/raw/`.

## Table grain and fields

| Table | One row represents | Primary key | Fields |
|---|---|---|---|
| users | One synthetic registered user | user_id | user_id, signup_date, county, acquisition_channel |
| transactions | One synthetic transaction event | txn_id | txn_id, user_id, txn_date, product, amount |
| experiment | One synthetic experiment assignment per user | user_id | user_id, group, converted |

`transactions.user_id` and `experiment.user_id` reference `users.user_id`. Amounts are simulated KES-like values, not actual financial transactions.

## Ethics and privacy statement

This project follows data-minimisation and privacy-by-design principles aligned with the assignment's Section 3.23 requirement.

- **Personal or potentially sensitive fields:** user_id is a persistent pseudonymous record identifier; signup_date can contribute to singling-out when combined with other attributes; county is a location attribute; acquisition_channel and transaction-level product/date/amount can reveal behavioural patterns if they belonged to a real person. Experiment group and conversion are behavioural attributes.
- **What was removed or pseudonymised:** the generator creates arbitrary integer IDs rather than names, phone numbers, national identity numbers, account numbers, exact addresses, device identifiers or contact details. No direct identifiers are collected. The IDs are synthetic join keys and do not map to real individuals.
- **Why published outputs do not identify individuals:** reports present aggregate counts, rates, grouped trends and segment summaries. No row-level user or transaction records are embedded in the reports. The notebooks may regenerate row-level synthetic tables locally, but no real personal data is used. Small-cell results should be suppressed before applying this workflow to any real dataset.
- **Purpose limitation:** the data is for learning and demonstration only. It must not be used to profile, contact, score or make eligibility decisions about real people.
- **Residual risk:** in a real dataset, combinations of date, location, amount and behaviour may permit re-identification even after direct identifiers are removed. A formal privacy review, access controls, retention rules and appropriate legal basis would be required before processing real customer data.

## Data-quality caveat

The generator intentionally produces transactions that may pre-date the associated signup date. These are flagged during cleaning and excluded from chronology-sensitive analysis rather than silently changed. The cleaning log records the action and row counts.
