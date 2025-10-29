import pandas as pd
import time
from scraper.scraper import scrape_school_attendance
from config import DAY, NUM_SCHOOLS, SCHOOLS_CSV, HEADLESS


def main():
    start_time = time.time()
    
    try:
        schools_df = pd.read_csv(SCHOOLS_CSV)
    except FileNotFoundError:
        print(f"Error: {SCHOOLS_CSV} not found! Please run 'python3 get_schools_data.py' first.")
        return
    
    schools_to_scrape = schools_df.head(NUM_SCHOOLS)
    
    for idx, school in schools_to_scrape.iterrows():
        school_value = school['value']
        school_id = school['school_id']
        school_name = school['school_name']
        
        try:
            df = scrape_school_attendance(
                day=DAY,
                school_value=school_value,
                headless=HEADLESS
            )
            
            if not df.empty:
                clean_name = school_name.replace('/', '_').replace('\\', '_').replace(' ', '_')
                output_file = f"{school_id}_{clean_name}_day{DAY}.xlsx"
                df.to_excel(output_file, index=False, engine='openpyxl')
                print(f"File saved to {output_file}")
                
        except Exception as e:
            print(f"Error: {str(e)}")
            continue
    
    total_time = time.time() - start_time
    print(f"\nTotal time: {total_time:.1f}s")

if __name__ == "__main__":
    main()

