import csv
import os
from datetime import datetime
from zoneinfo import ZoneInfo


COLUMNS = [
    "scrape_timestamp",
    "checkin_date",
    "checkout_date",
    "room_category",
    "rooms_available",
    "availability_source",
    "min_price_inr",
    "status",
    "room_type_id",
    "scarcity_message",
    "is_capped",
    "rate_plan_count",
    "error_detail"
]


def save_results(results, config):
    output_folder = config["output_folder"]
    os.makedirs(output_folder, exist_ok=True)

    timestamp = datetime.now(
        ZoneInfo("Asia/Kolkata")
    )

    timestamp_text = timestamp.isoformat()

    filename = (
        "gangotri_inventory_"
        + timestamp.strftime("%Y%m%d_%H%M")
        + ".csv"
    )

    daily_path = os.path.join(output_folder, filename)
    master_path = os.path.join(
        output_folder, "master_inventory.csv"
    )

    rows = []

    for result in results:
        row = {
            "scrape_timestamp": timestamp_text,
            "checkin_date": result.get("checkin_date", ""),
            "checkout_date": result.get("checkout_date", ""),
            "room_category": result.get("room_category", ""),
            "rooms_available": result.get("rooms_available", ""),
            "availability_source": result.get("availability_source", ""),
            "min_price_inr": result.get("min_price_inr", ""),
            "status": result.get("status", "error"),
            "room_type_id": result.get("room_type_id", ""),
            "scarcity_message": result.get("scarcity_message", ""),
            "is_capped": result.get("is_capped", ""),
            "rate_plan_count": result.get("rate_plan_count", ""),
            "error_detail": result.get("error_detail", "")
        }

        rows.append(row)

    with open(
        daily_path, "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    master_exists = os.path.exists(master_path)

    with open(
        master_path, "a", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)

        if not master_exists:
            writer.writeheader()

        writer.writerows(rows)

    return daily_path, master_path
