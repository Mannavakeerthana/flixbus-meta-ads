# FlixBus Meta Ads Research Dataset

A structured research project for collecting and analysing publicly visible FlixBus advertisements in the Meta Ad Library.

## Scope
- Advertiser keyword: **FlixBus**
- Research market: **United Kingdom (GB)**
- Source: [Meta Ad Library — FlixBus UK search](https://www.facebook.com/ads/library/?active_status=all&ad_type=ALL&country=GB&q=FlixBus&search_type=keyword)
- Dataset formats: CSV and JSON
- Analysis: Python validation and summary notebook

## Current dataset status
This repository begins with an **empty dataset template**. No ad records have been added. Enter only information visible in the Meta Ad Library or supported by supplied screenshots. Never invent Ad IDs, Page IDs, dates, ad copy, platforms, or snapshot links.

## Dataset fields
| Field | Description |
|---|---|
| ad_id | Meta Ad Library Ad ID |
| page_name | Advertiser/Page name shown by Meta |
| page_id | Page ID, only when independently visible and verified |
| ad_text | Main ad copy |
| headline | Ad headline, if shown |
| description | Link description, if shown |
| start_date | First shown / start date (YYYY-MM-DD) |
| end_date | End date, if shown; otherwise blank |
| platforms | Platforms displayed by Meta |
| media_type | Image, video, carousel, or other visible format |
| image_path | Optional local reference filename |
| ad_snapshot_url | Ad Library snapshot URL copied from the source |
| country | Country filter used (GB) |
| collection_date | Collection date (YYYY-MM-DD) |
| notes | Uncertainty, missing fields, and verification notes |

## Getting started
1. Open the Meta Ad Library search link above and select/confirm United Kingdom.
2. Open an ad and transcribe only details that are visible.
3. Leave unknown fields blank. **Do not use an Ad ID as a Page ID.**
4. Add verified records to `data/flixbus_ads.csv`.
5. Install dependencies and validate:

```bash
pip install -r requirements.txt
python src/validate_ads.py
```

6. Open `notebooks/FlixBus_Meta_Ads.ipynb` in Google Colab or Jupyter for validation, summaries, charts, and exports.

## Collection and usage notes
- This project does not assume access to an authenticated Meta API token.
- Follow Meta Ad Library access rules. Do not bypass login prompts, CAPTCHAs, rate limits, or other access controls.
- Public visibility does not automatically grant permission to reuse creative assets. Respect copyright and platform terms.
- Blank values mean unverified or unavailable information, not values to infer.

## Repository structure
```
data/
  flixbus_ads.csv
  flixbus_ads.json
notebooks/
  FlixBus_Meta_Ads.ipynb
src/
  validate_ads.py
requirements.txt
```
