# SEC EDGAR Financials, Form 4 Insider Trading & Filings — MCP & API Quickstart

Connect **Claude Desktop, Cursor, VS Code, Python, or n8n** to official U.S. **SEC EDGAR** financial statements (normalized XBRL), parsed **Form 4** executive insider trading XML, **10-K / 10-Q / 8-K** filings, and full-text filing search in under 60 seconds.

- **RapidAPI Hub (Free Basic Tier + MCP Ready):** [Subscribe & Get API Key](https://rapidapi.com/%E9%99%88%E4%BF%8A%E8%BE%B0/api/sec-edgar-financials-insider-trading-api)
- **Zero SEC XBRL / CIK / XML boilerplate:** Pass a stock ticker (`NVDA`, `AAPL`, `MSFT`) instead of 10-digit CIKs, raw 15MB XBRL dumps, or Form 4 XML.

## Listings

- **Official MCP Registry:** [`io.github.1170610033/sec-edgar-financials-mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=sec-edgar)
- **Glama MCP server listing:** [![1170610033/sec-edgar-mcp-quickstart MCP server](https://glama.ai/mcp/servers/1170610033/sec-edgar-mcp-quickstart/badges/score.svg)](https://glama.ai/mcp/servers/1170610033/sec-edgar-mcp-quickstart)


## What You Get

| Endpoint | What It Returns |
| --- | --- |
| `GET /v1/financials` | Normalized annual (`10-K`) & quarterly (`10-Q`) financials: Revenue, Gross Profit, Operating Income, Net Income, Diluted EPS, R&D, Operating Cash Flow, CapEx, Free Cash Flow, Balance Sheet, plus computed margins, Debt-to-Equity & YoY growth. |
| `GET /v1/insider-trades` | Parsed official SEC Form 4 XML: executive/director names, officer titles, open-market buys (`P`) & sales (`S`), share counts, prices, USD values, post-transaction holdings, and net insider sentiment. |
| `GET /v1/filings` | Recent SEC filings (`10-K`, `10-Q`, `8-K`, `4`, `DEF 14A`) with direct `sec.gov` document & index URLs. |
| `GET /v1/search` | Full-text search across all SEC EDGAR filings via official EFTS by keyword, form type, ticker, and date range. |
| `GET /v1/company` | Ticker / partial name / CIK resolver + SIC industry, exchanges, fiscal year end, EIN, and recent filings. |

## 1. Connect as an MCP Server (Claude Desktop / Cursor / VS Code)

1. Subscribe to the free **Basic** plan on [RapidAPI Hub](https://rapidapi.com/%E9%99%88%E4%BF%8A%E8%BE%B0/api/sec-edgar-financials-insider-trading-api) and copy your `X-RapidAPI-Key`.
2. Add this entry to your MCP config (`claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`):

```json
{
  "mcpServers": {
    "sec-edgar-financials": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.rapidapi.com",
        "--header",
        "x-api-host: sec-edgar-financials-insider-trading-api.p.rapidapi.com",
        "--header",
        "x-api-key: YOUR_RAPIDAPI_KEY"
      ]
    }
  }
}
```

### Example AI Agent Prompts
- *"Compare NVIDIA's FY2024–FY2026 revenue, net margin, and free cash flow using the SEC EDGAR tools."*
- *"Pull the latest Form 4 executive insider trades for NVDA and summarize total open-market buys vs. sells."*
- *"Search recent 10-K filings mentioning 'sovereign AI' and list the companies with direct SEC links."*

## 2. Python Quickstart

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
python3 examples/nvda_financials_and_insiders.py
```

## 3. n8n Automation Template (Daily Insider Trading Alert)

Import `n8n/sec-insider-trading-alert-workflow.json` into n8n to run a daily schedule checking Form 4 executive insider trades across your watchlist (`NVDA`, `AAPL`, `MSFT`) and filtering high-value open-market transactions.

## License

MIT (quickstart examples, MCP config, and n8n workflow template).
