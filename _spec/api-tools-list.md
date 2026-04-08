# CYBERBIZ API 端點盤點清單

> Swagger 2.0 | Host: api.cyberbiz.co | Auth: HMAC-SHA256
> 總路徑: 185 | 總端點: 290
> Query 工具: 112 | Write 端點: 178


## add_buy_collections (9 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/add_buy_collections` | 取得所有加價購群組 |
| ✅ Query | `GET` | `/v1/add_buy_collections/{add_buy_collection_id}` | 透過加價購群組 ID 取得該加價購群組 |
| ⬜ Write | `POST` | `/v1/add_buy_collections` | 建立加價購群組 |
| ⬜ Write | `PUT` | `/v1/add_buy_collections/{add_buy_collection_id}` | 透過加價購群組 ID 更新該加價購群組 |
| ⬜ Write | `DELETE` | `/v1/add_buy_collections/{add_buy_collection_id}` | 透過加價購群組 ID 刪除該加價購群組 |
| ⬜ Write | `POST` | `/v1/add_buy_collections/{add_buy_collection_id}/products` | 新增商品進該加價購群組 |
| ⬜ Write | `PUT` | `/v1/add_buy_collections/{add_buy_collection_id}/products/manual_order` | 排序該加價購群組中的商品 |
| ⬜ Write | `PUT` | `/v1/add_buy_collections/{add_buy_collection_id}/products/{product_id}` | 透過產品 ID 更新該加價購群組中的商品 |
| ⬜ Write | `DELETE` | `/v1/add_buy_collections/{add_buy_collection_id}/products/{product_id}` | 透過產品 ID刪除該加價購群組中的商品 |

## assets (3 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/assets/pictures` | 取得商家 CKeditor 圖庫中的所有圖片 |
| ⬜ Write | `POST` | `/v1/assets/pictures` | 上傳圖片到商家的 CKeditor 圖庫中 |
| ⬜ Write | `DELETE` | `/v1/assets/pictures/{picture_id}` | 透過圖片 ID 刪除 CKeditor 圖庫中的圖片 |

## blogs (17 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/blogs` | 取得所有部落格 |
| ✅ Query | `GET` | `/v1/blogs/{blog_id}` | 以 ID 取得部落格 |
| ✅ Query | `GET` | `/v1/blogs/{blog_id}/articles` | 取得部落格所有文章 |
| ✅ Query | `GET` | `/v1/blogs/{blog_id}/articles/{article_id}` | 以 ID 取得文章 |
| ✅ Query | `GET` | `/v1/blogs/{blog_id}/articles/{article_id}/tags` | 取得文章所有標籤 |
| ✅ Query | `GET` | `/v1/blogs/{blog_id}/seo_meta_tags` | 取得部落格 SEO 標籤 |
| ⬜ Write | `POST` | `/v1/blogs` | 建立部落格 |
| ⬜ Write | `PUT` | `/v1/blogs/{blog_id}` | 以 ID 更新部落格 |
| ⬜ Write | `DELETE` | `/v1/blogs/{blog_id}` | 以 ID 刪除部落格 |
| ⬜ Write | `POST` | `/v1/blogs/{blog_id}/articles` | 在部落格中建立文章 |
| ⬜ Write | `PUT` | `/v1/blogs/{blog_id}/articles/{article_id}` | 以 ID 更新文章 |
| ⬜ Write | `DELETE` | `/v1/blogs/{blog_id}/articles/{article_id}` | 以 ID 刪除文章 |
| ⬜ Write | `POST` | `/v1/blogs/{blog_id}/articles/{article_id}/cover_image` | 上傳文章封面圖片 |
| ⬜ Write | `DELETE` | `/v1/blogs/{blog_id}/articles/{article_id}/cover_image` | 刪除文章封面圖片 |
| ⬜ Write | `PUT` | `/v1/blogs/{blog_id}/articles/{article_id}/tags/add` | 新增標籤到文章 |
| ⬜ Write | `PUT` | `/v1/blogs/{blog_id}/articles/{article_id}/tags/remove` | 移除文章標籤 |
| ⬜ Write | `PUT` | `/v1/blogs/{blog_id}/seo_meta_tags` | 更新部落格 SEO 標籤 |

## bonus_rule (1 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/bonus_rule` | 取得商店會員紅利積點規則 |

