"""CYBERBIZ POS 商店相關查詢工具（6 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_pos_shops(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有 POS 商店資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shops", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_pos_shops_detail(
    pos_shop_id: int = Field(description="欲搜尋的 POS 商店 ID"),
) -> dict:
    """透過 POS 商店 ID 取得該 POS 商店資訊"""
    result = api_get("pos_shops_detail", pos_shop_id=pos_shop_id)
    return extract_detail(result)


@mcp.tool()
def get_pos_shops_poses(
    pos_shop_id: int = Field(description="欲查詢的 POS 商店 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過 POS 商店 ID 取得該 POS 商店的所有商品"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shops_poses", params=params or None, pos_shop_id=pos_shop_id)
    return extract_list(result)


@mcp.tool()
def get_pos_shops_poses_detail(
    pos_shop_id: int = Field(description="欲查詢的 POS 商店 ID"),
    pos_id: int = Field(description="欲查詢的 POS 機 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過 POS 商店 ID 與 POS 機 ID 取得 POS 機資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shops_poses_detail", params=params or None, pos_shop_id=pos_shop_id, pos_id=pos_id)
    return extract_detail(result)


@mcp.tool()
def get_pos_shops_product_variants(
    pos_shop_id: int = Field(description="欲查詢的 POS 商店 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過 POS 商店 ID 取得該 POS 商店的所有商品款式"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shops_product_variants", params=params or None, pos_shop_id=pos_shop_id)
    return extract_list(result)


@mcp.tool()
def get_pos_shops_products(
    pos_shop_id: int = Field(description="欲查詢的 POS 商店 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過 POS 商店 ID 取得該 POS 商店的所有商品"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("pos_shops_products", params=params or None, pos_shop_id=pos_shop_id)
    return extract_list(result)

