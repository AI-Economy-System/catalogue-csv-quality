# Catalogue CSV Quality — free evaluation

Check the formatting and completeness of small local product catalogues before using them in another system. Intended for evaluation by catalogue maintainers, not a production inventory service.

[Download the free v0.1.0 evaluation ZIP](https://github.com/AI-Economy-System/catalogue-csv-quality/releases/tag/v0.1.0-candidate) (Python 3.11 required; no additional Python packages). Use the attached evaluation ZIP, not GitHub-generated source archives.

## What it checks

- Missing or invalid fields and exact duplicate SKU keys.
- Integer GBP pence and stock units within the documented limits.
- An exact CSV header: `sku,name,price_pence,stock`.

## Try the fictional example first

Extract to an ordinary local directory. Read `CUSTOMER_GUIDE.txt` and `EVALUATION_TERMS.txt` in the ZIP, then run in PowerShell from that directory:

```powershell
python -I -B .\catalogue_quality.py .\FICTIONAL_EXAMPLE.csv .\review.json --confirm-local-input
```

Input limits: UTF-8 CSV (optional BOM), up to 1 MiB and 1,000 logical records. The report lists record numbers, field names and issue types, not original field values. Use only authorized, nonpersonal local product CSV copies. Keep independent backups and verify all results. Do not use network paths; network-path rejection is not enforced. Zero reported issues does not guarantee correct stock or prices.

## Feedback and support

If you independently try the tool, you may optionally report whether the fictional example or a permitted local evaluation worked and describe non-sensitive problems at [GitHub Issues](https://github.com/AI-Economy-System/catalogue-csv-quality/issues). Do not upload your source CSV, credentials, personal or confidential data. Use fictional examples for reproducible issues. Issues may be public. No guaranteed accuracy, availability, response time or future update is promised. The free evaluation terms included in the ZIP apply; nothing here extends those terms.

Evaluation ZIP SHA-256: `149083FB9026F987684ABB0A44012326E01F9C8FF0A02D94F06C1050379D04C9`.
