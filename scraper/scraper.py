import pandas as pd
from datetime import datetime
from selenium import webdriver

from . import navigation as nav
from . import data_extractor as extractor
from . import data_saver as saver

def setup_driver(headless=False):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


def scrape_school_attendance(day, school_value, headless=False):
    driver = setup_driver(headless)
    
    current_date = datetime.now()
    date_str = f"{day:02d}/{current_date.month:02d}/{current_date.year}"
    
    try:
        nav.navigate_to_attendance_page(driver)
        nav.select_date(driver, day)
        nav.navigate_to_desired_schools(driver)
        nav.select_school(driver, school_value)
        
        all_employees = []
        
        for idx, (button_id, status_name) in enumerate(extractor.ATTENDANCE_STATUS_MAPPING.items()):
            print(f"→ Scraping {status_name}")
            employees = extractor.scrape_attendance_status(driver, button_id, status_name, date_str)
            all_employees.extend(employees)
            
            if idx < len(extractor.ATTENDANCE_STATUS_MAPPING) - 1:
                print("→ Going back")
                nav.navigate_back_and_refresh(driver)
        
        df = pd.DataFrame(all_employees)
        
        if not df.empty:
            column_order = ['school_id', 'school_name', 'employee_id', 
                          'employee_name', 'attendance_status', 'post', 'date']
            df = df[column_order]
        
        return df
        
    except Exception as e:
        print(f"Error scraping school attendance: {str(e)}")
        raise
    finally:
        driver.quit()