## branch_stores (19 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/branch_stores` | 取得所有門市資訊 |
| ✅ Query | `GET` | `/v1/branch_stores/payments` | 取得門市取貨可用付款方式 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}` | 透過門市 ID 取得門市資訊 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}/prepare_delivery_config` | 透過門市 ID 取得該門市的備貨設定 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}/shipping_rates` | 透過門市 ID 取得該門市的所有門市運費設定 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}/shipping_rates/{shipping_rate_id}` | 透過門市 ID 與門市運費設定 ID 取得門市運費設定 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}/users` | 透過門市 ID 取得該門市的所有門市店員資訊 |
| ✅ Query | `GET` | `/v1/branch_stores/{branch_store_id}/users/{user_id}` | 透過門市 ID 與門市人員 ID 取得門市店員資訊 |
| ⬜ Write | `POST` | `/v1/branch_stores` | 建立門市資訊 |
| ⬜ Write | `PUT` | `/v1/branch_stores/{branch_store_id}` | 透過門市 ID 更新該門市資訊 |
| ⬜ Write | `DELETE` | `/v1/branch_stores/{branch_store_id}` | 透過門市 ID 刪除該門市資訊 |
| ⬜ Write | `PUT` | `/v1/branch_stores/{branch_store_id}/express_delivery_setting` | 開啟 / 關閉快速到貨 |
| ⬜ Write | `PUT` | `/v1/branch_stores/{branch_store_id}/prepare_delivery_config` | 透過門市 ID 更新該門市的備貨設定 |
| ⬜ Write | `POST` | `/v1/branch_stores/{branch_store_id}/shipping_rates` | 透過門市 ID 建立該門市的門市運費設定 |
| ⬜ Write | `PUT` | `/v1/branch_stores/{branch_store_id}/shipping_rates/{shipping_rate_id}` | 透過門市 ID 與門市運費設定 ID 更新門市運費設定 |
| ⬜ Write | `DELETE` | `/v1/branch_stores/{branch_store_id}/shipping_rates/{shipping_rate_id}` | 透過門市 ID 與門市運費設定 ID 刪除門市運費設定 |
| ⬜ Write | `POST` | `/v1/branch_stores/{branch_store_id}/users` | 透過門市 ID 建立該門市店員資訊 |
| ⬜ Write | `PUT` | `/v1/branch_stores/{branch_store_id}/users/{user_id}` | 透過門市 ID 與門市人員 ID 更新門市人員 |
| ⬜ Write | `DELETE` | `/v1/branch_stores/{branch_store_id}/users/{user_id}` | 透過門市 ID 與門市人員 ID 刪除門市人員 |

## custom_collections (9 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/custom_collections` | 取得所有自訂群組 |
| ✅ Query | `GET` | `/v1/custom_collections/{custom_collection_id}` | 透過自訂群組 ID 取得該自訂群組 |
| ⬜ Write | `POST` | `/v1/custom_collections` | 建立自訂群組 |
| ⬜ Write | `PUT` | `/v1/custom_collections/{custom_collection_id}` | 透過自訂群組 ID 更新該自訂群組 |
| ⬜ Write | `DELETE` | `/v1/custom_collections/{custom_collection_id}` | 透過自訂群組 ID 刪除該自訂群組 |
| ⬜ Write | `POST` | `/v1/custom_collections/{custom_collection_id}/products` | 新增商品進該自訂群組 |
| ⬜ Write | `DELETE` | `/v1/custom_collections/{custom_collection_id}/products` | 從該自訂群組中移除商品 |
| ⬜ Write | `PUT` | `/v1/custom_collections/{custom_collection_id}/products` | 更新該自訂群組中的商品 |
| ⬜ Write | `PUT` | `/v1/custom_collections/{custom_collection_id}/products/manual_order` | 排序該自訂群組中的商品 |

## custom_field_types (4 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/custom_field_types` | 取得所有自訂欄位類型 |
| ✅ Query | `GET` | `/v1/custom_field_types/{custom_field_type_id}` | 透過自訂欄位類型 ID 取得該自訂欄位類型 |
| ⬜ Write | `POST` | `/v1/custom_field_types` | 建立自訂欄位類型 |
| ⬜ Write | `DELETE` | `/v1/custom_field_types/{custom_field_type_id}` | 透過自訂欄位類型 ID 刪除該自訂欄位類型 |

## custom_fields (2 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/custom_fields` | 取得所有自訂欄位 |
| ✅ Query | `GET` | `/v1/custom_fields/{custom_field_name}` | 透過自訂欄位的 name 取得該自訂欄位 |

