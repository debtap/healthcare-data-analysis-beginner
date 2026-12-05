# Import pandas for cleaning and changing table data.
import pandas as pd

# Make a cleaned copy of the data so the original table stays unchanged.
def clean_data(data):
    clean_table = data.copy()

    # Remove extra spaces at the start or end of text values.
    text_columns = ["Name", "Gender", "Blood Type", "Medical Condition", "Doctor", "Hospital", "Insurance Provider", "Admission Type", "Medication", "Test Results"]
    for column in text_columns:
        clean_table[column] = clean_table[column].astype("string").str.strip()

    # Turn Age and Billing Amount into numbers; unrecognized text becomes missing.
    clean_table["Age"] = pd.to_numeric(clean_table["Age"], errors="coerce")
    clean_table["Billing Amount"] = pd.to_numeric(clean_table["Billing Amount"], errors="coerce")

    # Turn the two date columns into dates; unrecognized text becomes missing.
    clean_table["Date of Admission"] = pd.to_datetime(clean_table["Date of Admission"], errors="coerce")
    clean_table["Discharge Date"] = pd.to_datetime(clean_table["Discharge Date"], errors="coerce")

    # Remove rows that are identical in every column.
    clean_table = clean_table.drop_duplicates()

    # Fill missing numbers with their column median, a simple teaching example.
    clean_table["Age"] = clean_table["Age"].fillna(clean_table["Age"].median())
    clean_table["Billing Amount"] = clean_table["Billing Amount"].fillna(clean_table["Billing Amount"].median())

    # Fill missing text with a clear label instead of deleting those rows.
    clean_table = clean_table.fillna("Unknown")

    # Return the cleaned table so another file can use it.
    return clean_table
