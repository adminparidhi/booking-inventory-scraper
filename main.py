import argparse
import logging
from config_reader import load_config
from date_handler import generate_dates
from logger import setup_logger
from browser import start_browser, close_browser
from scraper import scrape_rooms
from csv_handler import save_results


def main():
    parser = argparse.ArgumentParser(
        description="Booking.com Room Inventory Scraper"
    )

    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Configuration file path"
    )

    args = parser.parse_args()

    config = load_config(args.config)
    logger = setup_logger(config)

    logger.info("Scraper started")

    if not config.get("property_url"):
        raise ValueError(
            "Please add the Booking.com property URL in config.yaml"
        )

    dates = generate_dates(config)

    logger.info("Total dates to scrape: %s", len(dates))

    playwright = None
    browser = None

    try:
        playwright, browser, page = start_browser()

        results = scrape_rooms(
            page, config, dates, logger
        )

        daily_path, master_path = save_results(
            results, config
        )
        print("Daily CSV:", daily_path)
        print("Master CSV:", master_path)

        logger.info("Daily CSV saved: %s", daily_path)
        logger.info("Master CSV saved: %s", master_path)

    except Exception:
        logger.exception("Scraper failed")
        raise

    finally:
        if browser and playwright:
         input("Press Enter to close browser...")
        close_browser(playwright, browser)

    logger.info("Scraper finished")

if __name__ == "__main__":
    main()