## customers (48 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/customers` | 取得所有顧客資料 |
| ✅ Query | `GET` | `/v1/customers/customer_groups` | 取得所有顧客群組 |
| ✅ Query | `GET` | `/v1/customers/customer_groups/check_status/{job_id}` | 取得群組內顧客資訊 |
| ✅ Query | `GET` | `/v1/customers/default_gender_options` | 取得預設顧客註冊欄位「性別」，除了男性與女性 |
| ✅ Query | `GET` | `/v1/customers/get_customer_id` | 透過顧客 Email 或手機取得顧客 ID |
| ✅ Query | `GET` | `/v1/customers/get_customer_id_by_name` | 透過顧客姓名取得顧客 ID (後綴模糊搜尋)，如 A 可以找到 Andy、amy、Allen，但無法找到 Cathy |
| ✅ Query | `GET` | `/v1/customers/tags` | 取得所有顧客標籤 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}` | 透過顧客 ID 取得該顧客資料 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/account_activation_url` | 取得顧客帳戶啟用連結 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/bonus_points` | 透過顧客 ID 取得該顧客的所有紅利 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/coupons` | 透過顧客 ID 取得該顧客的所有個人優惠券 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/coupons/{coupon_id}` | 透過顧客 ID 與優惠券 ID 取得個人優惠券 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/custom_fields` | 透過顧客 ID 取得該顧客的所有自訂欄位 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/custom_fields/{custom_field_id}` | 透過顧客 ID 與自訂欄位 ID 取得自訂欄位 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/customer_cart_items` | 透過顧客 ID 取得 EC 購物車未結帳商品 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/message_posts` | 透過顧客 ID 取得該顧客的所有客服問答 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/orders` | 透過顧客 ID 取得該顧客的所有訂單 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/other_valid_orders` | 透過顧客 ID 取得該顧客的所有其他通路有效訂單 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/other_valid_orders/{other_valid_order_id}` | 透過顧客 ID 與自訂欄位 ID 取得其他通路有效訂單 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/recent_purchases` | 透過顧客 ID 取得最近有效訂單的購買商品 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/shop_coupons` | 透過顧客 ID 取得該顧客的全館優惠券 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/shop_coupons/{coupon_id}` | 透過優惠券 ID 取得特定全館優惠券資訊 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/spending_overview` | 透過顧客 ID 取得該顧客消費概況，包含「累積有效訂單消費金額 」、「累積有效訂單數」與「累積有效訂單平均金額」 |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/uid_providers/{provider_type}` | 透過 顧客 ID 取得 LINE UID |
| ✅ Query | `GET` | `/v1/customers/{customer_id}/vip_info` | 透過 顧客 ID 取得 VIP 資料 |
| ⬜ Write | `POST` | `/v1/customers` | 建立顧客 (您已充分了解並同意，經由您匯入CYBERBIZ系統之會員資訊，為合法及有權蒐集，並已同意CYBERBIZ會員服務條款，謝謝！) |
| ⬜ Write | `POST` | `/v1/customers/customer_groups/schedule_customer_filter_worker` | 進行顧客搜尋排程，需再利用排程 ID 透過 GET /v1/customers/customer_groups/check_status/{job_id} 取得群組內的顧客資訊 |
| ⬜ Write | `PUT` | `/v1/customers/customer_groups/update_customer_group_amounts` | 更新所有顧客群組人數 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}` | 透過顧客 ID 更新該顧客資料 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/bonus_points` | 透過顧客 ID 建立該顧客的紅利 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/bonus_points/{bonus_point_id}` | 透過顧客 ID 與紅利 ID 更新紅利 |
| ⬜ Write | `DELETE` | `/v1/customers/{customer_id}/bonus_points/{bonus_point_id}` | 透過顧客 ID 與紅利 ID 刪除紅利 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/consume_bonus_points` | 透過顧客 ID 扣除顧客紅利點數 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/coupons` | 透過顧客 ID 建立該顧客的個人優惠券 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/coupons/{coupon_id}` | 透過顧客 ID 與優惠券 ID 更新個人優惠券 |
| ⬜ Write | `DELETE` | `/v1/customers/{customer_id}/coupons/{coupon_id}` | 透過顧客 ID 與優惠券 ID 刪除個人優惠券 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/custom_fields` | 透過顧客 ID 建立該顧客的自訂欄位 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/custom_fields` | 透過 JSON 格式更新或建立自訂欄位 |
| ⬜ Write | `DELETE` | `/v1/customers/{customer_id}/custom_fields` | 透過顧客 ID 與自訂欄位 ID 刪除多個自訂欄位 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/custom_fields/{custom_field_id}` | 透過顧客 ID 與自訂欄位 ID 更新自訂欄位 |
| ⬜ Write | `DELETE` | `/v1/customers/{customer_id}/custom_fields/{custom_field_id}` | 透過顧客 ID 與自訂欄位 ID 刪除自訂欄位 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/other_valid_orders` | 透過顧客 ID 建立該顧客的其他通路有效訂單(extra_infos 需開通 Plugin 才可使用) |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/other_valid_orders/{other_valid_order_id}` | 透過顧客 ID 與其他通路有效訂單 ID 更新其他通路有效訂單(extra_infos 需開通 Plugin 才可使用) |
| ⬜ Write | `DELETE` | `/v1/customers/{customer_id}/other_valid_orders/{other_valid_order_id}` | 透過顧客 ID 與其他通路有效訂單 ID 刪除其他通路有效訂單 |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/other_valid_orders/{other_valid_order_id}/invalid` | 透過顧客 ID 與其他通路有效訂單 ID 取消其他通路有效訂單 (客製項目，如欲使用，請洽開店顧問) |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/shop_coupons/{coupon_id}/decrement` | 透過顧客 ID 與優惠券 ID 核銷全館優惠券使用次數 |
| ⬜ Write | `PUT` | `/v1/customers/{customer_id}/uid_providers/{provider_type}` | 透過 顧客 ID 更新/創立 LINE UID |
| ⬜ Write | `POST` | `/v1/customers/{customer_id}/update_register_code_and_accepts_marketing` | 第三方登入更新顧客註冊人推薦碼與是否接受行銷狀態 |

