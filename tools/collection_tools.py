"""CYBERBIZ 商品群組相關查詢工具（12 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_add_buy_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有加價購群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("add_buy_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_add_buy_collections_detail(
    add_buy_collection_id: int = Field(description="欲搜尋的加價購群組 ID "),
) -> dict:
    """透過加價購群組 ID 取得該加價購群組"""
    result = api_get("add_buy_collections_detail", add_buy_collection_id=add_buy_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_custom_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有自訂群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("custom_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_custom_collections_detail(
    custom_collection_id: int = Field(description="欲搜尋的自訂群組 ID"),
) -> dict:
    """透過自訂群組 ID 取得該自訂群組"""
    result = api_get("custom_collections_detail", custom_collection_id=custom_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_limit_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有限購群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("limit_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_limit_collections_detail(
    limit_collection_id: int = Field(description="limit_collection_id"),
) -> dict:
    """透過限購群組 ID 取得該限購群組"""
    result = api_get("limit_collections_detail", limit_collection_id=limit_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_smart_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有智慧群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("smart_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_smart_collections_detail(
    smart_collection_id: int = Field(description="欲搜尋的智慧群組 ID"),
) -> dict:
    """透過智慧群組 ID 取得該智慧群組"""
    result = api_get("smart_collections_detail", smart_collection_id=smart_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_special_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有任選折扣群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("special_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_special_collections_detail(
    special_collection_id: int = Field(description="欲搜尋的任選折扣群組 ID"),
) -> dict:
    """透過任選折扣群組 ID 取得該任選折扣群組"""
    result = api_get("special_collections_detail", special_collection_id=special_collection_id)
    return extract_detail(result)


@mcp.tool()
def get_variant_discount_collections(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有該商店的單品折扣群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("variant_discount_collections", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_variant_discount_collections_detail(
    variant_discount_collection_id: int = Field(description="variant_discount_collection_id"),
) -> dict:
    """透過 ID 取得單品折扣群組"""
    result = api_get("variant_discount_collections_detail", variant_discount_collection_id=variant_discount_collection_id)
    return extract_detail(result)

