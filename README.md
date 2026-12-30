# PACER Scraper API

Scrape PACER with a JSON API. This repo has working Python examples for DataGuru's PACER scraper APIs: PACER Docket Details and PACER Docket Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## PACER APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [PACER Docket Details](#pacer-docket-details) | Get a US federal court docket from PACER records in the free RECAP archive, with case name, docket number, court and the 30 most recent docket entries, their filing dates, docket text and document links. | $0.0006 | [https://dataguru.cc/apis/pacer-docket-details/](https://dataguru.cc/apis/pacer-docket-details/) |
| [PACER Docket Search](#pacer-docket-search) | Search US federal court filings from PACER records in the free RECAP archive by keyword, court, case name, docket number, party or filing date and get up to 20 of the newest matching documents with case names, courts, filing dates, text excerpts and docket links. | $0.0006 | [https://dataguru.cc/apis/pacer-docket-search/](https://dataguru.cc/apis/pacer-docket-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/pacer-scraper-api.git
cd pacer-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py pacer-docket-details
```

## Examples

Every example covers all 2 PACER APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O pacer.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### PACER Docket Details

Get a US federal court docket from PACER records in the free RECAP archive, with case name, docket number, court and the 30 most recent docket entries, their filing dates, docket text and document links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/pacer-docket-details/
- Documentation: https://dataguru.cc/documentation/pacer-docket-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `docket_url` | string | yes | RECAP docket URL from PACER Docket Search (e.g. https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/) or its numeric docket ID. |

**Response fields:** `docket_id`, `case_name`, `docket_number`, `court_id`, `docket_url`, `latest_entry_date`, `source`, `returned_entries`, `free_documents`, `entries`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pacer/dockets/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"docket_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "docket_id": 4214664,
  "case_name": "NATIONAL VETERANS LEGAL SERVICES PROGRAM v. United States",
  "docket_number": "1:16-cv-00745",
  "court_id": "dcd",
  "docket_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/",
  "latest_entry_date": "2026-06-12",
  "source": "RECAP Archive of PACER records (Free Law Project)",
  "returned_entries": 30,
  "free_documents": 20,
  "entries": [
    {
      "entry_number": 178,
      "date_filed": "2026-06-12",
      "description": "MANDATE of USCA as to 173 Notice of Appeal to the Federal Circuit filed by ERIC ALAN ISAACSON ; USCA Case Number 24-1757. (Attachments: # 1 USCA Judgment March 20, 2026)(zjm) (Entered: 06/17/2026)",
      "document_url": "https://storage.courtlistener.com/recap/gov.uscourts.dcd.178502/gov.uscourts.dcd.178502.178.0.pdf",
      "free_document": true,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-178"
    },
    {
      "entry_number": 177,
      "date_filed": "2024-10-30",
      "description": "LEAVE TO FILE DENIED- Letter. This document is unavailable as the Court denied its filing. Pro Se party has been notified by first class mail. \"Leave to file DENIED.\" Signed by Judge Paul L. Friedman on 10/30/2024. (mg) (Entered: 10/30/2024)",
      "document_url": "https://ecf.dcd.uscourts.gov/doc1/045010995476?caseid=178502",
      "free_document": false,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-177"
    },
    {
      "entry_number": 176,
      "date_filed": "2024-05-24",
      "description": "TRANSCRIPT OF STATUS CONFERENCE before Judge Paul L. Friedman held on 02/22/2023. Page Numbers: 1-13. Date of Issuance: 05/24/2024. Court Reporter: Sara Wick, telephone number 202-354-3284. Transcripts may be ordered by submitting the Transcript Order FormFor the first 90 days after this filing date, the transcript may be viewed at the courthouse at a public terminal or purchased from the court…",
      "document_url": "https://storage.courtlistener.com/recap/gov.uscourts.dcd.178502/gov.uscourts.dcd.178502.176.0.pdf",
      "free_document": true,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-176"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PACER Docket Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### PACER Docket Search

Search US federal court filings from PACER records in the free RECAP archive by keyword, court, case name, docket number, party or filing date and get up to 20 of the newest matching documents with case names, courts, filing dates, text excerpts and docket links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/pacer-docket-search/
- Documentation: https://dataguru.cc/documentation/pacer-docket-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `case_name` | string | no | Only cases whose name matches this text, e.g. "Apple". |
| `court` | string | no | Only these courts, as comma-separated court IDs, e.g. "nysd" or "cand,txwd". |
| `docket_number` | string | no | Only the case with this docket number, e.g. "1:16-cv-00745". |
| `filed_after` | string | no | Only documents filed on or after this date (YYYY-MM-DD). |
| `filed_before` | string | no | Only documents filed on or before this date (YYYY-MM-DD). |
| `limit` | integer | no | Maximum number of filings to return (1-20, newest first). For older filings, set filed_before. Default: `20`. |
| `nature_of_suit` | string | no | Only cases of this nature of suit, e.g. "Patent" or "Civil Rights". |
| `party_name` | string | no | Only cases with a party of this name, e.g. "Amazon.com, Inc.". |
| `query` | string | no | Search keywords in the filed documents, e.g. "motion to dismiss". Supports quoted phrases and AND/OR. Optional when case_name, docket_number or party_name is set. |

**Response fields:** `query`, `filters`, `sort`, `source`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pacer/dockets/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "motion to dismiss", "limit": 5}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "summary judgment",
  "filters": {
    "court": "cand",
    "case_name": "Google",
    "docket_number": "",
    "party_name": "Google",
    "nature_of_suit": "Patent",
    "filed_after": "2015-01-01",
    "filed_before": "2024-12-31"
  },
  "sort": "newest",
  "source": "RECAP Archive of PACER records (Free Law Project)",
  "returned_results": 20,
  "results": [
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-12-02",
      "docket_id": 17242661,
      "document_number": 234,
      "attachment_number": null,
      "snippets": [
        "NORTHERN DISTRICT OF CALIFORNIA 13 SAN FRANCISCO DIVISION 14 GOOGLE LLC, Case No. 3:20-cv-03845-EMC 15 Plaintiff, [PROPOSED] FINAL JUDGMENT 16 v. 17 SONOS, INC., 18 Defendant. 19 20 21 22 23 24 25 26 27 28 [PROPOSED] FINAL JUDGMENT Case 3:20-cv-03845-EMC Document 234"
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/234/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    },
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-11-26",
      "docket_id": 17242661,
      "document_number": 233,
      "attachment_number": 1,
      "snippets": [
        "NORTHERN DISTRICT OF CALIFORNIA 13 SAN FRANCISCO DIVISION 14 GOOGLE LLC, Case No. 3:20-cv-03845-EMC 15 Plaintiff, [PROPOSED] FINAL JUDGMENT 16 v. 17 SONOS, INC., 18 Defendant. 19 20 21 22 23 24 25 26 27 28 [PROPOSED] FINAL JUDGMENT Case 3:20-cv-03845-EMC Document 233-1"
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/233/1/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    },
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-11-05",
      "docket_id": 17242661,
      "document_number": 232,
      "attachment_number": null,
      "snippets": [
        "Clerk: Vicky Ayala Court Reporter: Marla Knox PROCEEDINGS HELD VIA ZOOM WEBINAR Status Conference – held SUMMARY Parties stated appearances. Parties agreed nothing remains in this Court but to file judgment. Court ordered parties to prepare proposed judgment for Court approval."
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/232/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PACER Docket Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
