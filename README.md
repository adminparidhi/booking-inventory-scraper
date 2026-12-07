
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

## 13. Assignment Questions and Answers

### 1. How did you find the number of rooms available, and why did you choose that method?

I used Booking.com's publicly visible room availability information. When a scarcity message such as "We have 4 left" was displayed, I extracted that number. Otherwise, I used the maximum selectable quantity from the room selector. This approach was chosen because Booking.com displays room information dynamically.

### 2. In which cases could your rooms_available number be wrong? How would someone spot it?

The number may be inaccurate because Booking.com can limit the quantity shown in the room selector. Availability can also change when another customer books a room. Someone can verify the result by comparing it with the live Booking.com page for the same dates and occupancy.

### 3. What would break first if Booking.com changed its page, and how would you make that easier to fix?

The room selectors, room names, price elements and availability message selectors could change. I would make the selectors easier to update by keeping the scraping logic organized in a separate file and testing it against saved page data.

### 4. If you ran this every day for a month, how could the CSVs show that a room was booked?

I would compare the room availability for the same room category and stay date across consecutive daily CSV files. A decrease in the available room count could indicate a booking, although it could also result from inventory changes or cancellations.

### 5. How would you change the design to cover 50 hotels instead of one?

I would store multiple hotel names and Booking.com URLs in a configuration file. The scraper could then process each hotel separately, use the same availability extraction logic and save the results with a hotel identifier.

### 6. What assumptions did you make, and what would you do with one more day?

I assumed that publicly displayed scarcity messages and room selector quantities are useful indicators of available rooms, although they may not show exact inventory. The original Hotel Shiv Vilas listing could not be found, so I selected Sitara Premium Gangotri Palace in Tapovan after receiving permission to choose another hotel. With one more day, I would investigate the available network responses, improve sold-out detection, add more automated tests and validate the CSV data.

## 14. Conclusion

This project automates the collection of publicly visible hotel room availability and pricing information from Booking.com for multiple dates and stores the results in CSV format.
