# Lap Overview
The lab focuses on how to design classes (DataLoader, DB, and Table) to handle data loading, filtering, aggregation systematically and to combine two tables from two files

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# Project Structure
oop_lab_1/
│
├── README.md
├── Cities.csv
├── Countries.csv
└── data_processing.py

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# Design Overview

**Class: DataLoader**
Handles loading CSV data files into Python objects.
- Attributes: base_path - The base for all data files.
- Key Methods: __init__(base_path=None) Initializes the base directory, load_csv(filename) Loads a CSV file and returns its contents.

**Class: DB**
- Attributes: tables - A dictionary that maps table names to their corresponding Table objects.
- Key Methods: insert(table) - Adds a Table object to the database, search(table_name) - Retrieves a Table object by its name.

**Class: Table**
- Attributes: table_name - Name of the table, table - A list of dictionaries, each representing a row.
- Key Methods: filter(condition) - Returns a new Table object containing only the given condition, aggregate(func, column) - Applies a function to a   column of numeric values, __str__() - Returns a string representation of the table

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# How to Test and Run the Code
1.Prepare a project folder

2.Run the program (data_processing.py)

3.Check if the output is correct compared to the given result.