## discounts (6 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/discounts` | 取得所有全館活動 |
| ✅ Query | `GET` | `/v1/discounts/{discount_id}` | 透過全館活動 ID 取得該全館活動 |
| ⬜ Write | `POST` | `/v1/discounts` | 建立全館活動 |
| ⬜ Write | `PUT` | `/v1/discounts/register_coupon_rule` | 設定會員註冊贈送優惠券 |
| ⬜ Write | `PUT` | `/v1/discounts/{discount_id}` | 透過全館活動 ID 更新該全館活動 |
| ⬜ Write | `DELETE` | `/v1/discounts/{discount_id}` | 透過全館活動 ID 刪除該全館活動 |

## einvoices (3 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/einvoices/get_einvoice` | 透過電子發票號碼取得該電子發票資料 |
| ✅ Query | `GET` | `/v1/einvoices/{einvoice_id}` | 透過電子發票 ID 取得該電子發票資料 |
| ⬜ Write | `PUT` | `/v1/einvoices/{order_id}` | 透過訂單 ID 更新該電子發票資料 (客製項目，如欲使用，請洽開店顧問) |

## inventory_sync_groups (7 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/inventory_sync_groups` | 取得所有庫存同步群組 |
| ✅ Query | `GET` | `/v1/inventory_sync_groups/{inventory_sync_group_id}` | 透過庫存同步群組 ID 取得該庫存同步群組 |
| ⬜ Write | `POST` | `/v1/inventory_sync_groups` | 建立庫存同步群組 |
| ⬜ Write | `PUT` | `/v1/inventory_sync_groups/{inventory_sync_group_id}` | 透過庫存同步群組 ID 更新該庫存同步群組 |
| ⬜ Write | `DELETE` | `/v1/inventory_sync_groups/{inventory_sync_group_id}` | 透過庫存同步群組 ID 刪除該庫存同步群組 |
| ⬜ Write | `POST` | `/v1/inventory_sync_groups/{inventory_sync_group_id}/variants` | 新增款式進該庫存同步群組 |
| ⬜ Write | `DELETE` | `/v1/inventory_sync_groups/{inventory_sync_group_id}/variants` | 從該庫存同步群組中移除款式 |

## limit_collections (9 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/limit_collections` | 取得所有限購群組 |
| ✅ Query | `GET` | `/v1/limit_collections/{limit_collection_id}` | 透過限購群組 ID 取得該限購群組 |
| ⬜ Write | `POST` | `/v1/limit_collections` | 建立商品限購群組 |
| ⬜ Write | `PUT` | `/v1/limit_collections/{limit_collection_id}` | 透過自訂群組 ID 更新該自訂群組 |
| ⬜ Write | `DELETE` | `/v1/limit_collections/{limit_collection_id}` | 透過限購群組 ID 移除該限購群組 |
| ⬜ Write | `POST` | `/v1/limit_collections/{limit_collection_id}/products` | 新增商品進該限購群組 |
| ⬜ Write | `DELETE` | `/v1/limit_collections/{limit_collection_id}/products` | 從該限購群組中移除商品 |
| ⬜ Write | `PUT` | `/v1/limit_collections/{limit_collection_id}/products` | 更新該限購群組中的商品 |
| ⬜ Write | `PUT` | `/v1/limit_collections/{limit_collection_id}/products/manual_order` | 排序該限購群組中的商品 |

## offline_einvoices (1 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ⬜ Write | `POST` | `/v1/offline_einvoices` | 顧客建立線下發票累積紅利 |

## order_etickets (2 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/order_etickets` | 搜尋票券訂單 |
| ⬜ Write | `POST` | `/v1/order_etickets/submit_redeem` | 核銷票券訂單 |

