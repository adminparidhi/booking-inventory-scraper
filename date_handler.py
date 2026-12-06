
from datetime import datetime, timedelta


def generate_dates(config):
    start_date = datetime.strptime(
        config["checkin_start"], "%Y-%m-%d"
    )

    dates = []

    for i in range(config["days_to_scrape"]):
        checkin = start_date + timedelta(days=i)

        checkout = checkin + timedelta(
            days=config["nights"]
        )

        dates.append({
            "checkin": checkin.strftime("%Y-%m-%d"),
            "checkout": checkout.strftime("%Y-%m-%d")
        })

    return dates
