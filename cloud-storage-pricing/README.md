---
title: "S3 alternatives compared: object storage pricing for 2027"
description: "What 1 TB stored and 2 TB downloaded a month costs on Amazon S3, Google Cloud, Azure, Cloudflare R2, Backblaze B2, IDrive e2, OVHcloud and more, with our score for each. January 2027."
date: 2027-01-01
created: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/cloud-storage-pricing
hero_image: assets/hero.jpg
hero_image_alt: "Rows of red shelving in a storeroom, stacked with numbered reels of computer tape"
hero_image_source: "https://commons.wikimedia.org/wiki/File:Computer_tapes.jpg"
---

Object storage keeps files for websites, apps and backups, and bills for what you store and, often, what people download. Keep 1 TB and send out 2 TB a month, and Amazon S3 costs $192. OVHcloud, Backblaze B2 and IDrive e2 cost $7 or $8.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />

Paying more buys almost nothing here. Ten of the eleven score between 80 and 90, and ten points is one missing tool, while the bill runs from $7 to $230. The difference is the download fee. The catch: in most regions, OVHcloud and B2 keep each file at one site.

<Iframe data={{ url: "scores-and-prices.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "530px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>

| Service | Month's bill | Our score | Downloads | Protection and S3 tools | Sites holding each file |
|---|---|---|---|---|---|
| **<span style={{ whiteSpace: "nowrap" }}>[IDrive e2](idrive-e2.md)</span>** | **$7** | **90** | Free up to 3 times what you store | All four | Not stated |
| **<span style={{ whiteSpace: "nowrap" }}>[OVHcloud](ovhcloud.md)</span>** | **$8** | **90** | Free | All four | [One; three in Paris and Milan](https://us.ovhcloud.com/public-cloud/regions-availability/) |
| <span style={{ whiteSpace: "nowrap" }}>[Tigris](tigris.md)</span> | $19 | 90 | Free | All four | [Depends on bucket type](https://www.tigrisdata.com/docs/buckets/locations/) |
| <span style={{ whiteSpace: "nowrap" }}>[Amazon S3](amazon-s3.md)</span> | $192 | 90 | $0.09 a GB after the first 100 GB | All four | [Three or more](https://aws.amazon.com/s3/storage-classes/) |
| <span style={{ whiteSpace: "nowrap" }}>[Google Cloud Storage](google-cloud-storage.md)</span> | $230 | 90 | $0.12 a GiB after the first 100 GB | All four | [Two or more](https://docs.cloud.google.com/storage/docs/availability-durability) |
| **<span style={{ whiteSpace: "nowrap" }}>[Backblaze B2](backblaze-b2.md)</span>** | **$7** | **86** | Free up to 3 times what you store | All four | [One in most regions](https://www.backblaze.com/docs/cloud-storage-data-regions) |
| <span style={{ whiteSpace: "nowrap" }}>[Cloudflare R2](cloudflare-r2.md)</span> | $18 | 80 | Free | No versioning | [Several](https://developers.cloudflare.com/r2/reference/durability/) |
| <span style={{ whiteSpace: "nowrap" }}>[Storj](storj.md)</span> | $21 | 80 | $7 a TB | No lifecycle rules | [Many](https://www.storj.io/pricing/) |
| <span style={{ whiteSpace: "nowrap" }}>[DigitalOcean Spaces](digitalocean-spaces.md)</span> | $27 | 80 | 1 TiB included, then $0.01 a GiB | No object lock listed | Not stated |
| <span style={{ whiteSpace: "nowrap" }}>[Azure Blob Storage](azure-blob.md)</span> | $185 | 80 | $0.087 a GB after the first 100 GB | No S3 API | [One, as priced](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy) |
| <span style={{ whiteSpace: "nowrap" }}>[Hetzner](hetzner.md)</span> | $9 | 48 | 1 TB included, then $1.20 a TB | All four | [One](https://docs.hetzner.com/storage/object-storage/faq/general/) |

</div>

Object lock stops a file being changed or deleted for a set time. Lifecycle rules delete or move old files for you. Versioning keeps the old copy when a file is replaced. The S3 API lets tools made for Amazon S3 work with the service.

## Which one?

- **For most small teams:** any of three, all $7 or $8. Choose by what might change:
  - [IDrive e2](https://www.idrive.com/s3-storage-e2/pricing) has everything on our list, Asia included, if you store 1 TB or more.
  - [Backblaze B2](https://www.backblaze.com/cloud-storage/pricing) if you store less: you pay only for what you keep. It has [no site in Asia](https://www.backblaze.com/docs/cloud-storage-data-regions).
  - [OVHcloud](https://us.ovhcloud.com/public-cloud/object-storage/) is the one if downloads may grow. The other two charge $0.01 a GB past three times what you store; OVHcloud has no download fee, though [its terms](https://us.ovhcloud.com/legal/service-specific-terms) let it limit very heavy use.
- **If these are your only copies:** keep them at two of the three above, about $14 a month, or use [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/), $18, which spreads each file over several data centres.
- **If your files must stay in Europe:** OVHcloud, B2 and IDrive all have sites there. [Hetzner](https://www.hetzner.com/storage/object-storage/), $9, is a German company and stores only in Germany and Finland.
- **If you already run on Amazon, Google or Azure:** stay for files used inside that cloud. For files you send out to the public, moving them can cut a $190 bill to $8, after a one-off fee to take them out.

## About the scores

We did not test the services, and found no independent speed test that covers them. The score counts what each maker promises on its own pages:

- **Uptime promise (40 points):** the share of each month the maker commits to being up. 99.99% would earn all 40, the 99.9% that ten of them promise earns 30, and no promise earns none.
- **Protection and S3 tools (40):** ten each for versioning, object lock, lifecycle rules and the S3 API.
- **Regions (20):** eight each for the US and Europe, four for Asia-Pacific.

Not counted: speed, support, and how many sites hold each file, because some makers don't say.

The bill is for the standard class, in US dollars before tax, from the makers' pages on 1 January 2027. We count 1 TB as 1,000 GB, which is 931 of the larger GiB some makers bill in, and leave out charges for requests. Amazon is priced in N. Virginia, Google in Iowa, Azure in East US.

Left out: [Wasabi](https://wasabi.com/pricing), $7.99 a TB, which [may suspend you](https://wasabi.com/pricing/faq) if downloads regularly pass what you store. We did not look at Oracle, IBM, Vultr, Linode or Scaleway. To run your own, try [Garage](https://garagehq.deuxfleurs.fr/) or [SeaweedFS](https://github.com/seaweedfs/seaweedfs), both open source.

Download the [prices, scores and sources](https://github.com/datasets/comparethe/blob/main/cloud-storage-pricing/data/cloud-storage-pricing.csv).

## The services, one by one

Best score first.

### IDrive e2

[![IDrive e2's website, January 2027](assets/screens/idrive-e2.jpg)](idrive-e2.md)

IDrive e2 has everything on our list, for $7. Downloads are free up to three times what you store. **Watch out:** It bills for at least 1 TB, $6.95, however little you keep.

[More on IDrive e2: price, features and score](idrive-e2.md)

### OVHcloud Object Storage

[![OVHcloud Object Storage's website, January 2027](assets/screens/ovhcloud.jpg)](ovhcloud.md)

OVHcloud charges for storage only: there is no download fee. It ticks everything on our list and has sites on four continents. **Watch out:** Its terms let it limit very heavy use.

[More on OVHcloud Object Storage: price, features and score](ovhcloud.md)

### Tigris

[![Tigris's website, January 2027](assets/screens/tigris.jpg)](tigris.md)

Tigris never charges for downloads and keeps copies near the people using them. It costs more than twice what OVHcloud does for the same month. **Watch out:** A young service, [now part of Dropbox](https://www.tigrisdata.com/), so plans may change.

[More on Tigris: price, features and score](tigris.md)

### Amazon S3

[![Amazon S3's website, January 2027](assets/screens/amazon-s3.jpg)](amazon-s3.md)

Amazon S3 is the original, and the one other services copy. Storing 1 TB costs $21; sending 2 TB to the internet adds $171. **Watch out:** Downloads cost $0.09 a GB after the first 100 GB each month.

[More on Amazon S3: price, features and score](amazon-s3.md)

### Google Cloud Storage

[![Google Cloud Storage's website, January 2027](assets/screens/google-cloud-storage.jpg)](google-cloud-storage.md)

Google Cloud Storage has everything on our list, and the highest bill for our month: nearly all of it is downloads. **Watch out:** Downloads cost $0.12 a GiB after the first 100 GB.

[More on Google Cloud Storage: price, features and score](google-cloud-storage.md)

### Backblaze B2

[![Backblaze B2's website, January 2027](assets/screens/backblaze-b2.jpg)](backblaze-b2.md)

Backblaze B2 charges only for what you store, with no minimum, and the first 10 GB is free. Downloads are free up to three times what you store. **Watch out:** No region in Asia: the choice is the US, Canada or Europe.

[More on Backblaze B2: price, features and score](backblaze-b2.md)

### Cloudflare R2

[![Cloudflare R2's website, January 2027](assets/screens/cloudflare-r2.jpg)](cloudflare-r2.md)

Cloudflare R2 never charges for downloads, however many there are. The natural choice if your site already runs on Cloudflare. **Watch out:** No versioning, so a file you overwrite is gone.

[More on Cloudflare R2: price, features and score](cloudflare-r2.md)

### Storj

[![Storj's website, January 2027](assets/screens/storj.jpg)](storj.md)

Storj splits each file into pieces and spreads them over many computers around the world. **Watch out:** Downloads cost $7 a TB, and every file is billed for at least 30 days.

[More on Storj: price, features and score](storj.md)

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

Hetzner keeps your files in Germany or Finland, for about $9 a month. The base price covers 1 TB stored and 1 TB downloaded. **Watch out:** We found no uptime promise for this service, which is why it scores low.

[More on Hetzner Object Storage: price, features and score](hetzner.md)
