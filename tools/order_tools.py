"""CYBERBIZ 訂單相關查詢工具（10 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_order_etickets(
    search_column: Optional[str] = Field(default=None, description="欲搜尋票券訂單的搜尋欄位"),
    q: Optional[str] = Field(default=None, description="欲搜尋的關鍵字(留空則取得所有票券訂單)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """搜尋票券訂單"""
    params = {}
    if search_column is not None:
        params["search_column"] = search_column
    if q is not None:
        params["q"] = q
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("order_etickets", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_orders(
    start_time: Optional[str] = Field(default=None, description="訂單建立起始時間 (YYYY-MM-DD hh:mm:ss)"),
    end_time: Optional[str] = Field(default=None, description="訂單建立結束時間 (YYYY-MM-DD hh:mm:ss)"),
    updated_at_start_time: Optional[str] = Field(default=None, description="訂單更新起始時間 (YYYY-MM-DD hh:mm:ss)"),
    updated_at_end_time: Optional[str] = Field(default=None, description="訂單更新結束時間 (YYYY-MM-DD hh:mm:ss)"),
    closed_at_start_time: Optional[str] = Field(default=None, description="訂單結案起始時間 (YYYY-MM-DD hh:mm:ss)"),
    closed_at_end_time: Optional[str] = Field(default=None, description="訂單結案結束時間 (YYYY-MM-DD hh:mm:ss)"),
    refund_at_start_time: Optional[str] = Field(default=None, description="訂單退款起始時間 (YYYY-MM-DD hh:mm:ss)"),
    refund_at_end_time: Optional[str] = Field(default=None, description="訂單退款結束時間 (YYYY-MM-DD hh:mm:ss)"),
    cancelled_at_start_time: Optional[str] = Field(default=None, description="訂單取消起始時間 (YYYY-MM-DD hh:mm:ss)"),
    cancelled_at_end_time: Optional[str] = Field(default=None, description="訂單取消結束時間 (YYYY-MM-DD hh:mm:ss)"),
    statuses: Optional[str] = Field(default=None, description="訂單狀態，聯集請用逗點分隔<br> 「已開啟」: open<br> 「已結案」: closed<br> 「已取消」: cancelled"),
    financial_statuses: Optional[str] = Field(default=None, description="訂單付款狀態，聯集請用逗點分隔<br> 「等待付款」: pending<br> 「已收到款項」: paid<br> 「貨到付款」: cod<br> 「已匯款未收到」: remitted<br> 「付款失敗」: failed<br> 「..."),
    fulfillment_statuses: Optional[str] = Field(default=None, description="訂單配送狀態，聯集請用逗點分隔<br> 「未出貨」: unshipped<br> 「準備出貨」: preparing<br> 「部分出貨」: partial<br> 「已出貨」: fulfilled<br> 「已到店」: arrive..."),
    return_statuses: Optional[str] = Field(default=None, description="訂單退貨狀態，聯集請用逗點分隔<br> 「不需退貨」: no_need<br> 「退貨申請」: request_return<br> 「退貨中」: returning<br> 「退貨審查」: checking<br> 「拒絕退貨」: ..."),
    tags: Optional[str] = Field(default=None, description="取得特定訂單標籤之訂單，聯集請用逗點分隔。"),
    excluded_tags: Optional[str] = Field(default=None, description="排除特定訂單標籤之訂單，聯集請用逗點分隔。"),
    data_source: Optional[str] = Field(default=None, description="訂單來源：<br> 「網路商店」：ec<br> 「POS」：pos"),
    vendor: Optional[str] = Field(default=None, description="商品來源廠商"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有訂單資料"""
    params = {}
    if start_time is not None:
        params["start_time"] = start_time
    if end_time is not None:
        params["end_time"] = end_time
    if updated_at_start_time is not None:
        params["updated_at_start_time"] = updated_at_start_time
    if updated_at_end_time is not None:
        params["updated_at_end_time"] = updated_at_end_time
    if closed_at_start_time is not None:
        params["closed_at_start_time"] = closed_at_start_time
    if closed_at_end_time is not None:
        params["closed_at_end_time"] = closed_at_end_time
    if refund_at_start_time is not None:
        params["refund_at_start_time"] = refund_at_start_time
    if refund_at_end_time is not None:
        params["refund_at_end_time"] = refund_at_end_time
    if cancelled_at_start_time is not None:
        params["cancelled_at_start_time"] = cancelled_at_start_time
    if cancelled_at_end_time is not None:
        params["cancelled_at_end_time"] = cancelled_at_end_time
    if statuses is not None:
        params["statuses"] = statuses
    if financial_statuses is not None:
        params["financial_statuses"] = financial_statuses
    if fulfillment_statuses is not None:
        params["fulfillment_statuses"] = fulfillment_statuses
    if return_statuses is not None:
        params["return_statuses"] = return_statuses
    if tags is not None:
        params["tags"] = tags
    if excluded_tags is not None:
        params["excluded_tags"] = excluded_tags
    if data_source is not None:
        params["data_source"] = data_source
    if vendor is not None:
        params["vendor"] = vendor
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("orders", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_orders_get_order_id(
    order_numbers: Optional[str] = Field(default=None, description="欲搜尋的訂單編號們，用逗點分隔"),
) -> dict:
    """透過訂單編號取得訂單 ID"""
    params = {}
    if order_numbers is not None:
        params["order_numbers"] = order_numbers
    result = api_get("orders_get_order_id", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_orders_detail(
    order_id: int = Field(description="欲搜尋的訂單 ID"),
) -> dict:
    """透過訂單 ID 取得該訂單資料"""
    result = api_get("orders_detail", order_id=order_id)
    return extract_detail(result)


@mcp.tool()
def get_orders_fulfillments(
    order_id: int = Field(description="欲搜尋的訂單 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過訂單 ID 取得該訂單的所有出貨紀錄"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("orders_fulfillments", params=params or None, order_id=order_id)
    return extract_list(result)


@mcp.tool()
def get_orders_fulfillments_detail(
    order_id: int = Field(description="欲搜尋的訂單 ID"),
    fulfillment_id: int = Field(description="欲搜尋的出貨紀錄 ID"),
) -> dict:
    """透過訂單 ID 與出貨紀錄 ID 取得出貨紀錄資料"""
    result = api_get("orders_fulfillments_detail", order_id=order_id, fulfillment_id=fulfillment_id)
    return extract_detail(result)


@mcp.tool()
def get_orders_returns(
    order_id: int = Field(description="欲搜尋的訂單 ID"),
) -> dict:
    """透過訂單 ID 取得所有退貨紀錄資訊"""
    result = api_get("orders_returns", order_id=order_id)
    return extract_list(result)


@mcp.tool()
def get_orders_transactions(
    order_id: int = Field(description="欲搜尋的訂單 ID"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """透過訂單 ID 取得該訂單的所有付款紀錄"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("orders_transactions", params=params or None, order_id=order_id)
    return extract_list(result)


@mcp.tool()
def get_periodic_orders(
    preorder_start_at: Optional[str] = Field(default=None, description="子訂單成立時間(YYYY-MM-DD hh:mm:ss)"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有母訂單資訊"""
    params = {}
    if preorder_start_at is not None:
        params["preorder_start_at"] = preorder_start_at
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("periodic_orders", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_periodic_orders_preorders_established(
    periodic_order_id: int = Field(description="母訂單編號"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有已成立訂單的子訂單資訊"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("periodic_orders_preorders_established", params=params or None, periodic_order_id=periodic_order_id)
    return extract_list(result)

