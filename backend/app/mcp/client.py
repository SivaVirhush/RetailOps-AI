import json
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


BACKEND_DIR = Path(__file__).resolve().parents[2]


def _text_from_result(result: Any) -> str:
    parts: list[str] = []
    for content in result.content:
        text = getattr(content, "text", None)
        if text is not None:
            parts.append(text)
    return "\n".join(parts)


@asynccontextmanager
async def retail_mcp_session() -> AsyncIterator[ClientSession]:
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.mcp.retail_server"],
        cwd=str(BACKEND_DIR),
    )
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            yield session


class RetailMCPClient:
    async def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> Any:
        async with retail_mcp_session() as session:
            result = await session.call_tool(name, arguments or {})
        raw = _text_from_result(result)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return raw
