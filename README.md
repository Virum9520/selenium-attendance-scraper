# Delhi Teacher Attendance Scraper using Selenium Web Driver

Web scraper for extracting teacher attendance data from Delhi Government Education Department website using Selenium.

## What It Does

**Pipeline Overview:**

1. **`main.py`** - Main execution script that orchestrates the entire scraping process

   - Reads school list from CSV
   - Loops through each school and initiates scraping
   - Saves data to individual Excel files
2. **`navigation.py`** - Handles all website navigation

   - Loads attendance page
   - Selects date
   - Navigates to school selection
   - Submits school forms
3. **`data_extractor.py`** - Extracts data from HTML tables

   - Clicks attendance status links (Present, OD, CL, Absent, etc.)
   - Parses employee tables
   - Extracts employee details (ID, name, post, status)
4. **`scraper.py`** - Main logic to manage 9 status links

   - Sets up Chrome WebDriver
   - Coordinates navigation and extraction
   - Handles all 9 attendance statuses per school
   - Returns structured DataFrames
5. **`data_saver.py`** - Saves data to files

   - Converts data to Excel format
   - Creates properly formatted output files

**Utility Script:**

- **`get_schools_data.py`** - Script to fetch complete list of all Delhi schools and save to CSV

## Quick Start

### 1. Install Dependencies

```bash
pip3 install -r requirements.txt
```

### 2. Configure Settings

Edit `config.py`:

```python
DAY = 15              # Day of the month (1-31)
NUM_SCHOOLS = 1       # Number of schools to scrape
SCHOOLS_CSV = 'schools_list.csv'
HEADLESS = False      # Run browser in background
```

### 3. Scrape Attendance Data

```bash
python3 main.py
```

## Output

Each school's data is saved as a separate Excel file:

**Filename format:** `{school_id}_{school_name}_day{day}.xlsx`

**Example:** `1001001_Sarvodaya_Bal_Vidyalaya_day15.xlsx`

**Columns:**

- `school_id` - School identification number
- `school_name` - Name of the school
- `employee_id` - Employee identification number
- `employee_name` - Name of the employee
- `attendance_status` - Present, OD, Half CL, CL, EL, Absent, Suspended, Other Leave, Vacation
- `post` - Employee position/designation
- `date` - Date of attendance record

## Configuration

Edit `config.py` to customize:

- **`DAY`** - Day of the month (1-31)
- **`NUM_SCHOOLS`** - Number of schools to scrape (1 for single, 10, 50, etc. for multiple)
- **`SCHOOLS_CSV`** - Path to schools list CSV file
- **`HEADLESS`** - Run browser in background (`True`/`False`)

## Project Structure

```
SEAS_Selenium/
├── scraper/              # Main scraper package
│   ├── __init__.py   
│   ├── navigation.py     # Website navigation
│   ├── data_extractor.py # Data extraction logic
│   ├── data_saver.py     # CSV/Excel saving functions
│   └── scraper.py        # scraping per school

├── config.py             # Configuration settings
├── main.py               # Main script - scrape attendance

├── get_schools_data.py   # Get list of all schools (optional)
├── schools_list.csv      # All schools list
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Requirements

- Python 3.8+
- Chrome browser
- `selenium>=4.15.2`
- `pandas>=2.2.0`
- `openpyxl>=3.1.0`

## Notes

- **Google Chrome Required** - Selenium automatically manages ChromeDriver
- **Internet Connection** - Required to access edudel.nic.in
