"""CYBERBIZ 商品相關查詢工具（16 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_products(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有商品資料"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("products", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_products_bind_shippings() -> dict:
    """取得目前所有可綁定的物流"""
    result = api_get("products_bind_shippings")
    return extract_list(result)


@mcp.tool()
def get_products_get_product_description_setting_names() -> dict:
    """取得所有商品介紹支援的類型"""
    result = api_get("products_get_product_description_setting_names")
    return extract_list(result)


@mcp.tool()
def get_products_search(
    q: Optional[str] = Field(default=None, description="搜尋關鍵字"),
    limit: Optional[int] = Field(default=None, description="結果最大筆數"),
    offset: Optional[int] = Field(default=None, description="資料起始索引"),
    filter_published: Optional[bool] = Field(default=None, description="過濾已發佈的商品"),
    order_by: Optional[str] = Field(default=None, description="排序方式"),
    vendor: Optional[str] = Field(default=None, description="商品來源廠商"),
    filter_branch_store: Optional[bool] = Field(default=None, description="過濾門市的商品"),
) -> dict:
    """透過搜尋取得商品資料(q 跟 vendor 至少選一項填寫)"""
    params = {}
    if q is not None:
        params["q"] = q
    if limit is not None:
        params["limit"] = limit
    if offset is not None:
        params["offset"] = offset
    if filter_published is not None:
        params["filter_published"] = filter_published
    if order_by is not None:
        params["order_by"] = order_by
    if vendor is not None:
        params["vendor"] = vendor
    if filter_branch_store is not None:
        params["filter_branch_store"] = filter_branch_store
    result = api_get("products_search", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_products_search_collection(
    collection_handle: Optional[str] = Field(default=None, description="商品群組名稱"),
    limit: Optional[int] = Field(default=None, description="結果最大筆數"),
    offset: Optional[int] = Field(default=None, description="資料起始索引"),
    filter_published: Optional[bool] = Field(default=None, description="過濾已發佈的商品"),
    order_by: Optional[str] = Field(default=None, description="排序方式"),
) -> dict:
    """透過群組名稱取得商品資料"""
    params = {}
    if collection_handle is not None:
        params["collection_handle"] = collection_handle
    if limit is not None:
        params["limit"] = limit
    if offset is not None:
        params["offset"] = offset
    if filter_published is not None:
        params["filter_published"] = filter_published
    if order_by is not None:
        params["order_by"] = order_by
    result = api_get("products_search_collection", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_products_sku_product_variants(
    product_sku: str = Field(description="欲搜尋的商品 SKU"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過商品 SKU 取得該商品所有商品款式資料"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("products_sku_product_variants", params=params or None, product_sku=product_sku)
    return extract_list(result)


@mcp.tool()
def get_products_detail(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品資料"""
    result = api_get("products_detail", product_id=product_id)
    return extract_detail(result)


@mcp.tool()
def get_products_bind_shippings_detail(
    product_id: int = Field(description="商品 ID"),
) -> dict:
    """取得特定商品的所有綁定物流"""
    result = api_get("products_bind_shippings_detail", product_id=product_id)
    return extract_detail(result)


@mcp.tool()
def get_products_product_descriptions(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品所有商品介紹"""
    result = api_get("products_product_descriptions", product_id=product_id)
    return extract_list(result)


@mcp.tool()
def get_products_product_descriptions_detail(
    product_id: int = Field(description="欲搜尋的商品 ID"),
    product_description_id: int = Field(description="欲搜尋的商品介紹 ID "),
) -> dict:
    """透過商品 ID 與商品介紹 ID 取得該商品介紹"""
    result = api_get("products_product_descriptions_detail", product_id=product_id, product_description_id=product_description_id)
    return extract_detail(result)


@mcp.tool()
def get_products_product_options(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品所有商品選項"""
    result = api_get("products_product_options", product_id=product_id)
    return extract_list(result)


@mcp.tool()
def get_products_product_options_detail(
    product_id: int = Field(description="欲搜尋的商品 ID"),
    product_option_id: int = Field(description="欲搜尋的商品選項 ID"),
) -> dict:
    """透過商品 ID 與商品選項 ID 取得該商品選項"""
    result = api_get("products_product_options_detail", product_id=product_id, product_option_id=product_option_id)
    return extract_detail(result)


@mcp.tool()
def get_products_product_photos(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品的所有圖片"""
    result = api_get("products_product_photos", product_id=product_id)
    return extract_list(result)


@mcp.tool()
def get_products_product_tags(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品所有商品標籤"""
    result = api_get("products_product_tags", product_id=product_id)
    return extract_list(result)


@mcp.tool()
def get_products_product_variants(
    product_id: int = Field(description="欲搜尋的商品 ID"),
) -> dict:
    """透過商品 ID 取得該商品所有商品款式資料"""
    result = api_get("products_product_variants", product_id=product_id)
    return extract_list(result)


@mcp.tool()
def get_products_product_variants_detail(
    product_id: int = Field(description="欲搜尋的商品 ID"),
    product_variant_id: int = Field(description="欲搜尋的商品款式 ID"),
) -> dict:
    """透過商品 ID 與商品款式 ID 取得該商品款式資料"""
    result = api_get("products_product_variants_detail", product_id=product_id, product_variant_id=product_variant_id)
    return extract_detail(result)

