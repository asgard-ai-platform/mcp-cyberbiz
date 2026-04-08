"""CYBERBIZ API 設定 — HMAC-SHA256 認證"""
import os
import hashlib
import hmac
import base64
from email.utils import formatdate

# ============================================================
# Auth: HMAC-SHA256
# ============================================================
CYBERBIZ_USERNAME = os.environ.get("CYBERBIZ_USERNAME", "")
CYBERBIZ_SECRET = os.environ.get("CYBERBIZ_SECRET", "")
BASE_URL = os.environ.get("CYBERBIZ_BASE_URL", "https://api.cyberbiz.co")

# ============================================================
# API 端點 — Query Tools
# ============================================================
ENDPOINTS = {
    # --- add_buy_collections ---
    "add_buy_collections": "/v1/add_buy_collections",
    "add_buy_collections_detail": "/v1/add_buy_collections/{add_buy_collection_id}",
    # --- assets ---
    "assets_pictures": "/v1/assets/pictures",
    # --- blogs ---
    "blogs": "/v1/blogs",
    "blogs_detail": "/v1/blogs/{blog_id}",
    "blogs_articles": "/v1/blogs/{blog_id}/articles",
    "blogs_articles_detail": "/v1/blogs/{blog_id}/articles/{article_id}",
    "blogs_articles_tags": "/v1/blogs/{blog_id}/articles/{article_id}/tags",
    "blogs_seo_meta_tags": "/v1/blogs/{blog_id}/seo_meta_tags",
    # --- bonus_rule ---
    "bonus_rule": "/v1/bonus_rule",
    # --- branch_stores ---
    "branch_stores": "/v1/branch_stores",
    "branch_stores_payments": "/v1/branch_stores/payments",
    "branch_stores_detail": "/v1/branch_stores/{branch_store_id}",
    "branch_stores_prepare_delivery_config": "/v1/branch_stores/{branch_store_id}/prepare_delivery_config",
    "branch_stores_shipping_rates": "/v1/branch_stores/{branch_store_id}/shipping_rates",
    "branch_stores_shipping_rates_detail": "/v1/branch_stores/{branch_store_id}/shipping_rates/{shipping_rate_id}",
    "branch_stores_users": "/v1/branch_stores/{branch_store_id}/users",
    "branch_stores_users_detail": "/v1/branch_stores/{branch_store_id}/users/{user_id}",
    # --- custom_collections ---
    "custom_collections": "/v1/custom_collections",
    "custom_collections_detail": "/v1/custom_collections/{custom_collection_id}",
    # --- custom_field_types ---
    "custom_field_types": "/v1/custom_field_types",
    "custom_field_types_detail": "/v1/custom_field_types/{custom_field_type_id}",
    # --- custom_fields ---
    "custom_fields": "/v1/custom_fields",
    "custom_fields_detail": "/v1/custom_fields/{custom_field_name}",
    # --- customers ---
    "customers": "/v1/customers",
    "customers_customer_groups": "/v1/customers/customer_groups",
    "customers_customer_groups_check_status": "/v1/customers/customer_groups/check_status/{job_id}",
    "customers_default_gender_options": "/v1/customers/default_gender_options",
    "customers_get_customer_id": "/v1/customers/get_customer_id",
    "customers_get_customer_id_by_name": "/v1/customers/get_customer_id_by_name",
    "customers_tags": "/v1/customers/tags",
    "customers_detail": "/v1/customers/{customer_id}",
    "customers_account_activation_url": "/v1/customers/{customer_id}/account_activation_url",
    "customers_bonus_points": "/v1/customers/{customer_id}/bonus_points",
    "customers_coupons": "/v1/customers/{customer_id}/coupons",
    "customers_coupons_detail": "/v1/customers/{customer_id}/coupons/{coupon_id}",
    "customers_custom_fields": "/v1/customers/{customer_id}/custom_fields",
    "customers_custom_fields_detail": "/v1/customers/{customer_id}/custom_fields/{custom_field_id}",
    "customers_customer_cart_items": "/v1/customers/{customer_id}/customer_cart_items",
    "customers_message_posts": "/v1/customers/{customer_id}/message_posts",
    "customers_orders": "/v1/customers/{customer_id}/orders",
    "customers_other_valid_orders": "/v1/customers/{customer_id}/other_valid_orders",
    "customers_other_valid_orders_detail": "/v1/customers/{customer_id}/other_valid_orders/{other_valid_order_id}",
    "customers_recent_purchases": "/v1/customers/{customer_id}/recent_purchases",
    "customers_shop_coupons": "/v1/customers/{customer_id}/shop_coupons",
    "customers_shop_coupons_detail": "/v1/customers/{customer_id}/shop_coupons/{coupon_id}",
    "customers_spending_overview": "/v1/customers/{customer_id}/spending_overview",
    "customers_uid_providers": "/v1/customers/{customer_id}/uid_providers/{provider_type}",
    "customers_vip_info": "/v1/customers/{customer_id}/vip_info",
    # --- discounts ---
    "discounts": "/v1/discounts",
    "discounts_detail": "/v1/discounts/{discount_id}",
    # --- einvoices ---
    "einvoices_get_einvoice": "/v1/einvoices/get_einvoice",
    "einvoices_detail": "/v1/einvoices/{einvoice_id}",
    # --- inventory_sync_groups ---
    "inventory_sync_groups": "/v1/inventory_sync_groups",
    "inventory_sync_groups_detail": "/v1/inventory_sync_groups/{inventory_sync_group_id}",
    # --- limit_collections ---
    "limit_collections": "/v1/limit_collections",
    "limit_collections_detail": "/v1/limit_collections/{limit_collection_id}",
    # --- order_etickets ---
    "order_etickets": "/v1/order_etickets",
    # --- orders ---
    "orders": "/v1/orders",
    "orders_get_order_id": "/v1/orders/get_order_id",
    "orders_detail": "/v1/orders/{order_id}",
    "orders_fulfillments": "/v1/orders/{order_id}/fulfillments",
    "orders_fulfillments_detail": "/v1/orders/{order_id}/fulfillments/{fulfillment_id}",
    "orders_returns": "/v1/orders/{order_id}/returns",
    "orders_transactions": "/v1/orders/{order_id}/transactions",
    # --- periodic_orders ---
    "periodic_orders": "/v1/periodic_orders",
    "periodic_orders_preorders_established": "/v1/periodic_orders/{periodic_order_id}/preorders/established",
    # --- pos_shop_coupons ---
    "pos_shop_coupons": "/v1/pos_shop_coupons",
    "pos_shop_coupons_detail": "/v1/pos_shop_coupons/{coupon_id}",
    # --- pos_shops ---
    "pos_shops": "/v1/pos_shops",
    "pos_shops_detail": "/v1/pos_shops/{pos_shop_id}",
    "pos_shops_poses": "/v1/pos_shops/{pos_shop_id}/poses",
    "pos_shops_poses_detail": "/v1/pos_shops/{pos_shop_id}/poses/{pos_id}",
    "pos_shops_product_variants": "/v1/pos_shops/{pos_shop_id}/product_variants",
    "pos_shops_products": "/v1/pos_shops/{pos_shop_id}/products",
    # --- products ---
    "products": "/v1/products",
    "products_bind_shippings": "/v1/products/bind_shippings",
    "products_get_product_description_setting_names": "/v1/products/get_product_description_setting_names",
    "products_search": "/v1/products/search",
    "products_search_collection": "/v1/products/search/collection",
    "products_sku_product_variants": "/v1/products/sku/{product_sku}/product_variants",
    "products_detail": "/v1/products/{product_id}",
    "products_bind_shippings_detail": "/v1/products/{product_id}/bind_shippings",
    "products_product_descriptions": "/v1/products/{product_id}/product_descriptions",
    "products_product_descriptions_detail": "/v1/products/{product_id}/product_descriptions/{product_description_id}",
    "products_product_options": "/v1/products/{product_id}/product_options",
    "products_product_options_detail": "/v1/products/{product_id}/product_options/{product_option_id}",
    "products_product_photos": "/v1/products/{product_id}/product_photos",
    "products_product_tags": "/v1/products/{product_id}/product_tags",
    "products_product_variants": "/v1/products/{product_id}/product_variants",
    "products_product_variants_detail": "/v1/products/{product_id}/product_variants/{product_variant_id}",
    # --- shop_coupons ---
    "shop_coupons": "/v1/shop_coupons",
    "shop_coupons_detail": "/v1/shop_coupons/{coupon_id}",
    # --- smart_collections ---
    "smart_collections": "/v1/smart_collections",
    "smart_collections_detail": "/v1/smart_collections/{smart_collection_id}",
    # --- special_collections ---
    "special_collections": "/v1/special_collections",
    "special_collections_detail": "/v1/special_collections/{special_collection_id}",
    # --- stock_adjustments ---
    "stock_adjustments": "/v1/stock_adjustments",
    "stock_adjustments_items": "/v1/stock_adjustments/items",
    "stock_adjustments_detail": "/v1/stock_adjustments/{adjustment_id}",
    # --- stock_invoices ---
    "stock_invoices": "/v1/stock_invoices",
    "stock_invoices_detail": "/v1/stock_invoices/{invoice_id}",
    # --- stock_receipts ---
    "stock_receipts": "/v1/stock_receipts",
    "stock_receipts_detail": "/v1/stock_receipts/{receipt_id}",
    # --- stock_requisitions ---
    "stock_requisitions": "/v1/stock_requisitions",
    "stock_requisitions_detail": "/v1/stock_requisitions/{requisition_id}",
    # --- variant_discount_collections ---
    "variant_discount_collections": "/v1/variant_discount_collections",
    "variant_discount_collections_detail": "/v1/variant_discount_collections/{variant_discount_collection_id}",
    # --- vip_collections ---
    "vip_collections": "/v1/vip_collections",
    "vip_collections_detail": "/v1/vip_collections/{vip_collection_id}",
    # --- vip_groups ---
    "vip_groups": "/v1/vip_groups",
    "vip_groups_detail": "/v1/vip_groups/{vip_group_id}",
}


