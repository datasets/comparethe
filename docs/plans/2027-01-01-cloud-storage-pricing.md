# Cloud (object) storage: facts for the remake

**All quotes and URLs below were read 1 January 2027.** US$, before tax. Nothing was installed, bought or signed up for. Saved pages: `/private/tmp/claude-501/s/065783081275/scratchpad/cloud-storage-pricing/` (not kept after a reboot).

**Reader and need (kept):** a small team that keeps 1 TB of files and serves 2 TB of downloads to the internet each month, and wants a low bill. 1 TB = 1,000 GB; request charges left out.

**Search name:** "object storage pricing", with "S3 alternatives" second. "Cloud storage" alone draws people looking for Dropbox or Google Drive, so the title should say S3 or object storage early.

## Candidates (12) and who the old page missed

Amazon S3, Google Cloud Storage, **Azure Blob Storage** (left out before as unreadable; readable now), Cloudflare R2, Backblaze B2, Wasabi, Hetzner, DigitalOcean Spaces, Storj, **IDrive e2** (missed; level with the cheapest), **Tigris** (missed), **OVHcloud** (missed; cheap, but only its price could be read). Open source, self-run, one line only with no price or score: [Garage](https://garagehq.deuxfleurs.fr/) ("Garage implements the Amazon S3 API") and [SeaweedFS](https://github.com/seaweedfs/seaweedfs) ("Apache-2.0 license"). Still out: Oracle, IBM, Alibaba, Vultr, Linode, Scaleway.

## Prices (pay as you go; there is no separate yearly plan unless said)

| Service, plan | Reader's month | Sum | Exact quote and source |
|---|---|---|---|
| Backblaze B2 | $6.88 | 990 GB × $0.00695 | "$ 6.95 /TB/30-days"; "First 10GB storage is always free"; free egress "up to 3x … then $0.01/GB" [pricing](https://www.backblaze.com/cloud-storage/pricing) (US West rate) |
| IDrive e2 | $6.95 | 1 TB × $6.95; 2 TB is within 3× free | "Pay-as-you-go $6.95 per month, per TB"; "minimum storage fee of $6.95/TB"; over 3× "$0.01 /GB/Month" [pricing](https://www.idrive.com/s3-storage-e2/pricing). Yearly: "1 TB $69.50 /year $34.75 first year" = $5.79 a month |
| OVHcloud Standard | $7.55 | 931.3 GiB × $0.0081103 | "~$0.0081103" per GiB a month; external traffic "Free" [US price list](https://us.ovhcloud.com/public-cloud/prices/) |
| Wasabi | $7.99, **but the reader breaks its download rule** | 1 TB | "$7.99 TB/month"; [FAQ](https://wasabi.com/pricing/faq): monthly egress greater than stored volume "is not a good fit", may "limit or suspend your service"; "90 days" minimum [pricing](https://wasabi.com/pricing) |
| Hetzner | $9.19 (€7.49) | $7.99 base (includes 1 TB stored, 1 TB out) + 1 TB × $1.20 | "base price of € 6.49 per month"; "Egress traffic: € 1.0000 … per TB"; USD 7.99 and 1.2 in page data [product](https://www.hetzner.com/storage/object-storage/) |
| Cloudflare R2 Standard | $18.32 | 990 GB × $0.0185 | "If you subscribe … on or after January 1, 2027, you pay $0.0185 / GB-month"; "egress remains free" [pricing](https://developers.cloudflare.com/r2/pricing/). Older accounts pay $0.015 until 15 March 2027 |
| Tigris Standard | $19.90 | 995 GB × $0.02 (5 GB free) | "$0.02/GB/month", "Egress Free" [pricing](https://www.tigrisdata.com/pricing/) |
| Storj Standard | $21.00 | 1 × $7 + 2 × $7 | "Monthly storage $7/TB Egress $7/TB"; "minimum monthly fee … $5"; "30 days" minimum; "50 KB" minimum object [pricing](https://www.storj.io/pricing/) |
| DigitalOcean Spaces | $27.01 | $5 + 681.3 GiB × $0.02 + 838.6 GiB × $0.01 | "$5 per month", "250 GiB", "$0.02/GiB", "$0.01/GiB" (1 TiB out included) [pricing](https://www.digitalocean.com/pricing/spaces-object-storage) |
| Azure Blob, Hot LRS, East US | $186.10 | 1,000 × $0.0208 + 1,900 × $0.087 | [Retail Prices API](https://learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices) (documented, public): meter "Hot LRS Data Stored" 0.0208; "Standard Data Transfer Out" 0 to 100 GB, 0.087 after (Microsoft network routing; internet routing 0.08). [Pricing page](https://azure.microsoft.com/en-us/pricing/details/storage/blobs/) |
| Amazon S3 Standard, N. Virginia | $194.00 | 1,000 × $0.023 + 1,900 × $0.09 | "$0.023 per GB - first 50 TB"; "$0.090 per GB - first 10 TB / month data transfer out" [S3 list](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.csv) (14 Dec 2026), [transfer list](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/us-east-1/index.csv) (16 Dec); "100GB … free each month" [pricing](https://aws.amazon.com/s3/pricing/) |
| Google Cloud Storage Standard, Iowa | $230.04 | 926.3 GiB × $0.02 + 1,762.6 GiB × $0.12 | "$0.02 / 1 gibibyte", "$0.12 / 1 gibibyte" [pricing](https://cloud.google.com/storage/pricing) |

Free allowances: B2 and R2 10 GB stored; Tigris 5 GB; S3 and Azure 100 GB out a month; Google 5 GB stored and 100 GB out in some US regions; IDrive "Try with 10GB Free"; Storj and Wasabi trials only; Hetzner none (base fee). GCS, DigitalOcean and OVH sums are in GiB.

## The number to plot: our score out of 100

**No independent benchmark found** for these services. Searched "object storage benchmark 2026 independent latency throughput": only the vendors' own tests ([Backblaze](https://www.backblaze.com/blog/backblaze-performance-stats-q1-2026/), [IDrive](https://www.idrive.com/s3-storage-e2/e2-performance-stats)) and none cover Hetzner. They were not used, nothing was extracted, and their terms were not read. The score is therefore promises and features from makers' own pages. No speed. Download fees and minimums are price, so they are not parts.

Parts and weights (fixed before the facts were collected):

| Part | Weight | 0 to 100 rule |
|---|---|---|
| Uptime promise (SLA) | 35 | none found 0; 99% = 25; 99.9% = 75; 99.95% = 85; 99.99% = 100 |
| Protecting your data, and S3 tools | 30 | 25 each: versioning; object lock or retention lock; lifecycle rules; S3-compatible API |
| Designed durability | 20 | eleven nines stated = 100; not stated = 0 |
| Where you can keep data | 15 | US 40; Europe 40; Asia-Pacific 20 |

The SLA is for the class and redundancy priced above.

| Service | SLA | Features (V, Lock, LC, S3) | 11 nines | Regions (US, EU, AP) | Score | $ a month |
|---|---|---|---|---|---|---|
| Amazon S3 | 99.9 | ✓✓✓✓ | ✓ | ✓✓✓ | **91** | 194.00 |
| Google Cloud | 99.9 | ✓✓✓✓ | ✓ | ✓✓✓ | **91** | 230.04 |
| Wasabi (off the chart) | 99.9 | ✓✓✓✓ | ✓ | ✓✓✓ | **91** | 7.99 |
| Backblaze B2 | 99.9 | ✓✓✓✓ | ✓ | ✓✓– | **88** | 6.88 |
| Storj | 99.95 | ✓✓–✓ | ✓ | ✓✓✓ | **87** | 21.00 |
| Azure Blob | 99.9 | ✓✓✓– | ✓ | ✓✓✓ | **84** | 186.10 |
| IDrive e2 | 99.9 | ✓✓?✓ | ✓ | ✓✓✓ | **84** | 6.95 |
| Cloudflare R2 | 99.9 | –✓✓✓ | ✓ | ✓✓✓ | **84** | 18.32 |
| DigitalOcean | 99.9 | ✓?✓✓ | ? | ✓✓✓ | **64** | 27.01 |
| Tigris | ? | ✓✓✓✓ | ? | ✓✓✓ | **45** | 19.90 |
| Hetzner | ? | ✓✓✓✓ | ? | –✓– | **36** | 9.19 |
| OVHcloud (not scored) | ? | ? | ? | ? | n/a | 7.55 |

**Likely leader:** Backblaze B2 at $6.88 and 88. The frontier is B2, then S3 or Google three points higher at about 28 to 33 times the price, which is no real gap. IDrive is level on price and four points behind on one unconfirmed feature (lifecycle rules would make it 91 and the leader). So write it as "B2 or IDrive e2" unless that is resolved. Wasabi stays off the chart because its policy rules out this reader. Hetzner, Tigris and DigitalOcean score low because something is not published, not because it is known to be worse: say that beside the chart, or hatch them.

### Source of each part

| Service | SLA | Durability | Features | Regions |
|---|---|---|---|---|
| S3 | [SLA](https://aws.amazon.com/s3/sla/): credit when "Less than 99.9%" for S3 Standard | [classes](https://aws.amazon.com/s3/storage-classes/): "99.999999999% (11 nines)" | [features](https://aws.amazon.com/s3/features/): "S3 Versioning", "S3 Object Lock", "S3 Lifecycle" | [regions](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) |
| Google | [SLA](https://cloud.google.com/storage/sla): Standard in a regional location ">= 99.9%" | [durability](https://cloud.google.com/storage/docs/availability-durability): "at least 99.999999999% (11 9's)" | [interoperability](https://cloud.google.com/storage/docs/interoperability): "Object Versioning", "Bucket Lock", "Object Lifecycle Management" | [locations](https://cloud.google.com/storage/docs/locations) |
| Azure | [redundancy](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy): LRS "At least 99.9%" (documentation, not the SLA text) | same: "LRS provides at least 99.999999999% (11 9s)" | [immutability](https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview) (WORM, versioning), [lifecycle](https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview). No S3 API found (our reading) | retail price API regions |
| R2 | [SLA](https://www.cloudflare.com/r2-service-level-agreement/): "99.9%" | [durability](https://developers.cloudflare.com/r2/reference/durability/): "eleven 9s" | [S3 API](https://developers.cloudflare.com/r2/api/s3/api/): versioning calls marked ❌; lifecycle ✅; [bucket locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/) | [location](https://developers.cloudflare.com/r2/reference/data-location/): North America, Europe, Asia-Pacific hints; EU jurisdiction |
| B2 | [SLA](https://www.backblaze.com/company/policy/sla): "99.9%" | [resiliency](https://www.backblaze.com/docs/cloud-storage-resiliency-durability-and-availability): "(11 x 9s)" | [S3 API](https://www.backblaze.com/docs/cloud-storage-s3-compatible-api), [lifecycle](https://www.backblaze.com/docs/cloud-storage-lifecycle-rules), "Object Lock" on [product page](https://www.backblaze.com/cloud-storage) | [regions](https://www.backblaze.com/docs/cloud-storage-data-regions): "US East … US West … EU Central … Canada East" |
| Wasabi | [product](https://wasabi.com/cloud-object-storage): "99.9% system availability and 11x9s of durability" (the [SLA page](https://wasabi.com/legal/sla) has no text in its HTML) | same | [docs index](https://docs.wasabi.com/llms.txt): versioning, object lock, lifecycle; "fully supports the Amazon S3 and IAM APIs" | [regions](https://wasabi.com/company/storage-regions) |
| Storj | [terms](https://www.storj.io/legal/terms-of-service/): "Storage Services will be available 99.95% of the time" | [pricing FAQ](https://www.storj.io/pricing/): "11 nines" | [S3 compatibility](https://storj.dev/dcs/api/s3/s3-compatibility): versioning and Object Lock yes, lifecycle configuration "No" | "spread" across a global network ([product](https://www.storj.io/cloud-object-storage/)): US, EU, AP counted, our reading |
| IDrive | [FAQ](https://www.idrive.com/s3-storage-e2/faq): "99.9% system availability when using a single storage region" | same: "eleven 9s" | [product](https://www.idrive.com/s3-storage-e2/): "versioning", "Object lock", S3. Lifecycle rules not found | same: "US, Canada, Europe and Asia" |
| DigitalOcean | [SLA](https://www.digitalocean.com/sla/spaces): "99.9% Uptime" | not found (pricing, product, docs) | [S3 compatibility](https://docs.digitalocean.com/products/spaces/reference/s3-compatibility/): versioning (API only), lifecycle (expiry only); object lock not listed | [availability](https://docs.digitalocean.com/products/spaces/details/availability/): NYC, SFO, AMS, FRA, SGP, SYD |
| Tigris | none found (/legal/sla is a 404; the home page says "99.99% Availability", a claim, not an SLA) | not found | [S3 API](https://www.tigrisdata.com/docs/api/s3/), [object lock](https://www.tigrisdata.com/docs/buckets/object-lock/) | [regions](https://www.tigrisdata.com/docs/concepts/regions.md): USA, EUR, Asia-Pacific |
| Hetzner | none found for Object Storage (its terms give a 99.9% network figure for data centres, not this product) | not found | [product](https://www.hetzner.com/storage/object-storage/): "Object locking", "Object versioning", "Object expiry", "S3-compatible" | [FAQ](https://docs.hetzner.com/storage/object-storage/faq/general/): "only available in our European locations" |
| OVHcloud | ? | ? | ? | ? : its object-storage and SLA pages answered with a redirect and no content (ovhcloud.com, us.ovhcloud.com, docs); not worked round |

## What the old page (26 December) gets wrong or misses today

- The pick still holds at $6.88, but IDrive e2 ($6.95) was never looked at and ties it.
- "Azure: we could not read its prices": readable, about $186.
- R2's "from 1 January 2027" rate is now the current rate; reword.
- Hetzner: base is now €6.49 in its text; the page's €7.49 / $9.19 for the reader still adds up (€6.49 + €1.00).
- No quality measure or chart at all.

## Weakest facts

1. The score is a checklist of promises; four big services tie at 91 and it says nothing about speed or real reliability.
2. IDrive lifecycle rules; DigitalOcean durability and object lock; Tigris and Hetzner SLA and durability.
3. Wasabi's and Azure's SLA figures come from a product or docs page, not the SLA document.
4. Storj's regions are our reading; B2's price is the US West one.

## Homepages for screenshots

https://www.backblaze.com/cloud-storage · https://www.idrive.com/s3-storage-e2/ · https://www.ovhcloud.com/en/public-cloud/object-storage/ (may bounce; check) · https://wasabi.com · https://www.hetzner.com/storage/object-storage/ · https://www.cloudflare.com/developer-platform/products/r2/ · https://www.tigrisdata.com · https://www.storj.io · https://www.digitalocean.com/products/spaces · https://azure.microsoft.com/en-us/products/storage/blobs · https://aws.amazon.com/s3/ · https://cloud.google.com/storage
