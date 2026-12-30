# AI Operations Assistant

A local MCP server for infrastructure diagnostics.

Planned capabilities:
- Server status
- CPU and memory measurements
- Service health checks
- Application logs
- Diagnostic history in PostgreSQL

## Check CPU usage

From the project directory:

```bash
uv run python scripts/check_cpu.py
```

The client starts the MCP server, requests a one-second CPU measurement,
prints the result, and stops the server.
