
# Booking.com Room Inventory Scraper

## 1. Project Overview

This project is a Python-based web scraper that collects publicly visible room availability and price information from Booking.com for a selected hotel in Tapovan, Rishikesh.

The scraper checks room availability for 30 different check-in dates and saves the collected information in CSV format.

## 2. Property Details

- **Hotel Name:** Sitara Premium Gangotri Palace
- **Location:** Tapovan, Rishikesh, India
- **Website:** https://www.booking.com/hotel/in/gangotri-rishikesh.en-gb.html

## 3. Technologies Used

- Python 3
- Playwright
- PyYAML
- CSV
- Logging

## 4. Project Structure

```text
booking_inventory_wraper/
│
├── main.py
├── config.yaml
├── config_reader.py
├── date_handler.py
├── browser.py
├── scraper.py
├── csv_handler.py
├── logger.py
├── test_sold_out.py
├── requirements.txt
├── README.md
│
├── output/
└── logs/
```

## 5. Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Install Playwright browser:

```bash
playwright install chromium
```

## 6. Configuration

All search settings are stored in `config.yaml`.

The configuration includes:

- Hotel URL
- Check-in start date
- Number of dates to scrape
- Number of nights
- Adults and children
- Number of rooms
- Currency
- Page loading delay
- Maximum retries

## 7. How to Run

Run the scraper using:

```bash
python main.py --config config.yaml
```

The browser opens and searches the selected property for the configured dates.

## 8. Output

The scraper generates a CSV file inside the `output` folder.

The generated filename follows this format:

`gangotri_inventory_YYYYMMDD_HHMM.csv`

The CSV contains:

- Scrape timestamp
- Check-in date
- Check-out date
- Room category
- Rooms available
- Availability source
- Minimum price in INR
- Status
- Room type ID
- Scarcity message
- Rate plan count
- Error details

## 9. Availability Detection and Limitations

The scraper uses two publicly visible availability indicators:

1. **Scarcity Message:** Messages such as "We have 4 left" are used to identify the visible number of available rooms.
2. **Room Selector:** When a scarcity message is unavailable, the maximum selectable quantity in the room selector is recorded.

The room selector quantity may be capped by Booking.com and should not be treated as the hotel's exact total inventory.

The scraper collects publicly displayed information only. It does not access private user data or bypass CAPTCHA or bot protection.

## 10. Error Handling

Failed dates are retried up to the configured maximum number of attempts.

Errors are recorded in the log file.

The scraper attempts to continue with other dates if an individual date fails.

CAPTCHA or bot protection detection causes the scraper to stop.

## 11. Testing

A separate test file `test_sold_out.py` is included to verify the sold-out record format.

Run the test using:

```bash
python test_sold_out.py
```

Expected output:

```text
Sold-out test passed!
```

Note: This is a sample test record. It does not represent actual sold-out availability on Booking.com.

## 12. Logs

Execution logs are saved in the `logs` folder.

## 13. Conclusion

This project automates the collection of publicly visible hotel room availability and pricing information from Booking.com for multiple dates and stores the results in CSV format.
