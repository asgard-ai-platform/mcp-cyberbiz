# MCP CYBERBIZ

[![PyPI version](https://img.shields.io/pypi/v/mcp-cyberbiz)](https://pypi.org/project/mcp-cyberbiz/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-cyberbiz)](https://pypi.org/project/mcp-cyberbiz/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-cyberbiz)](https://github.com/asgard-ai-platform/mcp-cyberbiz/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-cyberbiz)](https://github.com/asgard-ai-platform/mcp-cyberbiz/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-cyberbiz)](https://github.com/asgard-ai-platform/mcp-cyberbiz/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[English](README.md)

開源的 [MCP（Model Context Protocol）](https://modelcontextprotocol.io/) 伺服器，將 [CYBERBIZ](https://www.cyberbiz.io/) 電商平台 API 包裝成 112 個可供 AI 呼叫的查詢工具。

專為 [Claude Code](https://claude.ai/code)、Claude Desktop 與任何相容 MCP 的 AI 用戶端打造，讓 AI 代理以自然語言查詢 CYBERBIZ 商店的訂單、顧客、商品、行銷活動、倉儲等資料。

## 功能特色

- **112 個查詢工具**，涵蓋 11 個業務領域（訂單、顧客、商品、群組、行銷、門市、POS、倉儲、發票、內容、自訂欄位）
- **MCP 伺服器**（stdio）— 接上 Claude Code 或 Claude Desktop 即可立刻開始提問
- **HMAC-SHA256 認證** — 安全的簽章式 API 存取
- **Swagger 2.0** — 從官方 CYBERBIZ API 規格自動生成（290 總端點，112 查詢 + 178 寫入）
- **A2A 可組合** — 每個工具 = 一個原子 API 呼叫，回傳標準 JSON

## 快速開始

### 安裝

```bash
pip install mcp-cyberbiz
```

或使用 uvx（免安裝）：

```bash
uvx mcp-cyberbiz
```

設定 CYBERBIZ HMAC 認證資訊（從 CYBERBIZ 商家後台取得）：

```bash
export CYBERBIZ_USERNAME=your_hmac_username
export CYBERBIZ_SECRET=your_hmac_secret
```

### 搭配 Claude Code 使用

透過 Claude CLI 加入伺服器，並以環境變數傳入認證資訊：

```bash
claude mcp add --transport stdio cyberbiz -e CYBERBIZ_USERNAME=your_hmac_username -e CYBERBIZ_SECRET=your_hmac_secret -- uvx mcp-cyberbiz
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "cyberbiz": {
      "command": "uvx",
      "args": ["mcp-cyberbiz"],
      "env": {
        "CYBERBIZ_USERNAME": "your_hmac_username",
        "CYBERBIZ_SECRET": "your_hmac_secret"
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

環境變數：`CYBERBIZ_USERNAME` 與 `CYBERBIZ_SECRET` 為必填；`CYBERBIZ_BASE_URL` 可選，用於覆寫 API 基底網址（預設為正式環境）。

## 工具（112）

所有工具皆為唯讀查詢。

### 訂單（10）

| 工具 | 說明 |
|------|------|
| `get_order_etickets` | 搜尋票券訂單 |
| `get_orders` | 取得所有訂單資料 |
| `get_orders_get_order_id` | 透過訂單編號取得訂單 ID |
| `get_orders_detail` | 透過訂單 ID 取得該訂單資料 |
| `get_orders_fulfillments` | 透過訂單 ID 取得該訂單的所有出貨紀錄 |
| `get_orders_fulfillments_detail` | 透過訂單 ID 與出貨紀錄 ID 取得出貨紀錄資料 |
| `get_orders_returns` | 透過訂單 ID 取得所有退貨紀錄資訊 |
| `get_orders_transactions` | 透過訂單 ID 取得該訂單的所有付款紀錄 |
| `get_periodic_orders` | 取得所有母訂單資訊 |
| `get_periodic_orders_preorders_established` | 取得所有已成立訂單的子訂單資訊 |

### 顧客（25）

| 工具 | 說明 |
|------|------|
| `get_customers` | 取得所有顧客資料 |
| `get_customers_customer_groups` | 取得所有顧客群組 |
| `get_customers_customer_groups_check_status` | 取得群組內顧客資訊 |
| `get_customers_default_gender_options` | 取得預設顧客註冊欄位「性別」，除了男性與女性 |
| `get_customers_get_customer_id` | 透過顧客 Email 或手機取得顧客 ID |
| `get_customers_get_customer_id_by_name` | 透過顧客姓名取得顧客 ID (後綴模糊搜尋)，如 A 可以找到 Andy、amy、Allen，但無法找到 Cathy |
| `get_customers_tags` | 取得所有顧客標籤 |
| `get_customers_detail` | 透過顧客 ID 取得該顧客資料 |
| `get_customers_account_activation_url` | 取得顧客帳戶啟用連結 |
| `get_customers_bonus_points` | 透過顧客 ID 取得該顧客的所有紅利 |
| `get_customers_coupons` | 透過顧客 ID 取得該顧客的所有個人優惠券 |
| `get_customers_coupons_detail` | 透過顧客 ID 與優惠券 ID 取得個人優惠券 |
| `get_customers_custom_fields` | 透過顧客 ID 取得該顧客的所有自訂欄位 |
| `get_customers_custom_fields_detail` | 透過顧客 ID 與自訂欄位 ID 取得自訂欄位 |
| `get_customers_customer_cart_items` | 透過顧客 ID 取得 EC 購物車未結帳商品 |
| `get_customers_message_posts` | 透過顧客 ID 取得該顧客的所有客服問答 |
| `get_customers_orders` | 透過顧客 ID 取得該顧客的所有訂單 |
| `get_customers_other_valid_orders` | 透過顧客 ID 取得該顧客的所有其他通路有效訂單 |
| `get_customers_other_valid_orders_detail` | 透過顧客 ID 與自訂欄位 ID 取得其他通路有效訂單 |
| `get_customers_recent_purchases` | 透過顧客 ID 取得最近有效訂單的購買商品 |
| `get_customers_shop_coupons` | 透過顧客 ID 取得該顧客的全館優惠券 |
| `get_customers_shop_coupons_detail` | 透過優惠券 ID 取得特定全館優惠券資訊 |
| `get_customers_spending_overview` | 透過顧客 ID 取得該顧客消費概況，包含「累積有效訂單消費金額 」、「累積有效訂單數」與「累積有效訂單平均金額」 |
| `get_customers_uid_providers` | 透過 顧客 ID 取得 LINE UID |
| `get_customers_vip_info` | 透過 顧客 ID 取得 VIP 資料 |

### 商品（16）

| 工具 | 說明 |
|------|------|
| `get_products` | 取得所有商品資料 |
| `get_products_bind_shippings` | 取得目前所有可綁定的物流 |
| `get_products_get_product_description_setting_names` | 取得所有商品介紹支援的類型 |
| `get_products_search` | 透過搜尋取得商品資料(q 跟 vendor 至少選一項填寫) |
| `get_products_search_collection` | 透過群組名稱取得商品資料 |
| `get_products_sku_product_variants` | 透過商品 SKU 取得該商品所有商品款式資料 |
| `get_products_detail` | 透過商品 ID 取得該商品資料 |
| `get_products_bind_shippings_detail` | 取得特定商品的所有綁定物流 |
| `get_products_product_descriptions` | 透過商品 ID 取得該商品所有商品介紹 |
| `get_products_product_descriptions_detail` | 透過商品 ID 與商品介紹 ID 取得該商品介紹 |
| `get_products_product_options` | 透過商品 ID 取得該商品所有商品選項 |
| `get_products_product_options_detail` | 透過商品 ID 與商品選項 ID 取得該商品選項 |
| `get_products_product_photos` | 透過商品 ID 取得該商品的所有圖片 |
| `get_products_product_tags` | 透過商品 ID 取得該商品所有商品標籤 |
| `get_products_product_variants` | 透過商品 ID 取得該商品所有商品款式資料 |
| `get_products_product_variants_detail` | 透過商品 ID 與商品款式 ID 取得該商品款式資料 |

### 群組（12）

| 工具 | 說明 |
|------|------|
| `get_add_buy_collections` | 取得所有加價購群組 |
| `get_add_buy_collections_detail` | 透過加價購群組 ID 取得該加價購群組 |
| `get_custom_collections` | 取得所有自訂群組 |
| `get_custom_collections_detail` | 透過自訂群組 ID 取得該自訂群組 |
| `get_limit_collections` | 取得所有限購群組 |
| `get_limit_collections_detail` | 透過限購群組 ID 取得該限購群組 |
| `get_smart_collections` | 取得所有智慧群組 |
| `get_smart_collections_detail` | 透過智慧群組 ID 取得該智慧群組 |
| `get_special_collections` | 取得所有任選折扣群組 |
| `get_special_collections_detail` | 透過任選折扣群組 ID 取得該任選折扣群組 |
| `get_variant_discount_collections` | 取得所有該商店的單品折扣群組 |
| `get_variant_discount_collections_detail` | 透過 ID 取得單品折扣群組 |

### 行銷（11）

| 工具 | 說明 |
|------|------|
| `get_bonus_rule` | 取得商店會員紅利積點規則 |
| `get_discounts` | 取得所有全館活動 |
| `get_discounts_detail` | 透過全館活動 ID 取得該全館活動 |
| `get_pos_shop_coupons` | 取得所有門市優惠券 |
| `get_pos_shop_coupons_detail` | 透過門市優惠券 ID 取得該門市優惠券 |
| `get_shop_coupons` | 取得所有全館優惠券 |
| `get_shop_coupons_detail` | 透過全館優惠券 ID 取得該全館優惠券 |
| `get_vip_collections` | 取得所有 Vip 設定 |
| `get_vip_collections_detail` | 透過 Vip 設定 ID 取得該 Vip 設定 |
| `get_vip_groups` | 取得所有 Vip 設定 |
| `get_vip_groups_detail` | 用 ID 取得 VIP 設定 |

### 門市（8）

| 工具 | 說明 |
|------|------|
| `get_branch_stores` | 取得所有門市資訊 |
| `get_branch_stores_payments` | 取得門市取貨可用付款方式 |
| `get_branch_stores_detail` | 透過門市 ID 取得門市資訊 |
| `get_branch_stores_prepare_delivery_config` | 透過門市 ID 取得該門市的備貨設定 |
| `get_branch_stores_shipping_rates` | 透過門市 ID 取得該門市的所有門市運費設定 |
| `get_branch_stores_shipping_rates_detail` | 透過門市 ID 與門市運費設定 ID 取得門市運費設定 |
| `get_branch_stores_users` | 透過門市 ID 取得該門市的所有門市店員資訊 |
| `get_branch_stores_users_detail` | 透過門市 ID 與門市人員 ID 取得門市店員資訊 |

### POS（6）

| 工具 | 說明 |
|------|------|
| `get_pos_shops` | 取得所有 POS 商店資訊 |
| `get_pos_shops_detail` | 透過 POS 商店 ID 取得該 POS 商店資訊 |
| `get_pos_shops_poses` | 透過 POS 商店 ID 取得該 POS 商店的所有商品 |
| `get_pos_shops_poses_detail` | 透過 POS 商店 ID 與 POS 機 ID 取得 POS 機資訊 |
| `get_pos_shops_product_variants` | 透過 POS 商店 ID 取得該 POS 商店的所有商品款式 |
| `get_pos_shops_products` | 透過 POS 商店 ID 取得該 POS 商店的所有商品 |

### 倉儲（11）

| 工具 | 說明 |
|------|------|
| `get_inventory_sync_groups` | 取得所有庫存同步群組 |
| `get_inventory_sync_groups_detail` | 透過庫存同步群組 ID 取得該庫存同步群組 |
| `get_stock_adjustments` | 取得所有庫存調整紀錄 |
| `get_stock_adjustments_items` | 查看庫存調整項目列表 |
| `get_stock_adjustments_detail` | 透過庫存調整紀錄 ID 取得該庫存調整紀錄 |
| `get_stock_invoices` | 取得所有出倉單 |
| `get_stock_invoices_detail` | 透過出倉單 ID 取得該出倉單 |
| `get_stock_receipts` | 取得所有進倉單 |
| `get_stock_receipts_detail` | 透過進倉單 ID 取得該進倉單 |
| `get_stock_requisitions` | 取得所有調倉單 |
| `get_stock_requisitions_detail` | 透過調倉單 ID 取得該調倉單 |

### 發票（2）

| 工具 | 說明 |
|------|------|
| `get_einvoices_get_einvoice` | 透過電子發票號碼取得該電子發票資料 |
| `get_einvoices` | 透過電子發票 ID 取得該電子發票資料 |

### 內容（7）

| 工具 | 說明 |
|------|------|
| `get_assets_pictures` | 取得商家 CKeditor 圖庫中的所有圖片 |
| `get_blogs` | 取得所有部落格 |
| `get_blogs_detail` | 以 ID 取得部落格 |
| `get_blogs_articles` | 取得部落格所有文章 |
| `get_blogs_articles_detail` | 以 ID 取得文章 |
| `get_blogs_articles_tags` | 取得文章所有標籤 |
| `get_blogs_seo_meta_tags` | 取得部落格 SEO 標籤 |

### 自訂欄位（4）

| 工具 | 說明 |
|------|------|
| `get_custom_field_types` | 取得所有自訂欄位類型 |
| `get_custom_field_types_detail` | 透過自訂欄位類型 ID 取得該自訂欄位類型 |
| `get_custom_fields` | 取得所有自訂欄位 |
| `get_custom_fields_detail` | 透過自訂欄位的 name 取得該自訂欄位 |

## API 覆蓋率

- **API 總端點**: 290（185 路徑）
- **已實作（查詢）**: 112 工具
- **未實作（寫入）**: 178 端點（POST/PUT/DELETE）
- **速率限制**: 每秒 5 個請求

## 開發

```bash
git clone https://github.com/asgard-ai-platform/mcp-cyberbiz.git
cd mcp-cyberbiz
pip install -e .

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

# Test real connection
python3 scripts/auth/test_connection.py
```

完整英文說明請見 [README.md](README.md)。

## 授權

MIT