## orders (29 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/orders` | 取得所有訂單資料 |
| ✅ Query | `GET` | `/v1/orders/get_order_id` | 透過訂單編號取得訂單 ID |
| ✅ Query | `GET` | `/v1/orders/{order_id}` | 透過訂單 ID 取得該訂單資料 |
| ✅ Query | `GET` | `/v1/orders/{order_id}/fulfillments` | 透過訂單 ID 取得該訂單的所有出貨紀錄 |
| ✅ Query | `GET` | `/v1/orders/{order_id}/fulfillments/{fulfillment_id}` | 透過訂單 ID 與出貨紀錄 ID 取得出貨紀錄資料 |
| ✅ Query | `GET` | `/v1/orders/{order_id}/returns` | 透過訂單 ID 取得所有退貨紀錄資訊 |
| ✅ Query | `GET` | `/v1/orders/{order_id}/transactions` | 透過訂單 ID 取得該訂單的所有付款紀錄 |
| ⬜ Write | `POST` | `/v1/orders/fulfillment_infos` | 透過出貨紀錄 ID 取得托運單資料 (限超商託運單使用) |
| ⬜ Write | `POST` | `/v1/orders/fulfillments/support_shipping` | 透過多個訂單 ID 建立輸入訂單的自動出貨 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}` | 透過訂單 ID 更改訂單 (目前僅開放修改訂單備註) |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/cancelled` | 透過訂單 ID 取消該訂單 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/change_to_custom_shipping` | 透過訂單 ID 將該快速到貨訂單配送方式修改為自訂出貨 (客製項目，如需使用請洽開店顧問) |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/arrived` | 透過訂單 ID 將該門市取貨訂單之配送狀態修改為已到店 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/custom_shipping` | 透過訂單 ID 建立該訂單的手動出貨 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/cvs_shipping` | 透過訂單 ID 建立該訂單的超商出貨 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/expired` | 透過訂單 ID 將該門市取貨訂單之配送狀態修改為逾期取貨 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/express_delivery_shipping` | 透過訂單 ID 建立該門市訂單的快速到貨出貨 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/partial_cvs_shipping` | 透過訂單 ID 與配送資訊建立該訂單的超商部分出貨（限定萊爾富訂單使用，此為客製功能） |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/partial_cvs_shipping/conclude` | 透過訂單 ID 結束該訂單的超商部分出貨（限定萊爾富訂單使用，此為客製功能） |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/received` | 透過訂單 ID 將該門市取貨訂單之配送狀態修改為已收貨 (包含將自訂物流訂單之配送狀態修改為已收貨) |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/fulfillments/support_shipping` | 透過訂單 ID 建立該訂單的自動出貨 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/manual_return` | 透過訂單 ID 手動修改該訂單的退貨狀態 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/preparing` | 透過訂單 ID 將該訂單配送狀態更改為準備出貨 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/tags` | 透過訂單 ID 更新訂單標籤 |
| ⬜ Write | `POST` | `/v1/orders/{order_id}/transactions` | 透過訂單 ID 建立該訂單的付款紀錄 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/unshipped` | 透過訂單 ID 將該訂單配送狀態更改為未出貨 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/update_financial_status` | 透過訂單 ID 更改該訂單付款狀態 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/update_status` | 透過訂單 ID 更改該訂單狀態 |
| ⬜ Write | `PUT` | `/v1/orders/{order_id}/update_warehouse_note` | 透過訂單 ID 更改訂單物流訊息 |

## periodic_orders (3 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/periodic_orders` | 取得所有母訂單資訊 |
| ✅ Query | `GET` | `/v1/periodic_orders/{periodic_order_id}/preorders/established` | 取得所有已成立訂單的子訂單資訊 |
| ⬜ Write | `PUT` | `/v1/periodic_orders/{periodic_order_id}` | 更新指定母訂單資訊 (需額外付費，若要使用請洽開店顧問或客服人員) |

## pos_shop_coupons (5 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/pos_shop_coupons` | 取得所有門市優惠券 |
| ✅ Query | `GET` | `/v1/pos_shop_coupons/{coupon_id}` | 透過門市優惠券 ID 取得該門市優惠券 |
| ⬜ Write | `POST` | `/v1/pos_shop_coupons` | 建立門市優惠券 |
| ⬜ Write | `PUT` | `/v1/pos_shop_coupons/{coupon_id}` | 透過門市優惠券 ID 更新該門市優惠券 |
| ⬜ Write | `DELETE` | `/v1/pos_shop_coupons/{coupon_id}` | 透過門市優惠券 ID 刪除該門市優惠券 |

## pos_shops (8 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/pos_shops` | 取得所有 POS 商店資訊 |
| ✅ Query | `GET` | `/v1/pos_shops/{pos_shop_id}` | 透過 POS 商店 ID 取得該 POS 商店資訊 |
| ✅ Query | `GET` | `/v1/pos_shops/{pos_shop_id}/poses` | 透過 POS 商店 ID 取得該 POS 商店的所有商品 |
| ✅ Query | `GET` | `/v1/pos_shops/{pos_shop_id}/poses/{pos_id}` | 透過 POS 商店 ID 與 POS 機 ID 取得 POS 機資訊 |
| ✅ Query | `GET` | `/v1/pos_shops/{pos_shop_id}/product_variants` | 透過 POS 商店 ID 取得該 POS 商店的所有商品款式 |
| ✅ Query | `GET` | `/v1/pos_shops/{pos_shop_id}/products` | 透過 POS 商店 ID 取得該 POS 商店的所有商品 |
| ⬜ Write | `PUT` | `/v1/pos_shops/{pos_shop_id}` | 透過 POS 商店 ID 更新該 POS 商店資訊 |
| ⬜ Write | `PUT` | `/v1/pos_shops/{pos_shop_id}/poses/{pos_id}` | 透過 POS 商店 ID 與 POS 機 ID 更新 POS 機資訊 |

