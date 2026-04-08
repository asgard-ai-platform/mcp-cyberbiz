"""CYBERBIZ 顧客相關查詢工具（25 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_customers(
    updated_at_start_time: Optional[str] = Field(default=None, description="顧客資料更新起始時間 (YYYY-MM-DD hh:mm:ss)"),
    updated_at_end_time: Optional[str] = Field(default=None, description="顧客資料更新結束時間 (YYYY-MM-DD hh:mm:ss)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有顧客資料"""
    params = {}
    if updated_at_start_time is not None:
        params["updated_at_start_time"] = updated_at_start_time
    if updated_at_end_time is not None:
        params["updated_at_end_time"] = updated_at_end_time
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_customers_customer_groups(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
    customer_group_ids: Optional[str] = Field(default=None, description="欲搜尋顧客群組 IDs(逗號分隔)"),
    name: Optional[str] = Field(default=None, description="欲搜尋顧客群組 名稱"),
    group_type: Optional[str] = Field(default=None, description="欲搜尋顧客群組 類別 ([default] ORFM預設分群; [custom] 自訂分群)"),
) -> dict:
    """取得所有顧客群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    if customer_group_ids is not None:
        params["customer_group_ids"] = customer_group_ids
    if name is not None:
        params["name"] = name
    if group_type is not None:
        params["group_type"] = group_type
    result = api_get("customers_customer_groups", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_customers_customer_groups_check_status(
    job_id: str = Field(description="排程 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得群組內顧客資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_customer_groups_check_status", params=params or None, job_id=job_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_default_gender_options() -> dict:
    """取得預設顧客註冊欄位「性別」，除了男性與女性"""
    result = api_get("customers_default_gender_options")
    return extract_list(result)


@mcp.tool()
def get_customers_get_customer_id(
    customer_emails: Optional[str] = Field(default=None, description="欲搜尋的顧客 Emails，用逗點分隔"),
    customer_mobiles: Optional[str] = Field(default=None, description="欲搜尋的顧客手機，用逗點分隔"),
) -> dict:
    """透過顧客 Email 或手機取得顧客 ID"""
    params = {}
    if customer_emails is not None:
        params["customer_emails"] = customer_emails
    if customer_mobiles is not None:
        params["customer_mobiles"] = customer_mobiles
    result = api_get("customers_get_customer_id", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_customers_get_customer_id_by_name(
    customer_name: Optional[str] = Field(default=None, description="欲搜尋的顧客姓名"),
    limit: Optional[int] = Field(default=None, description="最多筆數(最多 50)"),
) -> dict:
    """透過顧客姓名取得顧客 ID (後綴模糊搜尋)，如 A 可以找到 Andy、amy、Allen，但無法找到 Cathy"""
    params = {}
    if customer_name is not None:
        params["customer_name"] = customer_name
    if limit is not None:
        params["limit"] = limit
    result = api_get("customers_get_customer_id_by_name", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_customers_tags(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有顧客標籤"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_tags", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_customers_detail(
    customer_id: int = Field(description="欲搜尋的顧客 ID"),
) -> dict:
    """透過顧客 ID 取得該顧客資料"""
    result = api_get("customers_detail", customer_id=customer_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_account_activation_url(
    customer_id: int = Field(description="customer_id"),
) -> dict:
    """取得顧客帳戶啟用連結"""
    result = api_get("customers_account_activation_url", customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_bonus_points(
    customer_id: int = Field(description="欲搜尋紅利的顧客 ID"),
) -> dict:
    """透過顧客 ID 取得該顧客的所有紅利"""
    result = api_get("customers_bonus_points", customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_coupons(
    customer_id: int = Field(description="欲搜尋個人優惠券的顧客 ID"),
    order_price_threshold_lteq: Optional[str] = Field(default=None, description="最小消費金額大於等於"),
    coupon_types: Optional[str] = Field(default=None, description="折扣種類 ([amount] 金額; [percent] 百分比; [free_shipping] 免運; [gift] 贈品) (逗點區隔)"),
    tags: Optional[str] = Field(default=None, description="有綁定的商品標籤 (逗點區隔)"),
    only_valid: Optional[bool] = Field(default=None, description="目前可使用"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的所有個人優惠券"""
    params = {}
    if order_price_threshold_lteq is not None:
        params["order_price_threshold_lteq"] = order_price_threshold_lteq
    if coupon_types is not None:
        params["coupon_types"] = coupon_types
    if tags is not None:
        params["tags"] = tags
    if only_valid is not None:
        params["only_valid"] = only_valid
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_coupons", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_coupons_detail(
    customer_id: int = Field(description="欲搜尋個人優惠券的顧客 ID"),
    coupon_id: int = Field(description="欲搜尋的優惠券 ID"),
) -> dict:
    """透過顧客 ID 與優惠券 ID 取得個人優惠券"""
    result = api_get("customers_coupons_detail", customer_id=customer_id, coupon_id=coupon_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_custom_fields(
    customer_id: int = Field(description="欲搜尋自訂欄位的顧客 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的所有自訂欄位"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_custom_fields", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_custom_fields_detail(
    customer_id: int = Field(description="欲搜尋自訂欄位的顧客 ID"),
    custom_field_id: int = Field(description="欲搜尋的自訂欄位 ID"),
) -> dict:
    """透過顧客 ID 與自訂欄位 ID 取得自訂欄位"""
    result = api_get("customers_custom_fields_detail", customer_id=customer_id, custom_field_id=custom_field_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_customer_cart_items(
    customer_id: int = Field(description="欲搜尋個人 EC 購物車未結帳商品的顧客 ID"),
) -> dict:
    """透過顧客 ID 取得 EC 購物車未結帳商品"""
    result = api_get("customers_customer_cart_items", customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_message_posts(
    customer_id: int = Field(description="欲搜尋訂單的顧客 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的所有客服問答"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_message_posts", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_orders(
    customer_id: int = Field(description="欲搜尋訂單的顧客 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的所有訂單"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_orders", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_other_valid_orders(
    customer_id: int = Field(description="欲搜尋其他通路有效訂單的顧客 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的所有其他通路有效訂單"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_other_valid_orders", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_other_valid_orders_detail(
    customer_id: int = Field(description="欲搜尋其他通路有效訂單的顧客 ID"),
    other_valid_order_id: int = Field(description="欲搜尋的其他通路有效訂單 ID"),
) -> dict:
    """透過顧客 ID 與自訂欄位 ID 取得其他通路有效訂單"""
    result = api_get("customers_other_valid_orders_detail", customer_id=customer_id, other_valid_order_id=other_valid_order_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_recent_purchases(
    customer_id: int = Field(description="欲搜尋個人最近有效訂單購買商品的顧客 ID"),
    start_date: Optional[str] = Field(default=None, description="起始日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="結束日期 (YYYY-MM-DD)"),
    max_products: Optional[int] = Field(default=None, description="取得最大購買商品筆數"),
) -> dict:
    """透過顧客 ID 取得最近有效訂單的購買商品"""
    params = {}
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    if max_products is not None:
        params["max_products"] = max_products
    result = api_get("customers_recent_purchases", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_shop_coupons(
    customer_id: int = Field(description="欲搜尋全館優惠券的顧客 ID"),
    only_valid: Optional[bool] = Field(default=None, description="只取得目前可使用的全館優惠券"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過顧客 ID 取得該顧客的全館優惠券"""
    params = {}
    if only_valid is not None:
        params["only_valid"] = only_valid
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("customers_shop_coupons", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_shop_coupons_detail(
    customer_id: int = Field(description="欲搜尋全館優惠券的顧客 ID"),
    coupon_id: int = Field(description="全館優惠券 ID"),
) -> dict:
    """透過優惠券 ID 取得特定全館優惠券資訊"""
    result = api_get("customers_shop_coupons_detail", customer_id=customer_id, coupon_id=coupon_id)
    return extract_detail(result)


@mcp.tool()
def get_customers_spending_overview(
    customer_id: int = Field(description="欲搜尋個人消費概況的顧客 ID"),
    start_date: Optional[str] = Field(default=None, description="起始日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="結束日期 (YYYY-MM-DD)"),
) -> dict:
    """透過顧客 ID 取得該顧客消費概況，包含「累積有效訂單消費金額 」、「累積有效訂單數」與「累積有效訂單平均金額」"""
    params = {}
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    result = api_get("customers_spending_overview", params=params or None, customer_id=customer_id)
    return extract_list(result)


@mcp.tool()
def get_customers_uid_providers(
    customer_id: int = Field(description="顧客 ID"),
    provider_type: str = Field(description="UID Provider 類型"),
) -> dict:
    """透過 顧客 ID 取得 LINE UID"""
    result = api_get("customers_uid_providers", customer_id=customer_id, provider_type=provider_type)
    return extract_detail(result)


@mcp.tool()
def get_customers_vip_info(
    customer_id: int = Field(description="顧客 ID"),
) -> dict:
    """透過 顧客 ID 取得 VIP 資料"""
    result = api_get("customers_vip_info", customer_id=customer_id)
    return extract_list(result)

