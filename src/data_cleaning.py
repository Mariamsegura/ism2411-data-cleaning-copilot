"""

data_cleaning.py

This script loads the raw sales CSV file, applies a series of cleaning steps, and saves a cleaned version that can be ysed for analysis. The main goals are to standardize column names, fix workspace, handle missing values, and remove clearly invalid rows.
"""

import pandas as pd

# This code loads the raw CSV into a pandas data frame so that im able to apply all cleaning steps in Python.
def load_data(file_path: str) -> pd.DataFrame:
    """
    Load the raw sales data from the file path.
    """
    df = pd.read_csv(file_path)
    return df


# This function cleans up the column names so they are easier to use in code.
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names: lowercase and replace spaces with underscores.
    """
    df = df.copy()
    df.columns = [col.strip().lower().replace(" ", "_") for col in df. columns]
    return df


# This function removes extra spaces in text columns because leading whitespace is usually a data entry issue.
def strip_whitespace_in_strings(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strip leading and trailing whitespace from all string columns.
    """
    df = df.copy()
    string_cols = df.select_dtypes(include=["object"]).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
    return df

# This function handles missing values in price and quantity so that later calculations are not broken by NaNs. I dropped rows where price or quantity is missing.
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values for price and quantity.
    Stratergy: drop rows wgere price or quantity is missing.
    """
    df = df.copy()

    if "price" in df.columns and "quantity" in df.columns:
        df = df.dropna(subset=["price", "quantity"])
    else:
        df = df.dropna()

    return df


# This function removes clearly invalid rows, such as negative prices or quantities. 
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with negative price or quantity values.
    """
    df = df.copy()

    # Convert price/quantity to numeric
    if "price" in df.columns:
        df["price"] = pd.to_numeric(df["price"], errors="coerce")

    if "quantity" in df.columns:
        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # Now remove negative or missing values
    if "price" in df.columns:
        df = df[df["price"] >= 0]

    if "quantity" in df.columns:
        df = df[df["quantity"] >= 0]

    return df

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"


    # Load raw data
    df_raw = load_data(raw_path)


    # Apply cleaning steps
    df_clean = clean_column_names(df_raw)
    df_clean = strip_whitespace_in_strings(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    # save cleaned data
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
    
