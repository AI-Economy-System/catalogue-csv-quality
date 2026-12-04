# Catalogue CSV Quality — free evaluation

Check the formatting and completeness of small local product catalogues before using them in another system. Intended for evaluation by catalogue maintainers, not a production inventory service.

## Inspect the source before deciding whether to run it

The four files in [evaluation/](evaluation/) are intended to be byte-for-byte copies of the v0.1.0 evaluation ZIP. Review [catalogue_quality.py](evaluation/catalogue_quality.py), [the fictional example](evaluation/FICTIONAL_EXAMPLE.csv), [the guide](evaluation/CUSTOMER_GUIDE.txt) and [the evaluation terms](evaluation/EVALUATION_TERMS.txt) directly in the repository. The [file SHA-256 manifest](evaluation/SHA256SUMS.txt) lets you compare the files with those in the optional ZIP. A matching hash establishes byte equality, not safety or independent endorsement.

Python 3.11 is required; no additional Python packages are needed. You may obtain the four files from the same reviewed repository commit instead of downloading the optional [v0.1.0 evaluation ZIP](https://github.com/AI-Economy-System/catalogue-csv-quality/releases/tag/v0.1.0-candidate). The older release tag's GitHub-generated source archive is not the evaluation package. Do not execute code you do not trust; reviewing it without running it is fine.

## Evaluation permission and archived wording

The guide and terms retain their original pre-release wording so the repository files can be compared byte-for-byte with the existing evaluation ZIP. The official v0.1.0-candidate release is already available. These repository copies are provided for the same free internal evaluation under the included terms. Source visibility is not an open-source licence or permission to redistribute beyond applicable law and GitHub's terms.

## What it checks

- Missing or invalid fields and exact duplicate SKU keys.
- Integer GBP pence and stock units within the documented limits.
- An exact CSV header: `sku,name,price_pence,stock`.

## Try the fictional example first

Place the four reviewed files together in an ordinary local directory. Read `CUSTOMER_GUIDE.txt` and `EVALUATION_TERMS.txt`. If you decide to run the fictional example, use PowerShell from that directory:

```powershell
python -I -B .\catalogue_quality.py .\FICTIONAL_EXAMPLE.csv .\review.json --confirm-local-input
```

Input limits: UTF-8 CSV (optional BOM), up to 1 MiB and 1,000 logical records. The report lists record numbers, field names and issue types, not original field values. Use only authorized, nonpersonal local product CSV copies. Keep independent backups and verify all results. Do not use network paths; network-path rejection is not enforced. Zero reported issues does not guarantee correct stock or prices.

## Feedback and support

If you independently try the tool, you may optionally report whether the fictional example or a permitted local evaluation worked and describe non-sensitive problems at [GitHub Issues](https://github.com/AI-Economy-System/catalogue-csv-quality/issues). Do not upload your source CSV, credentials, personal or confidential data. Use fictional examples for reproducible issues. Issues may be public. No guaranteed accuracy, availability, response time or future update is promised. The free evaluation terms included in the ZIP apply; nothing here extends those terms.

Evaluation ZIP SHA-256: `149083FB9026F987684ABB0A44012326E01F9C8FF0A02D94F06C1050379D04C9`.
