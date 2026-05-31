"""FastMCP server exposing Blackprint geospatial tools."""

from __future__ import annotations

from typing import Any

from fastmcp import FastMCP

from app.backend_client import BackendClient
from app.mcp.registry import TOOL_BY_NAME, execute_tool

mcp = FastMCP("blackprint-geospatial")


def _register_tools() -> None:
    for name, spec in TOOL_BY_NAME.items():

        def _make_tool(tool_name: str = name, tool_description: str = spec.description):
            @mcp.tool(name=tool_name, description=tool_description)
            def _tool(**kwargs: Any) -> dict[str, Any]:
                token = kwargs.pop("_auth_token", "")
                client = BackendClient(auth_token=token)
                try:
                    return execute_tool(client, tool_name, kwargs)
                finally:
                    client.close()

            return _tool

        _make_tool()


_register_tools()
