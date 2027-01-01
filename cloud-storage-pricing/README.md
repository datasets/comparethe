---
title: "S3 alternatives compared: object storage pricing for 2027"
description: "What 1 TB stored and 2 TB downloaded a month costs on Amazon S3, Google Cloud, Azure, Cloudflare R2, Backblaze B2, IDrive e2 and more, with our score for each. January 2027."
date: 2027-01-01
created: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/cloud-storage-pricing
hero_image: assets/hero.jpg
hero_image_alt: "Rows of red shelving in a storeroom, stacked with numbered reels of computer tape"
hero_image_source: "https://commons.wikimedia.org/wiki/File:Computer_tapes.jpg"
---

Object storage keeps files for websites, apps and backups, and bills for what you store and, often, what people download. Keep 1 TB and send out 2 TB a month, and Amazon S3 costs $194. Backblaze B2 and IDrive e2 cost $7.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />

Paying more buys almost nothing here. Nine of the ten score between 80 and 90, while the bill runs from $7 to $230. The difference is the download fee.

<Iframe data={{ url: "scores-and-prices.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "500px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>

| Service | Month's bill | Our score | Downloads | Uptime promise | Protection and S3 tools |
|---|---|---|---|---|---|
| **<span style={{ whiteSpace: "nowrap" }}>[IDrive e2](idrive-e2.md)</span>** | **$7** | **90** | Free up to 3 times what you store | 99.9% | All four |
| <span style={{ whiteSpace: "nowrap" }}>[Tigris](tigris.md)</span> | $20 | 90 | Free | 99.9% | All four |
| <span style={{ whiteSpace: "nowrap" }}>[Amazon S3](amazon-s3.md)</span> | $194 | 90 | $0.09 a GB after the first 100 GB | 99.9% | All four |
| <span style={{ whiteSpace: "nowrap" }}>[Google Cloud Storage](google-cloud-storage.md)</span> | $230 | 90 | $0.12 a GiB after the first 100 GB | 99.9% | All four |
| **<span style={{ whiteSpace: "nowrap" }}>[Backblaze B2](backblaze-b2.md)</span>** | **$7** | **86** | Free up to 3 times what you store | 99.9% | All four |
| <span style={{ whiteSpace: "nowrap" }}>[Storj](storj.md)</span> | $21 | 84 | $7 a TB | 99.95% | No lifecycle rules |
| <span style={{ whiteSpace: "nowrap" }}>[Cloudflare R2](cloudflare-r2.md)</span> | $18 | 80 | Free | 99.9% | No versioning |
| <span style={{ whiteSpace: "nowrap" }}>[DigitalOcean Spaces](digitalocean-spaces.md)</span> | $27 | 80 | 1 TiB included, then $0.01 a GiB | 99.9% | No object lock listed |
| <span style={{ whiteSpace: "nowrap" }}>[Azure Blob Storage](azure-blob.md)</span> | $186 | 80 | $0.087 a GB after the first 100 GB | 99.9% | No S3 API |
| <span style={{ whiteSpace: "nowrap" }}>[Hetzner](hetzner.md)</span> | $9 | 48 | 1 TB included, then $1.20 a TB | None found | All four |

</div>

Object lock stops a file being changed or deleted for a set time. Lifecycle rules delete or move old files for you. The S3 API lets tools made for Amazon S3 work with the service.

## Which one?

- **For most small teams:** [Backblaze B2](https://www.backblaze.com/cloud-storage/pricing) or [IDrive e2](https://www.idrive.com/s3-storage-e2/pricing), both $7. Take B2 if you store less than 1 TB, because IDrive bills for a whole one. Take IDrive if you want your files in Asia.
- **If people download far more than you store:** [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/), $18. Downloads are always free. It beats B2 once they pass about four times what you keep.
- **If your files must stay in Europe:** [Hetzner](https://www.hetzner.com/storage/object-storage/), $9, in Germany or Finland, if you can live without an uptime promise. B2 and IDrive have European regions too.
- **If you already run on Amazon, Google or Azure:** stay for files used inside that cloud. For files you send out to the public, moving them can cut a $190 bill to $7.
- **If you keep files but rarely send them out:** [Wasabi](https://wasabi.com/pricing), $7.99 a TB, is worth a look. It has no download fee, but [may suspend you](https://wasabi.com/pricing/faq) if downloads pass what you store, so it is not on our chart.

## About the scores

We found no independent speed test that covers these services, and we did not test them. The score counts what each maker promises and offers on its own pages:

- **Uptime promise (40 points):** the share of each month the maker commits to being up. 99.95% earns 34 points, 99.9% earns 30, and no promise earns none.
- **Protection and S3 tools (40):** ten each for versioning, object lock, lifecycle rules and the S3 API.
- **Regions (20):** eight each for the US and Europe, four for Asia-Pacific.

With more weight on uptime or on the tools, the same services stay within a few points of the top, and Hetzner stays last.

The bill is for the standard class, in US dollars before tax, from the makers' pages on 1 January 2027. We count 1 TB as 1,000 GB and leave out charges for requests, which depend on how many files you have. Amazon is priced in N. Virginia, Google in Iowa, Azure in East US.

Left out: [OVHcloud](https://us.ovhcloud.com/public-cloud/prices/), about $7.55 on its US price list, because we could not confirm its features; and Oracle, IBM, Alibaba, Vultr, Linode and Scaleway. To run your own, look at [Garage](https://garagehq.deuxfleurs.fr/) or [SeaweedFS](https://github.com/seaweedfs/seaweedfs), both open source.

Download the [prices, scores and sources](https://github.com/datasets/comparethe/blob/main/cloud-storage-pricing/data/cloud-storage-pricing.csv).

## The services, one by one

Best score first.

### IDrive e2

[![IDrive e2's website, January 2027](assets/screens/idrive-e2.jpg)](idrive-e2.md)

IDrive e2 is the cheapest way here to get everything on our list. Downloads are free up to three times what you store. **Watch out:** It bills for at least 1 TB, $6.95, however little you keep.

[More on IDrive e2: price, features and score](idrive-e2.md)

### Tigris

[![Tigris's website, January 2027](assets/screens/tigris.jpg)](tigris.md)

Tigris never charges for downloads and keeps copies near the people using them. It costs nearly three times what IDrive e2 does for the same month. **Watch out:** A young service, [now part of Dropbox](https://www.tigrisdata.com/), so plans may change.

[More on Tigris: price, features and score](tigris.md)

### Amazon S3

[![Amazon S3's website, January 2027](assets/screens/amazon-s3.jpg)](amazon-s3.md)

Amazon S3 is the original, and the one other services copy. Storing 1 TB costs $23; sending 2 TB to the internet adds $171. **Watch out:** Downloads cost $0.09 a GB after the first 100 GB each month.

[More on Amazon S3: price, features and score](amazon-s3.md)

### Google Cloud Storage

[![Google Cloud Storage's website, January 2027](assets/screens/google-cloud-storage.jpg)](google-cloud-storage.md)

Google Cloud Storage has everything on our list, and the highest bill for our month: nearly all of it is downloads. **Watch out:** Downloads cost $0.12 a GiB after the first 100 GB.

[More on Google Cloud Storage: price, features and score](google-cloud-storage.md)

### Backblaze B2

[![Backblaze B2's website, January 2027](assets/screens/backblaze-b2.jpg)](backblaze-b2.md)

Backblaze B2 charges only for what you store, with no minimum, and the first 10 GB is free. Downloads are free up to three times what you store. **Watch out:** No region in Asia: the choice is the US, Canada or Europe.

[More on Backblaze B2: price, features and score](backblaze-b2.md)

### Storj

[![Storj's website, January 2027](assets/screens/storj.jpg)](storj.md)

Storj splits each file into pieces and spreads them over many computers around the world. It promises the most uptime here, 99.95%. **Watch out:** Downloads cost $7 a TB, and every file is billed for at least 30 days.

[More on Storj: price, features and score](storj.md)

### Cloudflare R2

[![Cloudflare R2's website, January 2027](assets/screens/cloudflare-r2.jpg)](cloudflare-r2.md)

Cloudflare R2 never charges for downloads, however many there are. That makes it the one to beat once people download far more than you store. **Watch out:** No versioning, so a file you overwrite is gone.

[More on Cloudflare R2: price, features and score](cloudflare-r2.md)

### DigitalOcean Spaces

[![DigitalOcean Spaces's website, January 2027](assets/screens/digitalocean-spaces.jpg)](digitalocean-spaces.md)

DigitalOcean Spaces starts at $5 a month with 250 GiB of storage and 1 TiB of downloads included. It suits small sites already on DigitalOcean. **Watch out:** Past the first 250 GiB, storage costs three times what Backblaze B2 charges.

[More on DigitalOcean Spaces: price, features and score](digitalocean-spaces.md)

### Azure Blob Storage

[![Azure Blob Storage's website, January 2027](assets/screens/azure-blob.jpg)](azure-blob.md)

Azure Blob Storage is Microsoft's service, and the usual choice for companies already on Azure. As with Amazon and Google, downloads make up most of the bill. **Watch out:** It does not speak the S3 API, so tools made for Amazon S3 need changing.

[More on Azure Blob Storage: price, features and score](azure-blob.md)

### Hetzner Object Storage

[![Hetzner Object Storage's website, January 2027](assets/screens/hetzner.jpg)](hetzner.md)

Hetzner keeps your files in Germany or Finland, for about $9 a month. It is the cheapest here with downloads included in a flat fee. **Watch out:** We found no uptime promise for this service, which is why it scores low.

[More on Hetzner Object Storage: price, features and score](hetzner.md)
