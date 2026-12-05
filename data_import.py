# Import os to build file names and pandas to work with tables.
import os
import pandas as pd

# Find the datasets folder beside this Python file.
datasets_folder = os.path.join(os.path.dirname(__file__), "datasets")

# Read the original CSV file and return it as a pandas DataFrame.
def load_original_data():
    file_name = os.path.join(datasets_folder, "healthcare_dataset_original.csv")
    data = pd.read_csv(file_name)
    return data

# Read the person and condition fields from their CSV file.
def load_person_data():
    file_name = os.path.join(datasets_folder, "person_details.csv")
    data = pd.read_csv(file_name)
    return data

# Read the admission and facility fields from their CSV file.
def load_admission_data():
    file_name = os.path.join(datasets_folder, "admission_details.csv")
    data = pd.read_csv(file_name)
    return data

# Read the other recorded fields from their CSV file.
def load_other_data():
    file_name = os.path.join(datasets_folder, "other_details.csv")
    data = pd.read_csv(file_name)
    return data
