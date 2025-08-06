from etl.extract import extract_from_csv
from etl.transform import transform
from etl.load import load_to_postgres

def run_etl():
    df_raw=extract_from_csv('data/orders.csv')
    print("Data Extracted")
    print(df_raw)
    
    df_clean=transform(df_raw)
    print("Data transformed")
    print(df_clean)
    
    load_to_postgres(df_clean)
    print("Data loaded to PostfreSQL")
    
if __name__=="__main__":
    run_etl()