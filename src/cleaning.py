"""Reusable data-quality cleaning helpers for the PesaPap teaching dataset."""
from __future__ import annotations
import pandas as pd

def clean_table(df: pd.DataFrame, table_name: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return a cleaned copy and an auditable cleaning log.

    The function standardises column names, removes exact duplicate rows,
    parses known date columns and applies table-specific validation.
    It does not invent missing identifiers or impute financial values.
    """
    clean = df.copy()
    log = []
    def record(action, before, after, detail):
        log.append({"table": table_name, "action": action,
                    "rows_before": int(before), "rows_after": int(after),
                    "rows_affected": int(before-after), "detail": detail})
    before = len(clean)
    clean.columns = [str(c).strip().lower() for c in clean.columns]
    record("standardise_column_names", before, len(clean), "Trimmed and lowercased column names.")
    before = len(clean)
    clean = clean.drop_duplicates().copy()
    record("remove_exact_duplicate_rows", before, len(clean), "Removed exact duplicate records.")
    date_cols = [c for c in ("signup_date", "txn_date") if c in clean.columns]
    for col in date_cols:
        before = clean[col].isna().sum()
        clean[col] = pd.to_datetime(clean[col], errors="coerce")
        log.append({"table": table_name, "action": f"parse_{col}",
                    "rows_before": int(len(clean)), "rows_after": int(len(clean)),
                    "rows_affected": int(clean[col].isna().sum()-before),
                    "detail": "Parsed dates; invalid values become NaT and are retained for audit."})
    if "amount" in clean.columns:
        before = len(clean)
        clean["amount"] = pd.to_numeric(clean["amount"], errors="coerce")
        bad = clean["amount"].isna() | (clean["amount"] < 0)
        clean["amount_valid"] = ~bad
        log.append({"table": table_name, "action": "validate_amount",
                    "rows_before": int(before), "rows_after": int(len(clean)),
                    "rows_affected": int(bad.sum()),
                    "detail": "Flagged missing, non-numeric or negative amounts; values were not imputed."})
    if {"txn_date", "signup_date"}.issubset(clean.columns):
        before = len(clean)
        # Chronology validation is performed after joining transactions to users.
        log.append({"table": table_name, "action": "chronology_check_deferred",
                    "rows_before": int(before), "rows_after": int(len(clean)),
                    "rows_affected": 0,
                    "detail": "Cross-table signup chronology is validated after the user join."})
    return clean, pd.DataFrame(log)
