import os
import sys
import requests

API_HOST = "sec-edgar-financials-insider-trading-api.p.rapidapi.com"
BASE_URL = f"https://{API_HOST}"


def main():
    api_key = os.getenv("RAPIDAPI_KEY")
    if not api_key:
        print("Set RAPIDAPI_KEY first (get a free key on RapidAPI Hub).", file=sys.stderr)
        sys.exit(1)

    headers = {
        "x-rapidapi-host": API_HOST,
        "x-rapidapi-key": api_key,
    }

    # 1. Normalized annual XBRL financials for NVDA
    fin = requests.get(
        f"{BASE_URL}/v1/financials",
        headers=headers,
        params={"ticker": "NVDA", "period": "annual", "limit": 3},
        timeout=30,
    )
    fin.raise_for_status()
    fin_data = fin.json()
    print(f"=== {fin_data['companyName']} ({fin_data['ticker']}) Annual Financials ===")
    for row in fin_data["financials"]:
        m = row["metrics"]
        r = row["ratios"]
        rev_b = (m["revenue"] / 1e9) if m.get("revenue") else 0
        ni_b = (m["netIncome"] / 1e9) if m.get("netIncome") else 0
        fcf_b = (r["freeCashFlow"] / 1e9) if r.get("freeCashFlow") else 0
        print(
            f"{row['period']} (end {row['periodEnd']}): "
            f"Rev=${rev_b:.2f}B | NetIncome=${ni_b:.2f}B | FCF=${fcf_b:.2f}B | NetMargin={r.get('netMarginPct')}%"
        )

    # 2. Parsed Form 4 executive insider trades for NVDA
    ins = requests.get(
        f"{BASE_URL}/v1/insider-trades",
        headers=headers,
        params={"ticker": "NVDA", "limit": 5},
        timeout=30,
    )
    ins.raise_for_status()
    ins_data = ins.json()
    print(f"\n=== Latest Form 4 Insider Summary ({ins_data['ticker']}) ===")
    print(ins_data["summary"])
    for filing in ins_data["insiderFilings"][:3]:
        role = filing["roles"].get("officerTitle") or ("Director" if filing["roles"].get("isDirector") else "Insider")
        print(f"- {filing['filingDate']} | {filing['insiderName']} ({role}) | {filing['transactionCount']} tx")


if __name__ == "__main__":
    main()
