# Import Streamlit to build the page and pandas for small table examples.
import streamlit as st
import pandas as pd

# Import the simple functions made in the other project files.
from data_import import load_original_data, load_person_data, load_admission_data, load_other_data
from data_cleaning import clean_data
from data_insights import join_dataset_slices, stack_two_tables, make_condition_graph, make_billing_graph

# Set the browser tab title and use a wide page layout.
st.set_page_config(page_title="Healthcare Data Analysis for Beginners", layout="wide")

# Add a title and short description to the page.
st.title("Healthcare Data Analysis for Beginners")
st.write("Learn basic pandas, data cleaning, grouping, merging, and graphs with the supplied dataset.")
st.info("This project teaches data skills. It does not provide medical advice or clinical conclusions.")

# Load the original table and the three matching slices.
original_data = load_original_data()
person_data = load_person_data()
admission_data = load_admission_data()
other_data = load_other_data()

# Show the source table and teach the first pandas checks.
st.header("1. Understand the data")
st.write("A DataFrame is a table. head() shows the first rows. info() lists column types and non-missing counts. describe() summarizes numeric columns.")
st.write("info() prints a compact table report in a Python terminal. Here we show its parts using dtypes, shape, and missing-value counts.")
st.write("Original dataset size:", original_data.shape)
st.dataframe(original_data.head())

# Display selected pandas teaching examples.
st.subheader("Pandas examples")
st.write("Column names:", list(original_data.columns))
st.write("Column data types:")
st.write(original_data.dtypes.astype(str))
st.write("Numeric summary from describe():")
st.dataframe(original_data.describe())
st.write("Rows 0 through 4 using iloc (position-based selection):")
st.dataframe(original_data.iloc[0:5])
st.write("The first row's name using loc (label-based selection):")
st.write(original_data.loc[0, "Name"])
st.write("Value counts for Admission Type:")
st.dataframe(original_data["Admission Type"].value_counts())

# Clean the source table and show what changed.
clean_data_table = clean_data(original_data)
st.header("2. Clean the data")
st.write("Cleaning steps: trim surrounding text spaces, convert number and date columns, remove exact duplicate rows, and fill missing values if present.")
st.write("Rows before cleaning:", len(original_data))
st.write("Rows after cleaning:", len(clean_data_table))
st.write("Missing values after cleaning:")
st.dataframe(clean_data_table.isna().sum())
st.write("Age minimum:", clean_data_table["Age"].min())
st.write("Age maximum:", clean_data_table["Age"].max())
st.write("Age median:", clean_data_table["Age"].median())
st.write("Age mean:", round(clean_data_table["Age"].mean(), 2))
st.write("Billing minimum:", round(clean_data_table["Billing Amount"].min(), 2))
st.write("Billing maximum:", round(clean_data_table["Billing Amount"].max(), 2))
st.write("Billing median:", round(clean_data_table["Billing Amount"].median(), 2))
st.write("Billing mean:", round(clean_data_table["Billing Amount"].mean(), 2))
st.caption("Billing values are used only as recorded numeric values. Negative values appear in the source, so review them before drawing conclusions.")

# Show a simple groupby summary.
st.header("3. Group rows with groupby")
st.write("groupby() makes groups using a column. Here we count source rows for each recorded admission type.")
admission_summary = clean_data_table.groupby("Admission Type")["Name"].count().reset_index(name="Row count")
st.dataframe(admission_summary)

# Demonstrate merge with the three files made from each original row.
st.header("4. Merge the three CSV files")
st.write("merge() matches columns across tables. source_row_id only means the row position in the uploaded file; it is not a patient identifier.")
merged_data = join_dataset_slices(person_data, admission_data, other_data)
st.write("Rows after joining the three slices:", len(merged_data))
st.dataframe(merged_data.head())

# Demonstrate concat by stacking two parts of the same source table.
st.header("5. Concatenate two row sections")
st.write("concat() stacks tables vertically. These two sections are simple row ranges from the same source, not separate patient groups.")
first_section = original_data.iloc[0:5]
second_section = original_data.iloc[5:10]
stacked_sections = stack_two_tables(first_section, second_section)
st.dataframe(stacked_sections)

# Display two simple graphs made with Matplotlib and Seaborn.
st.header("6. Simple graphs")
st.write("The charts describe labels and numeric values in this file. They do not establish causes or treatment outcomes.")
left_side, right_side = st.columns(2)
with left_side:
    st.pyplot(make_condition_graph(clean_data_table))
with right_side:
    st.pyplot(make_billing_graph(clean_data_table))

# Show the cleaned table at the bottom for people who want to browse it.
st.header("Cleaned data preview")
st.dataframe(clean_data_table.head(20))


