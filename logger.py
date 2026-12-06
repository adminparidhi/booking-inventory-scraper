
import logging
import os


def setup_logger(config):
    log_folder = config["logs_folder"]
    os.makedirs(log_folder, exist_ok=True)

    log_file = os.path.join(
        log_folder, "scraper.log"
    )

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )

    return logging.getLogger("booking_scraper")
