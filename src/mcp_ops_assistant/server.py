from datetime import UTC, datetime

from mcp.server import MCPServer

from mcp_ops_assistant.models import CpuUsageResult


mcp = MCPServer("AI Operations Assistant")


@mcp.tool()
def get_cpu_usage() -> CpuUsageResult:
    """Return sample CPU data for testing the MCP integration.

    This tool does not measure the current machine's CPU.
    """
    return CpuUsageResult(
        target="demo-host",
        scope="host",
        data_source="sample",
        observed_at=datetime.now(UTC),
        usage_percent=25.0,
        sample_seconds=1.0,
    )
