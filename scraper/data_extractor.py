import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ATTENDANCE_STATUS_MAPPING = {
    'lkbschpresent': 'Present',
    'lkbschod': 'OD',
    'lkbschhalfcl': 'Half CL',
    'lkbschcl': 'CL',
    'lkbschel': 'EL',
    'lkbschabsent': 'Absent',
    'lkbschsuspended': 'Suspended',
    'lkbschol': 'Other Leave',
    'lkbschvacation': 'Vacation'
}


def scrape_attendance_status(driver, button_id, status_name, date):
    try:
        detail_link = driver.find_element(By.ID, button_id)
        detail_link.click()
        time.sleep(2)
        
        table = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//table//table"))
        )
        
        rows = table.find_elements(By.TAG_NAME, "tr")[1:]
        
        employees = []
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) >= 6:
                employee_data = {
                    'school_id': cells[1].text.strip(),
                    'school_name': cells[2].text.strip(),
                    'employee_id': cells[3].text.strip(),
                    'employee_name': cells[4].text.strip(),
                    'post': cells[5].text.strip(),
                    'attendance_status': status_name,
                    'date': date
                }
                employees.append(employee_data)
        
        return employees
        
    except Exception as e:
        return []
