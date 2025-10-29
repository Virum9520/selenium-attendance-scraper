import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from config import DAY, HEADLESS
from scraper.scraper import setup_driver
from scraper import navigation as nav


def get_available_schools(driver):
    school_select = Select(WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "ddlSchool"))
    ))
    
    schools = []
    for option in school_select.options:
        value = option.get_attribute('value')
        text = option.text.strip()
        
        if not value or not text or text.lower() == 'select':
            continue
        
        if '-' in text:
            school_id = text.split('-')[0].strip()
            school_name = '-'.join(text.split('-')[1:]).strip()
            schools.append({
                'value': value,
                'school_id': school_id,
                'school_name': school_name
            })
        else:
            schools.append({
                'value': value,
                'school_id': value,
                'school_name': text
            })
    
    return schools


def get_schools_list(day, output_file=None, headless=False):
    driver = setup_driver(headless)
    
    try:
        nav.navigate_to_attendance_page(driver)
        nav.select_date(driver, day)
        nav.navigate_to_desired_schools(driver)
        
        schools = get_available_schools(driver)
        
        if output_file:
            df = pd.DataFrame(schools)
            df.to_csv(output_file, index=False)
        else:
            df = pd.DataFrame(schools)
        
        return df
        
    except Exception as e:
        print(f"Error getting schools list: {str(e)}")
        raise
    finally:
        driver.quit()


def main():
    print("Fetching schools list...")
    schools_df = get_schools_list(day=DAY, output_file='schools_list.csv', headless=HEADLESS)
    
    print(f"\n✓ Found {len(schools_df)} schools")
    print(f"✓ Saved to: schools_list.csv")
    print("\nNext: Run 'python3 main.py' to scrape attendance data")

main()