def _sign(method: str, path: str, body: str = "") -> dict:
    """產生 HMAC-SHA256 簽章 headers。"""
    if not CYBERBIZ_USERNAME or not CYBERBIZ_SECRET:
        raise RuntimeError(
            "CYBERBIZ_USERNAME and CYBERBIZ_SECRET must be set. "
            "Get them from your CYBERBIZ merchant dashboard."
        )

    gmt_date = formatdate(usegmt=True)
    headers_list = "x-date request-line"
    sig_string = f"x-date: {gmt_date}\n{method} {path} HTTP/1.1"

    if body:
        digest = "SHA-256=" + base64.b64encode(
            hashlib.sha256(body.encode("utf-8")).digest()
        ).decode()
        headers_list += " digest"
        sig_string += f"\ndigest: {digest}"
    else:
        digest = None

    signature = base64.b64encode(
        hmac.new(
            CYBERBIZ_SECRET.encode("utf-8"),
            sig_string.encode("utf-8"),
            hashlib.sha256,
        ).digest()
    ).decode()

    result = {
        "X-Date": gmt_date,
        "Authorization": (
            f'hmac username="{CYBERBIZ_USERNAME}", '
            f'algorithm="hmac-sha256", '
            f'headers="{headers_list}", '
            f'signature="{signature}"'
        ),
        "Content-Type": "application/json",
    }
    if digest:
        result["Digest"] = digest

    return result


def get_headers(method: str, path: str, body: str = "") -> dict:
    """取得帶 HMAC 簽章的 request headers。"""
    return _sign(method, path, body)


def get_url(endpoint_key: str, **path_params) -> str:
    """從 ENDPOINTS dict 取得完整 URL，替換路徑參數。"""
    path = ENDPOINTS[endpoint_key]
    for k, v in path_params.items():
        path = path.replace(f"{{{k}}}", str(v))
    return f"{BASE_URL}{path}", path
