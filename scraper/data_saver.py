import pandas as pd

def save_schools_to_csv(schools, output_file):
    df = pd.DataFrame(schools)
    df.to_csv(output_file, index=False)
    return df


def save_attendance_to_csv(employees, output_file):
    df = pd.DataFrame(employees)
    
    if not df.empty:
        column_order = ['school_id', 'school_name', 'employee_id', 
                      'employee_name', 'attendance_status', 'post', 'date']
        df = df[column_order]
        df.to_csv(output_file, index=False)
    
    return df


def combine_and_save(dataframes, output_file):
    if not dataframes:
        return pd.DataFrame()
    
    combined_df = pd.concat(dataframes, ignore_index=True)
    combined_df.to_csv(output_file, index=False)
    return combined_df
