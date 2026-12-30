import socket
from datetime import UTC, datetime

import psutil

from mcp_ops_assistant.models import CpuUsageResult


SAMPLE_SECONDS = 1.0


def collect_cpu_usage() -> CpuUsageResult:
    """Measure overall CPU utilization on the local Linux host."""
    usage_percent = psutil.cpu_percent(
        interval=SAMPLE_SECONDS,
        percpu=False,
    )

    return CpuUsageResult(
        target=socket.gethostname(),
        scope="host",
        data_source="live",
        observed_at=datetime.now(UTC),
        usage_percent=usage_percent,
        sample_seconds=SAMPLE_SECONDS,
    )
