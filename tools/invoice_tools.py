"""CYBERBIZ 電子發票相關查詢工具（2 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_einvoices_get_einvoice(
    invoice_no: Optional[str] = Field(default=None, description="欲搜尋的電子發票號碼"),
) -> dict:
    """透過電子發票號碼取得該電子發票資料"""
    params = {}
    if invoice_no is not None:
        params["invoice_no"] = invoice_no
    result = api_get("einvoices_get_einvoice", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_einvoices(
    einvoice_id: int = Field(description="欲搜尋的電子發票 ID"),
) -> dict:
    """透過電子發票 ID 取得該電子發票資料"""
    result = api_get("einvoices_detail", einvoice_id=einvoice_id)
    return extract_detail(result)

