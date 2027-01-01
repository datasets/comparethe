---
title: "Cloudflare R2: price, downloads and limits"
description: "Cloudflare R2, object storage that never charges for downloads. What 1 TB with 2 TB of downloads costs, features, score and what to watch out for."
date: 2027-01-01
app: "Cloudflare R2"
category: "object-storage"
website: https://www.cloudflare.com/developer-platform/products/r2/
price_usd_month_1tb_stored_2tb_downloaded: 18.32
our_score: 80.0
score_source: https://github.com/datasets/comparethe/blob/main/cloud-storage-pricing/data/cloud-storage-pricing.csv
screenshot: assets/screens/cloudflare-r2.jpg
---

Cloudflare R2 never charges for downloads, however many there are. That makes it the one to beat once people download far more than you store.

![Cloudflare R2's website, January 2027](assets/screens/cloudflare-r2.jpg)

| | Cloudflare R2 |
|---|---|
| **Month's bill, 1 TB stored and 2 TB downloaded** | $18 |
| **The sum** | 990 GB × $0.0185 = $18.32, after 10 GB free. Downloads are free |
| **Downloads** | Free |
| **Free** | 10 GB stored |
| **Older accounts** | $0.015 a GB until 15 March 2027 |
| **Our score** | 80 out of 100 |
| **Uptime promise** | 99.9% |
| **Versioning, object lock, lifecycle rules, S3 API** | No versioning |
| **Regions** | the US, Europe and Asia-Pacific |

[Website](https://www.cloudflare.com/developer-platform/products/r2/) · [Prices](https://developers.cloudflare.com/r2/pricing/)

## Good for

- Free downloads with no limit.
- Cheaper than Backblaze B2 once downloads pass about four times what you store.

## Watch out for

- [No versioning](https://developers.cloudflare.com/r2/api/s3/api/), so a file you overwrite is gone.
- The price went up by about a quarter for new accounts [on 1 January 2027](https://developers.cloudflare.com/r2/pricing/).

## How it scored

80 out of 100: 30 of 40 for its uptime promise, 30 of 40 for data protection and S3 tools, 20 of 20 for regions. [How the score works](https://datahub.io/compare/cloud-storage-pricing#about-the-scores).

Compare it with the others: [object storage compared](https://datahub.io/compare/cloud-storage-pricing). Prices are in US dollars, before tax, read on 1 January 2027.
