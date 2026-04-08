"""CYBERBIZ 部落格與內容相關查詢工具（7 tools）"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field
from app import mcp
from tools.base_tool import api_get, extract_list, extract_detail


@mcp.tool()
def get_assets_pictures(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得商家 CKeditor 圖庫中的所有圖片"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("assets_pictures", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_blogs(
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得所有部落格"""
    params = {}
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("blogs", params=params or None)
    return extract_list(result)


@mcp.tool()
def get_blogs_detail(
    blog_id: int = Field(description="部落格 ID"),
) -> dict:
    """以 ID 取得部落格"""
    result = api_get("blogs_detail", blog_id=blog_id)
    return extract_detail(result)


@mcp.tool()
def get_blogs_articles(
    blog_id: int = Field(description="部落格 ID"),
    published: Optional[bool] = Field(default=None, description="依發佈狀態篩選"),
    pinned: Optional[bool] = Field(default=None, description="依置頂狀態篩選"),
    created_at_min: Optional[str] = Field(default=None, description="依最早建立時間篩選"),
    created_at_max: Optional[str] = Field(default=None, description="依最晚建立時間篩選"),
    tag: Optional[str] = Field(default=None, description="依標籤名稱篩選"),
    title: Optional[str] = Field(default=None, description="依文章標題搜尋"),
    author: Optional[str] = Field(default=None, description="依作者名稱搜尋"),
    page: Optional[int] = Field(default=None, description="Page offset to fetch."),
    per_page: Optional[int] = Field(default=None, description="Number of results to return per page."),
    offset: Optional[int] = Field(default=None, description="Pad a number of results."),
) -> dict:
    """取得部落格所有文章"""
    params = {}
    if published is not None:
        params["published"] = published
    if pinned is not None:
        params["pinned"] = pinned
    if created_at_min is not None:
        params["created_at_min"] = created_at_min
    if created_at_max is not None:
        params["created_at_max"] = created_at_max
    if tag is not None:
        params["tag"] = tag
    if title is not None:
        params["title"] = title
    if author is not None:
        params["author"] = author
    if page is not None:
        params["page"] = page
    if per_page is not None:
        params["per_page"] = per_page
    if offset is not None:
        params["offset"] = offset
    result = api_get("blogs_articles", params=params or None, blog_id=blog_id)
    return extract_list(result)


@mcp.tool()
def get_blogs_articles_detail(
    blog_id: int = Field(description="部落格 ID"),
    article_id: int = Field(description="文章 ID"),
) -> dict:
    """以 ID 取得文章"""
    result = api_get("blogs_articles_detail", blog_id=blog_id, article_id=article_id)
    return extract_detail(result)


@mcp.tool()
def get_blogs_articles_tags(
    blog_id: int = Field(description="部落格 ID"),
    article_id: int = Field(description="文章 ID"),
) -> dict:
    """取得文章所有標籤"""
    result = api_get("blogs_articles_tags", blog_id=blog_id, article_id=article_id)
    return extract_list(result)


@mcp.tool()
def get_blogs_seo_meta_tags(
    blog_id: int = Field(description="部落格 ID"),
) -> dict:
    """取得部落格 SEO 標籤"""
    result = api_get("blogs_seo_meta_tags", blog_id=blog_id)
    return extract_list(result)

