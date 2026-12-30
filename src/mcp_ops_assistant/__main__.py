import logging
import sys


logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
        stream=sys.stderr,
    )

    logger.info("AI Operations Assistant setup complete")


if __name__ == "__main__":
    main()
