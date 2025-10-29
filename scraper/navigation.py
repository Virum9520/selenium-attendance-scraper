import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

BASE_URL = "http://edudel.nic.in/edu/attendancereport.html"

def navigate_to_attendance_page(driver):
    print("→ Loading attendance page")
    driver.get(BASE_URL)
    time.sleep(2)
    
    employee_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'frmAttendanceFirstPageHome')]"))
    )
    employee_link.click()
    time.sleep(2)

def select_date(driver, day):
    if not 1 <= day <= 31:
        raise ValueError("Day must be between 1 and 31")
    
    print(f"→ Selecting day {day}")
    day_select = Select(WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "select"))
    ))
    day_select.select_by_value(str(day))
    
    next_button = driver.find_element(By.ID, "btnNext")
    next_button.click()
    time.sleep(2)


def navigate_to_desired_schools(driver):
    print("→ Navigating to Desired Schools")
    desired_schools_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Desired Schools"))
    )
    desired_schools_link.click()
    time.sleep(2)


def select_school(driver, school_value):
    print(f"→ Selecting school {school_value}")
    school_select = Select(driver.find_element(By.ID, "ddlSchool"))
    school_select.select_by_value(str(school_value))
    
    submit_button = None
    selectors = [
        (By.ID, "btnSubmit"),
        (By.ID, "Button1"),
        (By.XPATH, "//input[@type='submit' and @value='Submit']"),
        (By.XPATH, "//input[@value='Submit']"),
        (By.XPATH, "//input[contains(@value, 'Submit')]"),
        (By.NAME, "btnSubmit"),
    ]
    
    for by, value in selectors:
        try:
            submit_button = driver.find_element(by, value)
            break
        except:
            continue
    
    if submit_button:
        submit_button.click()
        time.sleep(2)


def navigate_back_and_refresh(driver):
    driver.back()
    time.sleep(1)
    driver.refresh()
    time.sleep(2)
