# Contributing to mcp-cyberbiz

## Development Setup

```bash
pip install mcp requests pydantic pytest
```

## Adding Write Tools

Write tools (POST/PUT/DELETE) follow the same pattern as query tools. Refer to `_spec/api-tools-list.md` for the full endpoint inventory.

1. Add the endpoint key to `config/settings.py` `ENDPOINTS` dict
2. Create the tool function in the appropriate `tools/{domain}_tools.py`
3. Use `api_post()`, `api_put()`, or `api_delete()` from `tools/base_tool.py`
4. Add mock test in `_tests/test_tools_mock.py`

## Code Style

- Sync functions only (`def`, not `async def`)
- Parameters with `pydantic.Field(description=...)`
- Return `dict`: list → `{"data": [...], "_meta": {"total": N}}`, error → `{"error": msg, "code": N}`
- Never raise exceptions from tool functions
- One tool = one API call (atomic)

## Running Tests

```bash
python3 -m pytest _tests/ -v
```
