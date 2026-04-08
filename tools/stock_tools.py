"""CYBERBIZ 倉儲庫存相關查詢工具（11 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_inventory_sync_groups(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有庫存同步群組"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("inventory_sync_groups", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_inventory_sync_groups_detail(
    inventory_sync_group_id: int = Field(description="欲搜尋的庫存同步群組 ID"),
) -> dict:
    """透過庫存同步群組 ID 取得該庫存同步群組"""
    result = api_get("inventory_sync_groups_detail", inventory_sync_group_id=inventory_sync_group_id)
    return extract_detail(result)


@mcp.tool()
def get_stock_adjustments(
    pos_shop_id: Optional[int] = Field(default=None, description="指定 POS 商家 ID (EC ID 為 0)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有庫存調整紀錄"""
    params = {}
    if pos_shop_id is not None:
        params["pos_shop_id"] = pos_shop_id
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("stock_adjustments", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_stock_adjustments_items(
    pos_shop_id: Optional[int] = Field(default=None, description="指定 POS 商家 ID (EC ID 為 0)"),
    start_date: Optional[str] = Field(default=None, description="起始日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="截止日期 (YYYY-MM-DD)"),
    type: Optional[str] = Field(default=None, description="調整類型<br> 「盤盈」: surplus<br> 「盤虧」: loss<br> 「銷貨」: sold<br> 「退貨」: return"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """查看庫存調整項目列表"""
    params = {}
    if pos_shop_id is not None:
        params["pos_shop_id"] = pos_shop_id
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    if type is not None:
        params["type"] = type
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("stock_adjustments_items", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_stock_adjustments_detail(
    adjustment_id: int = Field(description="庫存調整紀錄 ID"),
) -> dict:
    """透過庫存調整紀錄 ID 取得該庫存調整紀錄"""
    result = api_get("stock_adjustments_detail", adjustment_id=adjustment_id)
    return extract_detail(result)


@mcp.tool()
def get_stock_invoices(
    pos_shop_id: Optional[int] = Field(default=None, description="出倉 POS 店 ID (EC ID 為 0)"),
    status: Optional[str] = Field(default=None, description="指定狀態<br> 「待確認」: pending<br> 「待出庫」: ready<br> 「處理中」: processing<br> 「已出庫」: done<br> 「已取消」: canceled"),
    start_date: Optional[str] = Field(default=None, description="起始建立日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="截止建立日期 (YYYY-MM-DD)"),
    target_pos_shop_id: Optional[int] = Field(default=None, description="進倉 POS 店 ID (EC 為 0，第三方為 -1)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有出倉單"""
    params = {}
    if pos_shop_id is not None:
        params["pos_shop_id"] = pos_shop_id
    if status is not None:
        params["status"] = status
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    if target_pos_shop_id is not None:
        params["target_pos_shop_id"] = target_pos_shop_id
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("stock_invoices", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_stock_invoices_detail(
    invoice_id: int = Field(description="出倉單 ID"),
) -> dict:
    """透過出倉單 ID 取得該出倉單"""
    result = api_get("stock_invoices_detail", invoice_id=invoice_id)
    return extract_detail(result)


@mcp.tool()
def get_stock_receipts(
    pos_shop_id: Optional[int] = Field(default=None, description="進倉 POS 店 ID (EC ID 為 0)"),
    status: Optional[str] = Field(default=None, description="指定狀態<br> 「待確認」: pending<br> 「待入庫」: ready<br> 「處理中」: processing<br> 「已入庫」: done<br> 「已取消」: canceled"),
    start_date: Optional[str] = Field(default=None, description="起始建立日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="截止建立日期 (YYYY-MM-DD)"),
    source_pos_shop_id: Optional[int] = Field(default=None, description="出倉 POS 店 ID (EC 為 0，第三方為 -1)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有進倉單"""
    params = {}
    if pos_shop_id is not None:
        params["pos_shop_id"] = pos_shop_id
    if status is not None:
        params["status"] = status
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    if source_pos_shop_id is not None:
        params["source_pos_shop_id"] = source_pos_shop_id
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("stock_receipts", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_stock_receipts_detail(
    receipt_id: int = Field(description="進倉單 ID"),
) -> dict:
    """透過進倉單 ID 取得該進倉單"""
    result = api_get("stock_receipts_detail", receipt_id=receipt_id)
    return extract_detail(result)


@mcp.tool()
def get_stock_requisitions(
    pos_shop_id: Optional[int] = Field(default=None, description="POS 店 ID (EC ID 為 0)"),
    source_pos_shop_id: Optional[int] = Field(default=None, description="來源 POS 店 ID (EC ID 為 0)"),
    status: Optional[str] = Field(default=None, description="指定狀態<br> 「待確認」: pending<br> 「已確認」: done<br> 「已取消」: canceled"),
    start_date: Optional[str] = Field(default=None, description="起始建立日期 (YYYY-MM-DD)"),
    end_date: Optional[str] = Field(default=None, description="截止建立日期 (YYYY-MM-DD)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有調倉單"""
    params = {}
    if pos_shop_id is not None:
        params["pos_shop_id"] = pos_shop_id
    if source_pos_shop_id is not None:
        params["source_pos_shop_id"] = source_pos_shop_id
    if status is not None:
        params["status"] = status
    if start_date is not None:
        params["start_date"] = start_date
    if end_date is not None:
        params["end_date"] = end_date
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("stock_requisitions", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_stock_requisitions_detail(
    requisition_id: int = Field(description="調倉單 ID"),
) -> dict:
    """透過調倉單 ID 取得該調倉單"""
    result = api_get("stock_requisitions_detail", requisition_id=requisition_id)
    return extract_detail(result)

