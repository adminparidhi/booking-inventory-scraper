import re
from urllib.parse import urlencode
def build_search_url(config, checkin, checkout):
    params = {
        "checkin": checkin,
        "checkout": checkout,
        "group_adults": config["adults"],
        "group_children": config["children"],
        "no_rooms": config["rooms"],
        "selected_currency": config["currency"],
        "lang": config["language"]
    }

    separator = "&" if "?" in config["property_url"] else "?"
    return config["property_url"] + separator + urlencode(params)


def get_number(text):
    match = re.search(r"\d+", text)
    return int(match.group()) if match else None


def get_price(text):
    numbers = re.sub(r"[^\d]", "", text)
    return int(numbers) if numbers else None


def scrape_one_date(page, config, checkin, checkout, logger):
    url = build_search_url(config, checkin, checkout)

    logger.info("Opening page for %s", checkin)
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    logger.info("Opened URL: %s", page.url)
    page.wait_for_timeout(4000)

    page_text = page.locator("body").inner_text().lower()

    # Check CAPTCHA
    if "captcha" in page_text or "verify you are human" in page_text:
        raise RuntimeError("Bot protection or CAPTCHA detected")

    # Check sold-out message
    sold_out_messages = [
        "no rooms available",
        "sold out",
        "no availability"
    ]

    if any(message in page_text for message in sold_out_messages):
        logger.info("Sold out detected for %s", checkin)
        return [{
            "checkin_date": checkin,
            "checkout_date": checkout,
            "room_category": "",
            "rooms_available": 0,
            "availability_source": "sold_out_message",
            "min_price_inr": "",
            "status": "sold_out",
            "room_type_id": "",
            "scarcity_message": "No availability message shown",
            "is_capped": "",
            "rate_plan_count": 0,
            "error_detail": ""
        }]
    if "captcha" in page_text or "verify you are human" in page_text:
        raise RuntimeError("Bot protection or CAPTCHA detected")

    results = []
    current_room = None
    current_room_id = ""

    rows = page.locator("tr.js-rt-block-row")

    logger.info("Room rows found: %s", rows.count())

    for i in range(rows.count()):
        row = rows.nth(i)

        room_link = row.locator("a.hprt-roomtype-link")

        if room_link.count() > 0:
            current_room = room_link.first.inner_text().strip()
            current_room_id = (
                room_link.first.get_attribute("data-room-id") or ""
            )

        if not current_room:
            continue

        # Check scarcity message first
        scarcity = row.locator(".only_x_left")
        scarcity_message = ""
        rooms_available = None
        availability_source = ""

        if scarcity.count() > 0:
            scarcity_message = scarcity.first.inner_text().strip()
            rooms_available = get_number(scarcity_message)
            availability_source = "scarcity_message"

        # If scarcity message is absent, check dropdown options
        else:
            dropdown = row.locator("select.hprt-nos-select")

            if dropdown.count() > 0:
                options = dropdown.first.locator("option")
                available_options = []

                for j in range(options.count()):
                    value = options.nth(j).get_attribute("value")
                    number = get_number(value or "")

                    if number is not None and number > 0:
                        available_options.append(number)

                if available_options:
                    rooms_available = max(available_options)
                    availability_source = "room_selector"

        # Read price
        price_element = row.locator(".bui-price-display__value")

        if price_element.count() > 0:
            price_text = price_element.first.inner_text()
        else:
            price_text = row.get_attribute("data-hotel-rounded-price") or ""

        price = get_price(price_text)

        if price is None:
            continue

        results.append({
            "checkin_date": checkin,
            "checkout_date": checkout,
            "room_category": current_room,
            "rooms_available": (
                rooms_available if rooms_available is not None else ""
            ),
            "availability_source": availability_source,
            "min_price_inr": price,
            "status": "ok",
            "room_type_id": current_room_id,
            "scarcity_message": scarcity_message,
            "is_capped": "",
            "rate_plan_count": 1,
            "error_detail": ""
        })

    # Group rows by room category
    grouped = {}

    for item in results:
        name = item["room_category"]

        if name not in grouped:
            grouped[name] = item.copy()

        else:
            grouped[name]["min_price_inr"] = min(
                grouped[name]["min_price_inr"],
                item["min_price_inr"]
            )
            grouped[name]["rate_plan_count"] += 1

    final_results = list(grouped.values())

    if not final_results:
        logger.warning("No room categories found for %s", checkin)

    return final_results


def scrape_rooms(page, config, dates, logger):
    all_results = []

    for date_info in dates:
        checkin = date_info["checkin"]
        checkout = date_info["checkout"]

        for attempt in range(1, config["max_retries"] + 1):
            try:
                date_results = scrape_one_date(
                    page, config, checkin, checkout, logger
                )

                if date_results:
                    all_results.extend(date_results)
                else:
                    all_results.append({
                        "checkin_date": checkin,
                        "checkout_date": checkout,
                        "status": "no_rooms_listed",
                        "error_detail": "No room categories found"
                    })

                break

            except Exception as error:
                logger.exception(
                    "Attempt %s failed for %s", attempt, checkin
                )

                if "CAPTCHA" in str(error).upper() or \
                   "BOT PROTECTION" in str(error).upper():

                    all_results.append({
                        "checkin_date": checkin,
                        "checkout_date": checkout,
                        "status": "error",
                        "error_detail": str(error)
                    })
                    return all_results

                if attempt == config["max_retries"]:
                    all_results.append({
                        "checkin_date": checkin,
                        "checkout_date": checkout,
                        "status": "error",
                        "error_detail": str(error)
                    })
                else:
                    page.wait_for_timeout(
                        config["page_load_delay"] * 1000
                    )

        page.wait_for_timeout(config["page_load_delay"] * 1000)

    return all_results

