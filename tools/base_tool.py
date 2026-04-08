"""CYBERBIZ MCP 共用 HTTP 基礎設施 — HMAC-SHA256 簽章 + 重試"""
import sys
import os
import json as json_module
import time

import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from config.settings import get_headers, get_url, BASE_URL


def _retry_request(request_fn, retries=3):
    """帶重試的 HTTP 請求執行器"""
    for attempt in range(retries):
        try:
            response = request_fn()
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as exc:
            status = exc.response.status_code if exc.response else 0
            body = ""
            if exc.response is not None:
                try:
                    body = exc.response.text[:500]
                except Exception:
                    pass
            if status < 500 or attempt == retries - 1:
                return {"error": str(exc), "code": status, "detail": body}
            time.sleep(2 ** attempt)
        except requests.exceptions.RequestException as exc:
            if attempt == retries - 1:
                return {"error": str(exc), "code": 0}
            time.sleep(2 ** attempt)
    return {"error": "Max retries exceeded", "code": 0}


def api_get(endpoint_key: str, params: dict = None, **path_params) -> dict:
    """GET 請求，自動帶 HMAC 簽章。"""
    url, path = get_url(endpoint_key, **path_params)
    if params:
        query = "&".join(f"{k}={v}" for k, v in params.items() if v is not None)
        if query:
            path = f"{path}?{query}"
    headers = get_headers("GET", path)
    return _retry_request(lambda: requests.get(url, headers=headers, params=params, timeout=30))


def api_post(endpoint_key: str, payload: dict = None, **path_params) -> dict:
    """POST 請求，自動帶 HMAC 簽章（含 body digest）。"""
    url, path = get_url(endpoint_key, **path_params)
    body = json_module.dumps(payload or {})
    headers = get_headers("POST", path, body)
    return _retry_request(lambda: requests.post(url, headers=headers, data=body, timeout=30))


def api_put(endpoint_key: str, payload: dict = None, **path_params) -> dict:
    """PUT 請求，自動帶 HMAC 簽章（含 body digest）。"""
    url, path = get_url(endpoint_key, **path_params)
    body = json_module.dumps(payload or {})
    headers = get_headers("PUT", path, body)
    return _retry_request(lambda: requests.put(url, headers=headers, data=body, timeout=30))


def api_delete(endpoint_key: str, **path_params) -> dict:
    """DELETE 請求，自動帶 HMAC 簽章。"""
    url, path = get_url(endpoint_key, **path_params)
    headers = get_headers("DELETE", path)
    return _retry_request(lambda: requests.delete(url, headers=headers, timeout=30))


def extract_list(result: dict) -> dict:
    """API 回傳 → 標準 {"data": [...], "_meta": {"total": N}}"""
    if "error" in result:
        return result
    # Cyberbiz returns arrays directly or wrapped
    if isinstance(result, list):
        return {"data": result, "_meta": {"total": len(result)}}
    # Check common wrapper keys
    for key in ("data", "items", "results"):
        if key in result:
            items = result[key]
            if isinstance(items, list):
                meta = {"total": len(items)}
                if "pagination" in result:
                    meta.update(result["pagination"])
                return {"data": items, "_meta": meta}
    # If result itself looks like array-containing dict
    return {"data": result, "_meta": {"total": 1}}


def extract_detail(result: dict) -> dict:
    """API 回傳 → 單筆物件"""
    if "error" in result:
        return result
    if "data" in result and isinstance(result["data"], dict):
        return result["data"]
    return result
