import pandas as pd 
import os
from sqlalchemy import create_engine
import logging 
import time

# Ensure the logs directory exists
os.makedirs("logs", exist_ok=True)

# Logging setup
logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# Create DB engine
engine = create_engine('sqlite:///inventory_data.db')

# Function to ingest a DataFrame into SQL
def ingest_db(df, table_name, engine):
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)

# Function to load CSVs and ingest them
def load_raw_data():
    '''This function will load the CSVs as DataFrames and ingest them into the database.'''
    start = time.time()

    for file in os.listdir('data'):
        if file.endswith('.csv'):
            df = pd.read_csv('data/' + file)
            logging.info(f'Ingesting {file} into database')
            ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60
    logging.info('Ingestion Complete')
    logging.info(f'Total Time taken: {total_time:.2f} minutes')

# Entry point
if __name__ == '__main__':
    load_raw_data()
