import logging
import sys

from mcp_ops_assistant.server import mcp


logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
        stream=sys.stderr,
    )

    logger.info("Starting AI Operations Assistant over stdio")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()