## products (36 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/products` | 取得所有商品資料 |
| ✅ Query | `GET` | `/v1/products/bind_shippings` | 取得目前所有可綁定的物流 |
| ✅ Query | `GET` | `/v1/products/get_product_description_setting_names` | 取得所有商品介紹支援的類型 |
| ✅ Query | `GET` | `/v1/products/search` | 透過搜尋取得商品資料(q 跟 vendor 至少選一項填寫) |
| ✅ Query | `GET` | `/v1/products/search/collection` | 透過群組名稱取得商品資料 |
| ✅ Query | `GET` | `/v1/products/sku/{product_sku}/product_variants` | 透過商品 SKU 取得該商品所有商品款式資料 |
| ✅ Query | `GET` | `/v1/products/{product_id}` | 透過商品 ID 取得該商品資料 |
| ✅ Query | `GET` | `/v1/products/{product_id}/bind_shippings` | 取得特定商品的所有綁定物流 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_descriptions` | 透過商品 ID 取得該商品所有商品介紹 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_descriptions/{product_description_id}` | 透過商品 ID 與商品介紹 ID 取得該商品介紹 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_options` | 透過商品 ID 取得該商品所有商品選項 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_options/{product_option_id}` | 透過商品 ID 與商品選項 ID 取得該商品選項 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_photos` | 透過商品 ID 取得該商品的所有圖片 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_tags` | 透過商品 ID 取得該商品所有商品標籤 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_variants` | 透過商品 ID 取得該商品所有商品款式資料 |
| ✅ Query | `GET` | `/v1/products/{product_id}/product_variants/{product_variant_id}` | 透過商品 ID 與商品款式 ID 取得該商品款式資料 |
| ⬜ Write | `POST` | `/v1/products` | 新增商品 |
| ⬜ Write | `POST` | `/v1/products/batch_create_product_photo` | 透過 SKU / QC 大量新增商品圖片 |
| ⬜ Write | `DELETE` | `/v1/products/batch_delete_product_photo` | 透過 SKU / QC 大量刪除商品圖片 |
| ⬜ Write | `POST` | `/v1/products/pos_shop_batch` | 透過 POS 商店 ID 大量新增商品 (POS 專屬 API) |
| ⬜ Write | `PUT` | `/v1/products/{product_id}` | 透過商品 ID 更新商品資料 |
| ⬜ Write | `DELETE` | `/v1/products/{product_id}` | 透過商品 ID 刪除該商品資料 |
| ⬜ Write | `POST` | `/v1/products/{product_id}/bind_shippings` | 更新特定商品的綁定物流 |
| ⬜ Write | `POST` | `/v1/products/{product_id}/product_descriptions` | 透過商品 ID 建立該商品的商品介紹 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/product_descriptions/{product_description_id}` | 透過商品 ID 與商品介紹 ID 更新該商品介紹 |
| ⬜ Write | `POST` | `/v1/products/{product_id}/product_options` | 透過商品 ID 建立該商品的商品選項 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/product_options/{product_option_id}` | 透過商品 ID 與商品選項 ID 更新該商品選項 |
| ⬜ Write | `DELETE` | `/v1/products/{product_id}/product_options/{product_option_id}` | 透過商品 ID 與商品選項 ID 刪除該商品選項 |
| ⬜ Write | `POST` | `/v1/products/{product_id}/product_photos` | 透過商品 ID 上傳該商品的圖片 |
| ⬜ Write | `DELETE` | `/v1/products/{product_id}/product_photos/{product_photo_id}` | 透過商品 ID 與商品圖片 ID 刪除該商品的圖片 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/product_tags/add` | 透過商品 ID 複數建立該商品的商品標籤 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/product_tags/remove` | 透過商品 ID 複數刪除該商品的商品標籤 |
| ⬜ Write | `POST` | `/v1/products/{product_id}/product_variants` | 透過商品 ID 建立該商品的商品款式資料 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/product_variants/{product_variant_id}` | 透過商品 ID 與商品款式 ID 更新該商品款式資料 |
| ⬜ Write | `DELETE` | `/v1/products/{product_id}/product_variants/{product_variant_id}` | 透過商品 ID 與商品款式 ID 刪除該商品款式資料 |
| ⬜ Write | `PUT` | `/v1/products/{product_id}/seo_meta_tags` | 透過商品 ID 更新商品 SEO 資料 |

