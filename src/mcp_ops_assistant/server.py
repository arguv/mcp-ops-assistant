from mcp.server import MCPServer

from mcp_ops_assistant.collectors import collect_cpu_usage
from mcp_ops_assistant.models import CpuUsageResult


mcp = MCPServer("AI Operations Assistant")


@mcp.tool()
def get_cpu_usage() -> CpuUsageResult:
    """Measure overall CPU utilization on the local host over one second."""
    return collect_cpu_usage()