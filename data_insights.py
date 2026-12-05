# Import pandas for grouping and seaborn and matplotlib for graphs.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Join three related slices by the source row number and return one table.
def join_dataset_slices(person_data, admission_data, other_data):
    # The source_row_id marks a row's position in the uploaded file only.
    merged_data = pd.merge(person_data, admission_data, on="source_row_id")
    merged_data = pd.merge(merged_data, other_data, on="source_row_id")
    return merged_data

# Join two tables vertically; use matching columns in the same order.
def stack_two_tables(first_table, second_table):
    combined_data = pd.concat([first_table, second_table], ignore_index=True)
    return combined_data

# Make a bar graph of the most common condition labels in this file.
def make_condition_graph(data):
    condition_counts = data["Medical Condition"].value_counts()
    condition_counts.plot(kind="bar", color="teal")
    plt.title("Rows by recorded medical condition")
    plt.xlabel("Medical condition label in source data")
    plt.ylabel("Number of rows")
    plt.xticks(rotation=30)
    plt.tight_layout()
    return plt.gcf()

# Make a bar graph of average recorded billing values by admission type.
def make_billing_graph(data):
    # Seaborn creates a simple grouped bar chart from the selected columns.
    graph = sns.barplot(data=data, x="Admission Type", y="Billing Amount", color="cornflowerblue", errorbar=None)
    graph.set_title("Average recorded billing amount by admission type")
    graph.set_xlabel("Admission type label")
    graph.set_ylabel("Average billing amount in source data")
    graph.figure.tight_layout()
    return graph.figure
