# Code for ETL operations on Banks Market Capitalization data

# Importing the required libraries
from bs4 import BeautifulSoup
import requests
import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime


# Task 1: Logging function
def log_progress(message):
    '''This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing.'''

    timestamp_format = '%Y-%m-%d %H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)

    with open("code_log.txt", "a") as f:
        f.write(timestamp + " : " + message + "\n")


# Task 2: Extract function
def extract(url, table_attribs):
    '''This function extracts the required information from the website
    and saves it to a dataframe. The function returns the dataframe.'''

    page = requests.get(url).text
    data = BeautifulSoup(page, "html.parser")

    df = pd.DataFrame(columns=table_attribs)

    tables = data.find_all("table")
    rows = tables[0].find_all("tr")

    for row in rows:
        col = row.find_all("td")

        if len(col) != 0:
            try:
                name = col[1].text.strip()
                market_cap = col[2].text.strip()
                market_cap = market_cap.replace("\n", "")

                data_dict = {
                    "Name": name,
                    "MC_USD_Billion": float(market_cap)
                }

                df.loc[len(df)] = data_dict

            except:
                pass

    return df


# Task 3: Transform function
def transform(df, exchange_rate_csv):
    '''This function accesses the CSV file for exchange rate information,
    converts it to a dictionary, and adds three columns to the dataframe
    for GBP, EUR, and INR market capitalization values.'''

    exchange_rate_df = pd.read_csv(exchange_rate_csv)
    exchange_rate = exchange_rate_df.set_index("Currency").to_dict()["Rate"]

    gbp_rate = float(exchange_rate["GBP"])
    eur_rate = float(exchange_rate["EUR"])
    inr_rate = float(exchange_rate["INR"])

    df["MC_GBP_Billion"] = [np.round(x * gbp_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_EUR_Billion"] = [np.round(x * eur_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_INR_Billion"] = [np.round(x * inr_rate, 2) for x in df["MC_USD_Billion"]]

    return df


# Task 4: Load to CSV function
def load_to_csv(df, output_path):
    '''This function saves the final dataframe as a CSV file.
    Function returns nothing.'''

    df.to_csv(output_path, index=False)


# Task 5: Load to database function
def load_to_db(df, sql_connection, table_name):
    '''This function saves the final dataframe to a database table.
    Function returns nothing.'''

    df.to_sql(table_name, sql_connection, if_exists="replace", index=False)


# Task 6: Run query function
def run_query(query_statement, sql_connection):
    '''This function runs the query on the database table and prints the output.
    Function returns nothing.'''

    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)


# Main code

url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"

exchange_rate_csv = "exchange_rate.csv"

table_attribs = ["Name", "MC_USD_Billion"]

output_csv_path = "./Largest_banks_data.csv"

db_name = "Banks.db"

table_name = "Largest_banks"


# Task 1 log entry
log_progress("Preliminaries complete. Initiating ETL process")


# Task 2 function call
df = extract(url, table_attribs)

# Use this print for Task 2 output screenshot if needed
# print(df)

log_progress("Data extraction complete. Initiating Transformation process")


# Task 3 function call
df = transform(df, exchange_rate_csv)

# Use these prints for Task 3 output screenshot and quiz value if needed
print(df)

log_progress("Data transformation complete. Initiating Loading process")


# Task 4 function call
load_to_csv(df, output_csv_path)

log_progress("Data saved to CSV file")


# Task 5 SQLite connection and database loading
sql_connection = sqlite3.connect(db_name)

log_progress("SQL Connection initiated")


load_to_db(df, sql_connection, table_name)

log_progress("Data loaded to Database as a table, Executing queries")


# Task 6 SQL queries

query_statement = f"SELECT * FROM {table_name}"
run_query(query_statement, sql_connection)


query_statement = f"SELECT AVG(MC_GBP_Billion) FROM {table_name}"
run_query(query_statement, sql_connection)


query_statement = f"SELECT Name FROM {table_name} LIMIT 5"
run_query(query_statement, sql_connection)


log_progress("Process Complete")


# Task 7 close connection and final log
sql_connection.close()

log_progress("Server Connection closed")