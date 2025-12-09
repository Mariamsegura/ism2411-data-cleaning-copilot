ISM2411 Data Cleaning Project

This project is a Python cleaning pipeline. It loads a messy sales dataset, applies several cleaning steps, and outputs a cleaned up CSV file ready to be analyzed.

The data_cleaning.py script:
    Loads the raw database from data/raw/sales_data_raw.csv
    Standardizes column names
    Removes extra whitespace in string columns
    Saves the cleaned dataset to data/processed/sales_data_clean.csv
    Prints the first few cleaned rows in the terminal


From the projects main folder, run:
    py src/data_cleaning.py
    This will generate the cleaned CSV file and print a preview of the cleaned data.


Project Structure 
    ism2411-data-cleaning-copilot

        data/
            raw
                sales_data_raw.csv
            processed
                sales_data_clean.csv

    src/
        data_cleaning.py

    README.md
    reflection.md

This assigment demonstrfates basic data cleaning skills using Python and Pandas, as well as the responsible use pf GitHUb Copilot for generating and improving code.
