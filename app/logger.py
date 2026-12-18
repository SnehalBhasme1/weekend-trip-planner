import logging
from datetime import datetime
from functools import wraps
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    force=True
)

logger = logging.getLogger("trip_planner")


def log_node(func):
    @wraps(func)
    def wrapper(state):
        node_name = func.__name__
        logger.info("Node started: %s", node_name)

        try:
            result = func(state)
            logger.info("Node completed: %s", node_name)
            return result
        except Exception:
            logger.exception("Node failed: %s", node_name)
            raise

    return wrapper


def audit_approval(decision):
    with open("logs/audit.log", "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now().isoformat()} | USER_{decision}\n"
        )

    logger.info("User decision recorded: %s", decision)