## shop_coupons (5 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/shop_coupons` | 取得所有全館優惠券 |
| ✅ Query | `GET` | `/v1/shop_coupons/{coupon_id}` | 透過全館優惠券 ID 取得該全館優惠券 |
| ⬜ Write | `POST` | `/v1/shop_coupons` | 建立全館優惠券 |
| ⬜ Write | `PUT` | `/v1/shop_coupons/{coupon_id}` | 透過全館優惠券 ID 更新該全館優惠券 |
| ⬜ Write | `DELETE` | `/v1/shop_coupons/{coupon_id}` | 透過全館優惠券 ID 刪除該全館優惠券 |

## smart_collections (8 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/smart_collections` | 取得所有智慧群組 |
| ✅ Query | `GET` | `/v1/smart_collections/{smart_collection_id}` | 透過智慧群組 ID 取得該智慧群組 |
| ⬜ Write | `POST` | `/v1/smart_collections` | 建立智慧群組 |
| ⬜ Write | `PUT` | `/v1/smart_collections/{smart_collection_id}` | 透過智慧群組 ID 更新該智慧群組 |
| ⬜ Write | `DELETE` | `/v1/smart_collections/{smart_collection_id}` | 透過智慧群組 ID 刪除該智慧群組 |
| ⬜ Write | `POST` | `/v1/smart_collections/{smart_collection_id}/rules` | 建立智慧群組規則 |
| ⬜ Write | `PUT` | `/v1/smart_collections/{smart_collection_id}/rules/{smart_collection_rule_id}` | 透過智慧群組規則 ID 更新該智慧群組規則 |
| ⬜ Write | `DELETE` | `/v1/smart_collections/{smart_collection_id}/rules/{smart_collection_rule_id}` | 透過智慧群組規則 ID 刪除該智慧群組規則 |

## special_collections (10 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/special_collections` | 取得所有任選折扣群組 |
| ✅ Query | `GET` | `/v1/special_collections/{special_collection_id}` | 透過任選折扣群組 ID 取得該任選折扣群組 |
| ⬜ Write | `POST` | `/v1/special_collections` | 建立任選折扣群組 |
| ⬜ Write | `PUT` | `/v1/special_collections/{special_collection_id}` | 透過任選折扣群組 ID 更新該任選折扣群組 |
| ⬜ Write | `DELETE` | `/v1/special_collections/{special_collection_id}` | 透過任選折扣群組 ID 刪除該任選折扣群組 |
| ⬜ Write | `POST` | `/v1/special_collections/{special_collection_id}/products` | 新增商品進任選折扣群組 |
| ⬜ Write | `DELETE` | `/v1/special_collections/{special_collection_id}/products` | 從任選折扣群組中移除商品 |
| ⬜ Write | `POST` | `/v1/special_collections/{special_collection_id}/rules` | 建立任選折扣群組規則 |
| ⬜ Write | `PUT` | `/v1/special_collections/{special_collection_id}/rules/{special_collection_rule_id}` | 透過任選折扣群組規則 ID 更新該任選折扣群組規則 |
| ⬜ Write | `DELETE` | `/v1/special_collections/{special_collection_id}/rules/{special_collection_rule_id}` | 透過任選折扣群組規則 ID 刪除該任選折扣群組規則 |

## stock_adjustments (4 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/stock_adjustments` | 取得所有庫存調整紀錄 |
| ✅ Query | `GET` | `/v1/stock_adjustments/items` | 查看庫存調整項目列表 |
| ✅ Query | `GET` | `/v1/stock_adjustments/{adjustment_id}` | 透過庫存調整紀錄 ID 取得該庫存調整紀錄 |
| ⬜ Write | `POST` | `/v1/stock_adjustments` | 建立庫存調整紀錄 |

## stock_invoices (5 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/stock_invoices` | 取得所有出倉單 |
| ✅ Query | `GET` | `/v1/stock_invoices/{invoice_id}` | 透過出倉單 ID 取得該出倉單 |
| ⬜ Write | `POST` | `/v1/stock_invoices` | 建立出倉單 |
| ⬜ Write | `GET` | `/v1/stock_invoices/{invoice_id}/cancel` | 取消第三方出倉單 |
| ⬜ Write | `GET` | `/v1/stock_invoices/{invoice_id}/confirm` | 確認第三方出倉單 |

