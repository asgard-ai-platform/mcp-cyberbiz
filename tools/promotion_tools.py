"""CYBERBIZ 行銷活動與優惠相關查詢工具（11 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_bonus_rule() -> dict:
    """取得商店會員紅利積點規則"""
    result = api_get("bonus_rule")
    return extract_list(result)


@mcp.tool()
def get_discounts(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有全館活動"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("discounts", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_discounts_detail(
    discount_id: int = Field(description="欲搜尋的全館活動 ID"),
) -> dict:
    """透過全館活動 ID 取得該全館活動"""
    result = api_get("discounts_detail", discount_id=discount_id)
    return extract_detail(result)


@mcp.tool()
def get_pos_shop_coupons(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有門市優惠券"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shop_coupons", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_pos_shop_coupons_detail(
    coupon_id: int = Field(description="欲搜尋的門市優惠券 ID"),
) -> dict:
    """透過門市優惠券 ID 取得該門市優惠券"""
    result = api_get("pos_shop_coupons_detail", coupon_id=coupon_id)
    return extract_detail(result)


@mcp.tool()
def get_shop_coupons(
    order_price_threshold_lteq: Optional[str] = Field(default=None, description="最小消費金額大於等於"),
    coupon_types: Optional[str] = Field(default=None, description="折扣種類 ([amount] 金額; [percent] 百分比; [free_shipping] 免運; [gift] 贈品) (逗點區隔)"),
    tags: Optional[str] = Field(default=None, description="有綁定的商品標籤 (逗點區隔)"),
    only_valid: Optional[bool] = Field(default=None, description="目前可使用"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有全館優惠券"""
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
    result = api_get("shop_coupons", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_shop_coupons_detail(
    coupon_id: int = Field(description="欲搜尋的全館優惠券 ID"),
) -> dict:
    """透過全館優惠券 ID 取得該全館優惠券"""
    result = api_get("shop_coupons_detail", coupon_id=coupon_id)
    return extract_detail(result)


@mcp.tool()
def get_vip_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有 Vip 設定"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("vip_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_vip_collections_detail(
    vip_collection_id: int = Field(description="欲搜尋的 Vip 設定 ID"),
) -> dict:
    """透過 Vip 設定 ID 取得該 Vip 設定"""
    result = api_get("vip_collections_detail", vip_collection_id=vip_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_vip_groups() -> dict:
    """取得所有 Vip 設定"""
    result = api_get("vip_groups")
    return extract_list(result)


@mcp.tool()
def get_vip_groups_detail(
    vip_group_id: int = Field(description="vip_group_id"),
) -> dict:
    """用 ID 取得 VIP 設定"""
    result = api_get("vip_groups_detail", vip_group_id=vip_group_id)
    return extract_detail(result)

