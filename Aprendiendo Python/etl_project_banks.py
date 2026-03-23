# Code for ETL operations on Country-GDP data

# Importing the required libraries
import requests
import sqlite3
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from datetime import datetime

url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
exchange_rate_path = 'exchange_rate.csv'
db_name = 'Banks.db'
table_name = 'Largest_banks'
csv_path = './Largest_banks_data.csv'
log_file = 'code_log.txt'
table_attribs = ["Name", "MC_USD_Billion"]

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_file, "a") as f:
        f.write(timestamp + ' : ' + message + '\n')

def extract(url, table_attribs):
    df = pd.DataFrame(columns=table_attribs)
    html_page = requests.get(url).text
    data = BeautifulSoup(html_page, 'html.parser')
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    for row in rows:
        col = row.find_all('td')
        if len(col) != 0:
            data_dict = {
                "Name": col[1].find_all('a')[1].contents[0],
                "MC_USD_Billion": float(col[2].contents[0].strip())
            }
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)
    return df

def transform(df, csv_path):
    exchange_rate = pd.read_csv(csv_path, index_col=0).to_dict()['Rate']
    df['MC_GBP_Billion'] = np.round(df['MC_USD_Billion'] * exchange_rate['GBP'], 2)
    df['MC_EUR_Billion'] = np.round(df['MC_USD_Billion'] * exchange_rate['EUR'], 2)
    df['MC_INR_Billion'] = np.round(df['MC_USD_Billion'] * exchange_rate['INR'], 2)
    return df

def load_to_csv(df, output_path):
    df.to_csv(output_path)

def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)

def run_query(query_statement, sql_connection):
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)

log_progress("Preliminares completos. Iniciando proceso ETL.")

log_progress("Iniciando extracción de datos.")
df = extract(url, table_attribs)
log_progress("Extracción de datos completa.")

log_progress("Iniciando transformación de datos.")
df = transform(df, exchange_rate_path)
log_progress("Transformación de datos completa.")

log_progress("Cargando datos en CSV.")
load_to_csv(df, csv_path)
log_progress("Datos guardados en CSV.")

log_progress("Iniciando conexión SQL.")
sql_connection = sqlite3.connect(db_name)
log_progress("Conexión SQL iniciada.")

log_progress("Cargando datos en base de datos.")
load_to_db(df, sql_connection, table_name)
log_progress("Datos cargados en base de datos.")

run_query(f"SELECT Name, MC_GBP_Billion FROM {table_name} LIMIT 5", sql_connection)
run_query(f"SELECT Name, MC_EUR_Billion FROM {table_name} LIMIT 5", sql_connection)
run_query(f"SELECT Name, MC_INR_Billion FROM {table_name} LIMIT 5", sql_connection)
log_progress("Proceso completo.")

sql_connection.close()