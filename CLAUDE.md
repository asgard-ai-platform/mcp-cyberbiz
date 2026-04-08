# CLAUDE.md — mcp-cyberbiz

CYBERBIZ 電商平台 MCP Server，提供 112 個查詢工具。

## 快速啟動

```bash
# 設定環境變數
export CYBERBIZ_USERNAME="your_username"
export CYBERBIZ_SECRET="your_secret"

# 執行
python3 mcp_server.py
```

## 架構

- **認證方式**: HMAC-SHA256（單一認證）
- **API Base**: https://api.cyberbiz.co
- **工具數**: 112 個查詢工具（GET endpoints）
- **模組數**: 11 個 domain modules

## 模組分佈

| 模組 | 工具數 | 說明 |
|------|--------|------|
| order_tools | 10 | 訂單、出貨、退貨、交易記錄 |
| customer_tools | 25 | 顧客、紅利、優惠券、VIP |
| product_tools | 16 | 商品、款式、選項、標籤 |
| collection_tools | 12 | 智慧/自訂/任選/加價購/限購/單品折扣群組 |
| promotion_tools | 11 | 全館活動、優惠券、VIP 設定 |
| branch_store_tools | 8 | 門市、運費、店員 |
| pos_tools | 6 | POS 商店、POS 機 |
| stock_tools | 11 | 進倉/出倉/調倉/庫存調整/庫存同步 |
| invoice_tools | 2 | 電子發票 |
| content_tools | 7 | 部落格、文章、圖片 |
| custom_field_tools | 4 | 自訂欄位 |

## HMAC 認證流程

1. 產生 X-Date（GMT 格式）
2. 組合 signature string: `x-date: {date}\n{METHOD} {path} HTTP/1.1`
3. 若有 body: 加入 `Digest: SHA-256=base64(sha256(body))`
4. 以 secret 對 signature string 做 HMAC-SHA256
5. 設定 Authorization header

## 指令

```bash
# 載入測試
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
tools = asyncio.run(mcp.list_tools())
print(f'{len(tools)} tools registered')
"

# Mock 測試
python3 -m pytest _tests/ -v

# 連線測試（需要真實 credentials）
python3 scripts/auth/test_connection.py
```
