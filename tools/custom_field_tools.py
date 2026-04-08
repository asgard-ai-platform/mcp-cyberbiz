"""CYBERBIZ 自訂欄位相關查詢工具（4 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_custom_field_types(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有自訂欄位類型"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("custom_field_types", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_custom_field_types_detail(
    custom_field_type_id: int = Field(description="欲搜尋的自訂欄位類型 ID"),
) -> dict:
    """透過自訂欄位類型 ID 取得該自訂欄位類型"""
    result = api_get("custom_field_types_detail", custom_field_type_id=custom_field_type_id)
    return extract_detail(result)


@mcp.tool()
def get_custom_fields(
    custom_field_type: Optional[str] = Field(default=None, description="欲搜尋的自訂欄位類型"),
) -> dict:
    """取得所有自訂欄位"""
    params = {}
    if custom_field_type is not None:
        params["custom_field_type"] = custom_field_type
    result = api_get("custom_fields", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_custom_fields_detail(
    custom_field_name: str = Field(description="欲搜尋的自訂欄位 name"),
    custom_field_type: Optional[str] = Field(default=None, description="欲搜尋的自訂欄位類型"),
) -> dict:
    """透過自訂欄位的 name 取得該自訂欄位"""
    params = {}
    if custom_field_type is not None:
        params["custom_field_type"] = custom_field_type
    result = api_get("custom_fields_detail", params=params or None, custom_field_name=custom_field_name)
    return extract_detail(result)

