# Banks Market Capitalization ETL Project

This project uses Python to perform ETL operations on data about the largest banks in the world by market capitalization.

The project extracts bank market capitalization data from a webpage, transforms the data by converting market capitalization values from USD to GBP, EUR, and INR, and then loads the processed data into both a CSV file and a SQLite database.

## Project Description

The goal of this project is to practice the complete ETL process:

- Extracting data from a webpage
- Parsing HTML using BeautifulSoup
- Transforming data with Pandas and NumPy
- Reading exchange rate data from a CSV file
- Saving processed data to a CSV file
- Loading processed data into a SQLite database
- Running SQL queries on the database
- Logging progress at each stage of the ETL process

## Project Scenario

A multinational company needs a list of the top 10 largest banks in the world ranked by market capitalization in billion USD.

The company also needs the market capitalization values converted into different currencies for offices in different countries:

- GBP for the London office
- EUR for the Berlin office
- INR for the New Delhi office

The final transformed data is saved locally as a CSV file and also stored in a SQLite database table.

## Technologies Used

- Python
- BeautifulSoup
- Requests
- Pandas
- NumPy
- SQLite3
- Datetime

## Files in This Project

```text
banks_project.py
exchange_rate.csv
README.md
The script also creates the following output files after execution:
Largest_banks_data.csv
Banks.db
code_log.txt
Dataset Sources
The bank data is extracted from an archived Wikipedia page:
https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks
The exchange rate data is provided in a CSV file:
exchange_rate.csv
Table Attributes
After extraction, the dataframe contains:
Name
MC_USD_Billion
After transformation, the final dataframe contains:
Name
MC_USD_Billion
MC_GBP_Billion
MC_EUR_Billion
MC_INR_Billion
ETL Process
1. Extract
The extract() function sends a request to the webpage, parses the HTML using BeautifulSoup, finds the required table under the heading By market capitalization, and extracts the bank names and market capitalization values.
def extract(url, table_attribs):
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
2. Transform
The transform() function reads the exchange rate CSV file, converts the exchange rate information into a dictionary, and adds three new columns for GBP, EUR, and INR market capitalization values.
The converted values are rounded to 2 decimal places.
def transform(df, exchange_rate_csv):
    exchange_rate_df = pd.read_csv(exchange_rate_csv)
    exchange_rate = exchange_rate_df.set_index("Currency").to_dict()["Rate"]

    gbp_rate = float(exchange_rate["GBP"])
    eur_rate = float(exchange_rate["EUR"])
    inr_rate = float(exchange_rate["INR"])

    df["MC_GBP_Billion"] = [np.round(x * gbp_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_EUR_Billion"] = [np.round(x * eur_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_INR_Billion"] = [np.round(x * inr_rate, 2) for x in df["MC_USD_Billion"]]

    return df
3. Load to CSV
The transformed dataframe is saved as a CSV file using the load_to_csv() function.
def load_to_csv(df, output_path):
    df.to_csv(output_path, index=False)
The output CSV file is:
Largest_banks_data.csv
4. Load to Database
The transformed dataframe is loaded into a SQLite database using the load_to_db() function.
def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists="replace", index=False)
The database file is:
Banks.db
The table name is:
Largest_banks
5. Run SQL Queries
The run_query() function runs SQL queries on the database table and prints the query output.
def run_query(query_statement, sql_connection):
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)
The project runs the following SQL queries:
SELECT * FROM Largest_banks;
SELECT AVG(MC_GBP_Billion) FROM Largest_banks;
SELECT Name FROM Largest_banks LIMIT 5;
6. Logging
The log_progress() function records the progress of the ETL process in a log file named:
code_log.txt
Each log entry follows this format:
timestamp : message
Example:
2026-05-19 10:20:01 : Data extraction complete. Initiating Transformation process
How to Run the Project
Install the required Python libraries:
pip install requests beautifulsoup4 pandas numpy
Run the Python script:
python3 banks_project.py
Or, depending on your Python version:
python3.11 banks_project.py
Output
After running the project, the script will:
Extract the top 10 banks by market capitalization.
Convert the market capitalization values from USD to GBP, EUR, and INR.
Save the final dataframe as Largest_banks_data.csv.
Load the final dataframe into Banks.db.
Run SQL queries on the Largest_banks table.
Save progress messages in code_log.txt.
Sample Output
Example extracted data:
                                      Name  MC_USD_Billion
0                           JPMorgan Chase          432.92
1                          Bank of America          231.52
2  Industrial and Commercial Bank of China          194.56
3               Agricultural Bank of China          160.68
4                                HDFC Bank          157.91
Example transformed columns:
Name
MC_USD_Billion
MC_GBP_Billion
MC_EUR_Billion
MC_INR_Billion
SQL Query Examples
The query below prints the complete table:
SELECT * FROM Largest_banks;
The query below calculates the average market capitalization in GBP:
SELECT AVG(MC_GBP_Billion) FROM Largest_banks;
The query below prints the names of the top 5 banks:
SELECT Name FROM Largest_banks LIMIT 5;
Learning Outcomes
Through this project, I practiced:
Building a complete ETL pipeline
Web scraping using Requests and BeautifulSoup
Working with Pandas dataframes
Transforming numerical data using exchange rates
Saving data to CSV files
Loading data into SQLite databases
Running SQL queries using Python
Creating log files to track code execution
Preparing a data engineering project for GitHub
Author
Hedieh