---
title: "Cloud storage pricing: Amazon S3 vs Cloudflare R2 vs Backblaze B2"
description: "Our pick for 1 TB stored and 2 TB downloaded a month: Backblaze B2, about $7. Amazon S3, Cloudflare R2, Wasabi, Google Cloud Storage and three more priced with the sums shown. Checked 26 December 2026."
date: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/cloud-storage-pricing
hero_image: assets/hero.jpg
hero_image_alt: "Rows of red shelving in a storeroom, stacked with numbered reels of computer tape"
hero_image_credit: "Linda Bartlett for the National Cancer Institute, 1980, public domain"
hero_image_credit_url: "https://commons.wikimedia.org/wiki/File:Computer_tapes.jpg"
---

Object storage services keep files and data in "buckets" and bill by the amount stored and, often, by the amount downloaded. This page is for a small team that keeps 1 TB of files and serves 2 TB of downloads to the internet each month, and wants the lowest bill.

*How this page was made: AI agents compared these products from the makers' own published pages on 26 December 2026, and a second agent checked the prices and product claims against those pages; what could not be confirmed is listed below. Nobody tested the products. The name in the byline is the account the page is published from; they did not write it.*

## Our pick

**[Backblaze B2](https://www.backblaze.com/cloud-storage/pricing)**, pay as you go, about $7 a month for our reader. Storage is $6.95 per TB and downloads are free up to three times what you store, so 2 TB of downloads costs nothing; there is no minimum file size or minimum storage time. What it does not give you is unlimited free downloads: past three times your storage, each GB costs $0.01.

- **If downloads are more than about four times what you store:** [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/) never charges for downloads. 1 TB costs about $18 a month, however much is downloaded.
- **If your data should stay in the EU:** [Hetzner Object Storage](https://www.hetzner.com/storage/object-storage/), $9.19 a month for our reader (€7.49 if you pay in euros), in Germany or Finland only.
- **If the rest of your system is on Amazon or Google:** our reader pays about $194 on Amazon S3 and $230 on Google Cloud Storage, nearly all of it for downloads.

What would change the pick: more downloads. At about 4.1 TB a month from 1 TB stored, B2 and R2 cost the same.

## What we compared on

1. **Price** for 1 TB stored and 2 TB downloaded to the internet in a month, in the standard (always available) storage class, counting 1 TB as 1,000 GB. Request charges are left out of the sums.
2. **What downloads cost** (the key one): the download fee, often called egress, is where the bills differ most.
3. **Minimums:** a monthly minimum, a minimum time each file is billed for, or a minimum billed file size.
4. **What the rate covers:** the region and storage class the price is for.

## Backblaze B2 vs Cloudflare R2 vs Amazon S3

| | Backblaze B2 | Cloudflare R2 | Amazon S3 |
|---|---|---|---|
| **Storage rate** | $6.95 per TB | $0.0185 per GB ($18.50 per TB), from 1 January 2027 | $0.023 per GB ($23 per TB) |
| **Download rate** | Free up to 3× storage, then $0.01 per GB | Free | $0.09 per GB after 100 GB free |
| **Storage, 1 TB** | 990 GB × $6.95 per TB = $6.88 (10 GB free) | 990 GB × $0.0185 = $18.32 (10 GB free) | 1,000 GB × $0.023 = $23 |
| **Downloads, 2 TB** | $0 | $0 | 1,900 GB × $0.09 = $171 |
| **Month** | **$6.88** | **$18.32** | **$194** |

**Deciding factor: the download fee.** On S3 the downloads cost seven times the storage. B2 and R2 charge nothing for our reader's downloads, and B2's storage rate is under half of R2's. R2 pulls ahead only when downloads pass about 4.1 TB a month: $6.88 + $0.01 × 1,144 GB = $18.32.

## All options

✅ meets the need · 🟡 meets it, with the limit named · ❌ does not · ❓ not confirmed on a maker's page. Prices are for 1 TB stored and 2 TB downloaded in a month, pay as you go, billed monthly, in US dollars unless shown, before tax; the price column carries no marks. Under Downloads, ✅ means our reader's 2 TB of downloads cost nothing; under Minimums, that there is none.

| Service | Month for our reader | Downloads | Minimums | Rate is for |
|---|---|---|---|---|
| **[Backblaze B2](https://www.backblaze.com/cloud-storage/pricing)** | $6.88: 990 GB × $6.95 per TB | ✅ Free up to 3× storage, then $0.01 per GB | ✅ None on file size or storage time | Pay as you go; one rate shown |
| [Hetzner Object Storage](https://www.hetzner.com/storage/object-storage/) | $9.19: $7.99 base + 1 TB × $1.20 (€7.49 in euros) | 🟡 1 TB included, then $1.20 per TB | 🟡 $7.99 base; files billed as 64 KB at least | Germany and Finland; one class |
| [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/) | $18.32: 990 GB × $0.0185, the rate from 1 January 2027 | ✅ Free | ✅ None for Standard | Standard class; one rate shown |
| [Storj](https://www.storj.io/pricing/) | $21: 1 TB × $7 + 2 TB × $7 | ❌ $7 per TB | 🟡 $5 a month; 30-day minimum; files billed as 50 KB at least | Standard plan, spread worldwide |
| [DigitalOcean Spaces](https://www.digitalocean.com/pricing/spaces-object-storage) | $27.01: $5 (250 GiB included) + 681 GiB × $0.02 + 839 GiB × $0.01 | 🟡 1 TiB included, then $0.01 per GiB | 🟡 $5 a month | One plan |
| [Amazon S3](https://aws.amazon.com/s3/pricing/) | $194: $23 + 1,900 GB × $0.09 | ❌ $0.09 per GB after 100 GB free | ✅ None for S3 Standard | S3 Standard, US East (N. Virginia) |
| [Google Cloud Storage](https://cloud.google.com/storage/pricing) | $230.04: 926.3 GiB × $0.02 + 1,762.6 GiB × $0.12 | ❌ $0.12 per GiB after 100 GB free | ✅ None for Standard | Standard, Iowa (us-central1), single region |
| [Wasabi](https://wasabi.com/pricing) | $7.99 on paper, but our reader breaks its download rule | ❌ No fee, but downloads may not exceed storage | 🟡 1 TB a month; 90-day minimum; files billed as 4 KB at least | Pay as You Go; same in North America, EMEA and APAC |

Left out: Microsoft Azure Blob Storage (not priced here: we could not read its prices); IDrive e2, Tigris, Oracle, IBM, Alibaba, Vultr, Linode, OVH, Scaleway, Telnyx and open-source stores you run yourself, none looked at.

### Fine print

- **Backblaze B2:** the first 10 GB stored is free. Class A, B and C requests are free on pay as you go. Downloads through partner networks, Cloudflare and Fastly among them, are free without the 3× limit.
- **Cloudflare R2:** the price is rising. Accounts opened before 1 January 2027 pay $0.015 per GB (990 GB × $0.015 = $14.85) until 15 March 2027, then $0.0185; we used the new rate. Requests cost $4.50 per million writes and $0.36 per million reads, after a free monthly allowance.
- **Hetzner:** prices are before VAT; the dollar figures are Hetzner's own, from its page's currency switch. The base price is charged whenever a bucket exists, even an empty one. Requests are free.
- **Wasabi:** its [pricing FAQ](https://wasabi.com/pricing/faq) says a use where monthly downloads exceed stored data "is not a good fit" and that it may "limit or suspend your service".
- **Amazon S3:** the figures are from Amazon's published price lists for [S3](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.csv) and [data transfer](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/us-east-1/index.csv), dated 14 and 16 December 2026. Its pricing page says "There is no minimum charge".
- **Google Cloud Storage and DigitalOcean** price per GiB (1.074 GB), so our reader's 1,000 GB is 931 GiB and 2,000 GB is 1,863 GiB; the sums above are in GiB. Google's free 5 GB and 100 GB apply in three US regions.

## What we did not check

- Speed, reliability, support, or how well each works with tools written for Amazon S3.
- Request charges for our reader (they depend on the number of files), and Amazon's and Google's request rates.
- Backblaze's and Cloudflare's prices by region: each page shows one rate.
- Cheaper classes for rarely read data, yearly commitments and volume discounts.
- Taxes anywhere.

## Checked 26 Dec 2026

Every figure comes from the makers' own pages linked on this page, read on this date.
