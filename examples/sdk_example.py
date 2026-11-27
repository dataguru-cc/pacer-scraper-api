"""PACER scraper API: DataGuru Python SDK example.

Runs DataGuru's PACER APIs and prints the JSON they return:
  - PACER Docket Details: $0.0022 per successful request ($2.20 per 1,000)
  - PACER Docket Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py pacer-docket-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def pacer_docket_details(dg):
    """PACER Docket Details: Get a US federal court docket from PACER records in the free RECAP archive, with case name, docket number, court and the 30 most recent docket entries, their filing dates, docket text and document links."""
    return dg.call(
        "pacer-docket-details",
        docket_url="https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/",
    )


def pacer_docket_search(dg):
    """PACER Docket Search: Search US federal court filings from PACER records in the free RECAP archive by keyword, court, case name, docket number, party or filing date and get up to 20 of the newest matching documents with case names, courts, filing dates, text excerpts and docket links."""
    return dg.call(
        "pacer-docket-search",
        query="motion to dismiss",
        limit=5,
    )


EXAMPLES = {
    "pacer-docket-details": pacer_docket_details,
    "pacer-docket-search": pacer_docket_search,
}
DEFAULT = ['pacer-docket-details', 'pacer-docket-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
