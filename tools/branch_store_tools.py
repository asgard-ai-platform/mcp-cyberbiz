"""CYBERBIZ 門市相關查詢工具（8 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_branch_stores(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有門市資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("branch_stores", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_branch_stores_payments() -> dict:
    """取得門市取貨可用付款方式"""
    result = api_get("branch_stores_payments")
    return extract_list(result)


@mcp.tool()
def get_branch_stores_detail(
    branch_store_id: int = Field(description="欲搜尋的門市 ID"),
) -> dict:
    """透過門市 ID 取得門市資訊"""
    result = api_get("branch_stores_detail", branch_store_id=branch_store_id)
    return extract_detail(result)


@mcp.tool()
def get_branch_stores_prepare_delivery_config(
    branch_store_id: int = Field(description="欲搜尋備貨設定的門市 ID"),
) -> dict:
    """透過門市 ID 取得該門市的備貨設定"""
    result = api_get("branch_stores_prepare_delivery_config", branch_store_id=branch_store_id)
    return extract_list(result)


@mcp.tool()
def get_branch_stores_shipping_rates(
    branch_store_id: int = Field(description="欲搜尋門市運費設定的門市 ID"),
) -> dict:
    """透過門市 ID 取得該門市的所有門市運費設定"""
    result = api_get("branch_stores_shipping_rates", branch_store_id=branch_store_id)
    return extract_list(result)


@mcp.tool()
def get_branch_stores_shipping_rates_detail(
    branch_store_id: int = Field(description="欲搜尋門市運費設定的門市 ID"),
    shipping_rate_id: int = Field(description="欲搜尋的門市運費設定 ID"),
) -> dict:
    """透過門市 ID 與門市運費設定 ID 取得門市運費設定"""
    result = api_get("branch_stores_shipping_rates_detail", branch_store_id=branch_store_id, shipping_rate_id=shipping_rate_id)
    return extract_detail(result)


@mcp.tool()
def get_branch_stores_users(
    branch_store_id: int = Field(description="欲搜尋門市人員設定的門市 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過門市 ID 取得該門市的所有門市店員資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("branch_stores_users", params=params or None, branch_store_id=branch_store_id)
    return extract_list(result)


@mcp.tool()
def get_branch_stores_users_detail(
    branch_store_id: int = Field(description="欲搜尋門市人員設定的門市 ID"),
    user_id: int = Field(description="欲搜尋的門市人員 ID"),
) -> dict:
    """透過門市 ID 與門市人員 ID 取得門市店員資訊"""
    result = api_get("branch_stores_users_detail", branch_store_id=branch_store_id, user_id=user_id)
    return extract_detail(result)