## stock_receipts (8 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/stock_receipts` | 取得所有進倉單 |
| ✅ Query | `GET` | `/v1/stock_receipts/{receipt_id}` | 透過進倉單 ID 取得該進倉單 |
| ⬜ Write | `POST` | `/v1/stock_receipts` | 建立進倉單 |
| ⬜ Write | `GET` | `/v1/stock_receipts/{receipt_id}/approve` | 同意進倉 |
| ⬜ Write | `GET` | `/v1/stock_receipts/{receipt_id}/arrival` | 貨物送達 |
| ⬜ Write | `GET` | `/v1/stock_receipts/{receipt_id}/cancel` | 取消進倉 |
| ⬜ Write | `POST` | `/v1/stock_receipts/{receipt_id}/check` | 進倉盤點 |
| ⬜ Write | `GET` | `/v1/stock_receipts/{receipt_id}/reject` | 拒絕進倉 |

## stock_requisitions (5 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/stock_requisitions` | 取得所有調倉單 |
| ✅ Query | `GET` | `/v1/stock_requisitions/{requisition_id}` | 透過調倉單 ID 取得該調倉單 |
| ⬜ Write | `POST` | `/v1/stock_requisitions` | 建立調倉單 |
| ⬜ Write | `GET` | `/v1/stock_requisitions/{requisition_id}/approve` | 同意調倉 |
| ⬜ Write | `GET` | `/v1/stock_requisitions/{requisition_id}/reject` | 拒絕調倉 |

## variant_discount_collections (8 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/variant_discount_collections` | 取得所有該商店的單品折扣群組 |
| ✅ Query | `GET` | `/v1/variant_discount_collections/{variant_discount_collection_id}` | 透過 ID 取得單品折扣群組 |
| ⬜ Write | `POST` | `/v1/variant_discount_collections` | 建立單品折扣群組 |
| ⬜ Write | `DELETE` | `/v1/variant_discount_collections/{variant_discount_collection_id}` | 透過 ID 刪除單品折扣群組 |
| ⬜ Write | `PUT` | `/v1/variant_discount_collections/{variant_discount_collection_id}` | 更新單品折扣群組 |
| ⬜ Write | `POST` | `/v1/variant_discount_collections/{variant_discount_collection_id}/variants` | 新增商品款式進單品折扣群組 |
| ⬜ Write | `DELETE` | `/v1/variant_discount_collections/{variant_discount_collection_id}/variants` | 移除單品折扣群組中的商品款式 |
| ⬜ Write | `PUT` | `/v1/variant_discount_collections/{variant_discount_collection_id}/variants` | 更新單品折扣群組中的商品款式 |

## vip_collections (7 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/vip_collections` | 取得所有 Vip 設定 |
| ✅ Query | `GET` | `/v1/vip_collections/{vip_collection_id}` | 透過 Vip 設定 ID 取得該 Vip 設定 |
| ⬜ Write | `POST` | `/v1/vip_collections` | 建立 Vip 設定 |
| ⬜ Write | `PUT` | `/v1/vip_collections/{vip_collection_id}` | 透過 Vip 設定 ID 更新該 Vip 設定 |
| ⬜ Write | `DELETE` | `/v1/vip_collections/{vip_collection_id}` | 透過 Vip 設定 ID 刪除該 Vip 設定 |
| ⬜ Write | `PUT` | `/v1/vip_collections/{vip_collection_id}/update_promotion` | 透過 Vip 設定 ID 新增／更新 Vip 優惠 |
| ⬜ Write | `PUT` | `/v1/vip_collections/{vip_collection_id}/update_rule` | 透過 Vip 設定 ID 新增／更新 Vip 條件 |

## vip_groups (9 endpoints)

| 類型 | Method | Path | 說明 |
|------|--------|------|------|
| ✅ Query | `GET` | `/v1/vip_groups` | 取得所有 Vip 設定 |
| ✅ Query | `GET` | `/v1/vip_groups/{vip_group_id}` | 用 ID 取得 VIP 設定 |
| ⬜ Write | `POST` | `/v1/vip_groups` | 建立編輯中版本的 VIP 群組 |
| ⬜ Write | `POST` | `/v1/vip_groups/apply_draft` | 套用 VIP 編輯中版本 |
| ⬜ Write | `POST` | `/v1/vip_groups/cancel_draft` | 取消套用 VIP 編輯中版本 |
| ⬜ Write | `DELETE` | `/v1/vip_groups/{vip_group_id}` | 用 ID 刪除 VIP 群組　(僅可刪除編輯中版本的 VIP 群組) |
| ⬜ Write | `POST` | `/v1/vip_groups/{vip_group_id}/vip_group_levels` | 建立 VIP 層級 (至編輯中版本的 VIP 群組下） |
| ⬜ Write | `DELETE` | `/v1/vip_groups/{vip_group_id}/vip_group_levels/{vip_group_level_id}` | 用 ID 刪除 VIP 階層　(僅可刪除編輯中版本的 VIP 階層) |
| ⬜ Write | `PUT` | `/v1/vip_groups/{vip_group_id}/vip_group_levels/{vip_group_level_id}` | 更新 VIP 層級 |