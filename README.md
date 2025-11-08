# Lap Overview
The lab focuses on:
- Reading and organizing CSV data  
- Filtering and aggregating data using OOP design  
- Demonstrating reusability and clarity in code  

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# Project Structure
oop_lab_1/
│
├── README.md                # Project documentation 
├── Cities.csv               # The dataset used in the lab
└── data_processing.py       # The main Python script containing OOP classes and analysis

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# Design Overview

**Class: DataLoader**
Handles loading CSV data files into Python objects.

**Attributes**
- path : The base directory where data files are stored.

**Key Methods**
- __init__(base_path=None)
  Initializes the data loader. If no base path is given, it uses the script’s directory.
- load_csv(filename) 
  Reads a CSV file and returns its content as a list of dictionaries.  
  Each row in the CSV becomes a dictionary where keys are column names.

----------------------------------------------------------------------------------------------------

**Class: Table**
Encapsulates a table of data and provides operations for filtering and aggregation.

**Attributes**
- name : A string representing the name of the table.
- table : A list of dictionaries representing the dataset.

**Key Methods**
- filter(predicate)
  Filters rows based on a condition (a lambda or function).  
  Returns a new `Table` instance containing only matching rows.
- aggregate(func, column) 
  Applies an aggregation function (e.g., average, max, count) to a specific column.  
  Automatically converts numeric values to floats when possible.

----------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------

# How to Test and Run the Code
1.Prepare a project folder
    oop_lab_1/
    │
    ├── Cities.csv               # The dataset used in the lab
    └── data_processing.py       # The main Python script containing OOP classes and analysis

2.Run the program (data_processing.py)

3.Check if the output is correct compared to the table.

