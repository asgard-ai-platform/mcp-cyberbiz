# mcp-cyberbiz

[CYBERBIZ](https://www.cyberbiz.io/) e-commerce platform MCP Server — 112 query tools for the CYBERBIZ API.

## Features

- **112 query tools** across 11 domains (orders, customers, products, collections, promotions, branch stores, POS, stock, invoices, content, custom fields)
- **HMAC-SHA256 authentication** — secure signature-based API access
- **Swagger 2.0** compliant — auto-generated from official CYBERBIZ API spec (290 total endpoints, 112 query + 178 write)
- **A2A composable** — each tool = one atomic API call, returns standard JSON

## Quick Start

### 1. Install dependencies

```bash
pip install mcp requests pydantic
```

### 2. Set environment variables

```bash
export CYBERBIZ_USERNAME="your_hmac_username"
export CYBERBIZ_SECRET="your_hmac_secret"
```

### 3. Run

```bash
python3 mcp_server.py
```

### 4. Use with Claude / VS Code

Add to `.mcp.json`:

```json
{
  "mcpServers": {
    "mcp-cyberbiz": {
      "command": "python3",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-cyberbiz",
      "env": {
        "CYBERBIZ_USERNAME": "${CYBERBIZ_USERNAME}",
        "CYBERBIZ_SECRET": "${CYBERBIZ_SECRET}"
      }
    }
  }
}
```

## Authentication

CYBERBIZ uses **HMAC-SHA256** signature authentication:

1. Generate `X-Date` header (GMT format)
2. Build signature string: `x-date: {date}\n{METHOD} {path} HTTP/1.1`
3. For requests with body: add `Digest: SHA-256=base64(sha256(body))`
4. Sign with HMAC-SHA256 using your secret
5. Set `Authorization: hmac username="...", algorithm="hmac-sha256", headers="...", signature="..."`

## Tool Domains

| Domain | Tools | Description |
|--------|-------|-------------|
| Orders | 10 | Orders, fulfillments, returns, transactions, e-tickets, periodic orders |
| Customers | 25 | Customer data, bonus points, coupons, VIP info, custom fields |
| Products | 16 | Products, variants, options, photos, tags, descriptions |
| Collections | 12 | Smart, custom, special, add-buy, limit, variant discount collections |
| Promotions | 11 | Discounts, shop coupons, POS coupons, VIP collections/groups, bonus rules |
| Branch Stores | 8 | Store info, shipping rates, delivery config, staff |
| POS | 6 | POS shops, POS devices, POS products |
| Stock | 11 | Stock invoices, receipts, requisitions, adjustments, inventory sync |
| Invoices | 2 | E-invoices |
| Content | 7 | Blogs, articles, tags, SEO, pictures |
| Custom Fields | 4 | Custom field types and fields |

## API Coverage

- **Total API endpoints**: 290 (185 paths)
- **Implemented (query)**: 112 tools
- **Not implemented (write)**: 178 endpoints (POST/PUT/DELETE)
- **Rate limit**: 5 requests/second

## Development

```bash
# Validate tool registration
python3 -c "
import sys, os; sys.path.insert(0, '.')
os.environ['CYBERBIZ_USERNAME'] = 'test'
os.environ['CYBERBIZ_SECRET'] = 'test'
from app import mcp
import tools.order_tools, tools.customer_tools, tools.product_tools
import tools.collection_tools, tools.promotion_tools, tools.branch_store_tools
import tools.pos_tools, tools.stock_tools, tools.invoice_tools
import tools.content_tools, tools.custom_field_tools
import asyncio
print(f'{len(asyncio.run(mcp.list_tools()))} tools')
"

# Run mock tests
python3 -m pytest _tests/ -v

# Test real connection
python3 scripts/auth/test_connection.py
```

## License

MIT
