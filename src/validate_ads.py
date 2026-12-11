#!/usr/bin/env python3
"""Validate the FlixBus Meta Ad Library CSV without inventing missing data."""
from pathlib import Path
from urllib.parse import urlparse
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "flixbus_ads.csv"
REQUIRED_COLUMNS = [
    "ad_id", "page_name", "page_id", "ad_text", "headline", "description",
    "start_date", "end_date", "platforms", "media_type", "image_path",
    "ad_snapshot_url", "country", "collection_date", "notes",
]

def main():
    if not CSV_PATH.exists():
        raise SystemExit(f"Dataset not found: {CSV_PATH}")
    df = pd.read_csv(CSV_PATH, dtype=str).fillna("")
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise SystemExit("Missing columns: " + ", ".join(missing))

    print(f"Rows loaded: {len(df)}")
    if df.empty:
        print("Dataset is an empty template; no FlixBus ad records have been verified yet.")
        return

    errors = []
    if df["ad_id"].str.strip().eq("").any():
        errors.append("One or more rows have a blank ad_id.")
    duplicates = df.loc[
        df["ad_id"].duplicated(keep=False) & df["ad_id"].ne(""), "ad_id"
    ].unique()
    if len(duplicates):
        errors.append("Duplicate Ad IDs: " + ", ".join(duplicates))

    invalid_urls = []
    for url in df["ad_snapshot_url"].str.strip():
        if url and (
            urlparse(url).scheme not in {"http", "https"}
            or "facebook.com/ads/library" not in url
        ):
            invalid_urls.append(url)
    if invalid_urls:
        errors.append(f"Invalid Meta Ad Library snapshot URLs: {invalid_urls}")

    blank_page_ids = int(df["page_id"].str.strip().eq("").sum())
    if blank_page_ids:
        print(f"Rows with blank/unverified Page ID: {blank_page_ids}")

    if errors:
        print("\nVALIDATION ISSUES")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("Validation passed: no duplicate non-empty Ad IDs or invalid snapshot URLs.")

if __name__ == "__main__":
    main()
