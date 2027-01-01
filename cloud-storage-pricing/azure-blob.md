---
title: "Azure Blob Storage: price, downloads and limits"
description: "Azure Blob Storage, Microsoft's object storage. What 1 TB with 2 TB of downloads costs, features, score and what to watch out for."
date: 2027-01-01
app: "Azure Blob Storage"
category: "object-storage"
website: https://azure.microsoft.com/en-us/products/storage/blobs
price_usd_month_1tb_stored_2tb_downloaded: 184.67
our_score: 80.0
score_source: https://github.com/datasets/comparethe/blob/main/cloud-storage-pricing/data/cloud-storage-pricing.csv
screenshot: assets/screens/azure-blob.jpg
---

Azure Blob Storage is Microsoft's service, and the usual choice for companies already on Azure. As with Amazon and Google, downloads make up most of the bill.

![Azure Blob Storage's website, January 2027](assets/screens/azure-blob.jpg)

| | Azure Blob Storage |
|---|---|
| **Month's bill, 1 TB stored and 2 TB downloaded** | $185 |
| **The sum** | 931 GiB × $0.0208 + 1,900 GB × $0.087 = $185 |
| **Downloads** | $0.087 a GB after the first 100 GB |
| **Free** | 100 GB of downloads a month |
| **Region priced** | East US, hot tier, one-site copies (LRS) |
| **Our score** | 80 out of 100 |
| **Uptime promise** | 99.9% |
| **Versioning, object lock, lifecycle rules, S3 API** | No S3 API |
| **Regions** | the US, Europe and Asia-Pacific |
| **Sites holding each file** | [One, as priced](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy) |

[Website](https://azure.microsoft.com/en-us/products/storage/blobs) · [Prices](https://azure.microsoft.com/en-us/pricing/details/storage/blobs/)

## Good for

- Versioning, [locked storage](https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview) and lifecycle rules.
- The natural choice if the rest of your system runs on Azure.

## Watch out for

- We found no S3 API, so tools made for Amazon S3 need changing.
- Downloads cost $0.087 a GB after the first 100 GB.

## How it scored

80 out of 100: 30 of 40 for its uptime promise, 30 of 40 for data protection and S3 tools, 20 of 20 for regions. [How the score works](https://datahub.io/compare/cloud-storage-pricing#about-the-scores).

Compare it with the others: [object storage compared](https://datahub.io/compare/cloud-storage-pricing). Prices are in US dollars, before tax, read on 1 January 2027.
