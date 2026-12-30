import os
import unittest
from unittest.mock import AsyncMock, patch

os.environ.setdefault("GROQ_API_KEY", "test-key")

import mcp_client


class FakeTool:
    def __init__(self):
        self.args = None

    async def ainvoke(self, args):
        self.args = args
        return "ok"


class McpClientTests(unittest.IsolatedAsyncioTestCase):
    async def test_aviation_call_passes_tool_arguments(self):
        tool = FakeTool()
        with (
            patch.object(mcp_client, "initialize_mcp", new=AsyncMock()),
            patch.dict(mcp_client.aviation_tools, {"list_airports": tool}),
        ):
            result = await mcp_client.aviation_mcp_call(
                "list_airports", {"search": "SFO"}
            )

        self.assertEqual(result, "ok")
        self.assertEqual(tool.args, {"search": "SFO"})

    async def test_unknown_aviation_tool_raises_lookup_error(self):
        with (
            patch.object(mcp_client, "initialize_mcp", new=AsyncMock()),
            patch.dict(mcp_client.aviation_tools, {}, clear=True),
            self.assertRaisesRegex(LookupError, "missing_tool"),
        ):
            await mcp_client.aviation_mcp_call("missing_tool")


if __name__ == "__main__":
    unittest.main()
