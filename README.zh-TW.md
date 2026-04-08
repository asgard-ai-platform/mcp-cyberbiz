# mcp-cyberbiz

[CYBERBIZ](https://www.cyberbiz.io/) 電商平台 MCP Server — 112 個查詢工具。

## 功能特色

- **112 個查詢工具**，涵蓋 11 個業務領域（訂單、顧客、商品、群組、行銷、門市、POS、倉儲、發票、內容、自訂欄位）
- **HMAC-SHA256 認證** — 安全的簽章式 API 存取
- **Swagger 2.0** — 從官方 CYBERBIZ API 規格自動生成（290 總端點，112 查詢 + 178 寫入）
- **A2A 可組合** — 每個工具 = 一個原子 API 呼叫，回傳標準 JSON

## 快速開始

### 1. 安裝依賴

```bash
pip install mcp requests pydantic
```

### 2. 設定環境變數

```bash
export CYBERBIZ_USERNAME="你的_hmac_username"
export CYBERBIZ_SECRET="你的_hmac_secret"
```

> 從 CYBERBIZ 商家後台取得認證資訊。

### 3. 執行

```bash
python3 mcp_server.py
```

### 4. 搭配 Claude / VS Code 使用

在 `.mcp.json` 加入：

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

## 認證方式

CYBERBIZ 使用 **HMAC-SHA256** 簽章認證：

1. 產生 `X-Date` header（GMT 格式）
2. 組裝簽章字串：`x-date: {date}\n{METHOD} {path} HTTP/1.1`
3. 若有 body：加入 `Digest: SHA-256=base64(sha256(body))`
4. 以 secret 進行 HMAC-SHA256 簽章
5. 設定 `Authorization: hmac username="...", algorithm="hmac-sha256", headers="...", signature="..."`

## 工具領域分佈

| 領域 | 工具數 | 說明 |
|------|--------|------|
| 訂單 | 10 | 訂單、出貨紀錄、退貨、交易記錄、電子票券、定期訂單 |
| 顧客 | 25 | 顧客資料、紅利、優惠券、VIP、自訂欄位、購物車 |
| 商品 | 16 | 商品、款式、選項、圖片、標籤、介紹 |
| 群組 | 12 | 智慧/自訂/任選/加價購/限購/單品折扣群組 |
| 行銷 | 11 | 全館活動、全館/門市優惠券、VIP 設定、紅利規則 |
| 門市 | 8 | 門市資訊、運費設定、備貨設定、店員 |
| POS | 6 | POS 商店、POS 機、POS 商品 |
| 倉儲 | 11 | 出倉/進倉/調倉/庫存調整/庫存同步 |
| 發票 | 2 | 電子發票 |
| 內容 | 7 | 部落格、文章、標籤、SEO、圖片 |
| 自訂欄位 | 4 | 自訂欄位類型與欄位 |

## API 覆蓋率

- **API 總端點**: 290（185 路徑）
- **已實作（查詢）**: 112 工具
- **未實作（寫入）**: 178 端點（POST/PUT/DELETE）
- **速率限制**: 每秒 5 個請求

## 授權

MIT
