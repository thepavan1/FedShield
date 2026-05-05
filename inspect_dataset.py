import pandas as pd
import numpy as np
import os

# Path to the dataset
dataset_path = r"c:\Users\PAVAN P S\Documents\IDP\Project\Datasets\SWaT.A4 & A5_Jul 2019\SWaT_dataset_Jul 19 v2.xlsx"

# Load the header row
header_df = pd.read_excel(dataset_path, header=None, nrows=1)
sensor_names = ['timestamp'] + header_df.iloc[0, 1:].tolist()

# Load the dataset, skipping the first two rows
try:
    df = pd.read_excel(dataset_path, header=None, skiprows=2)
    df.columns = sensor_names
    print("Dataset loaded successfully.")
except Exception as e:
    print(f"Error loading dataset: {e}")
    exit()

# Convert timestamp to datetime
df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

# Now, let's identify numeric columns (sensors)
numeric_cols = []
for col in df.columns[1:]:
    try:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        numeric_cols.append(col)
    except:
        pass

print("\n=== Dataset Inspection Report ===")
print(f"Dataset Path: {dataset_path}")
print(f"File Size: {os.path.getsize(dataset_path)} bytes")
print(f"Shape: {df.shape}")
print(f"Number of rows: {df.shape[0]}")
print(f"Number of columns: {df.shape[1]}")
print(f"Number of numeric (sensor) columns: {len(numeric_cols)}")

# Time range
print(f"\nTime Range: from {df['timestamp'].min()} to {df['timestamp'].max()}")

# Data types
print("\n=== Data Types ===")
print(f"Timestamp: {df['timestamp'].dtype}")
print(f"Numeric columns: {len(numeric_cols)}")
print(f"Non-numeric columns: {len(df.columns) - 1 - len(numeric_cols)}")

# Missing values
print("\n=== Missing Values ===")
missing = df.isnull().sum()
missing_count = missing[missing > 0]
if len(missing_count) > 0:
    print(missing_count)
else:
    print("No missing values.")
print(f"Total missing values: {missing.sum()}")

# Descriptive statistics for numeric columns
print("\n=== Descriptive Statistics (Numeric Columns) ===")
if len(numeric_cols) > 0:
    desc = df[numeric_cols].describe()
    print(desc)
else:
    print("No numeric columns found.")

# Sample data
print("\n=== Sample Data (First 5 rows) ===")
print(df.head())

print("\n=== Sample Data (Last 5 rows) ===")
print(df.tail())

# Check for duplicates
print(f"\nNumber of duplicate rows: {df.duplicated().sum()}")

# Memory usage
print(f"\nMemory usage: {df.memory_usage(deep=True).sum()} bytes")

# Additional insights
print("\n=== Additional Insights ===")
print(f"Dataset duration: {(df['timestamp'].max() - df['timestamp'].min()).total_seconds() / 3600:.2f} hours")
print(f"Average sampling interval: {(df['timestamp'].diff().mean().total_seconds()):.2f} seconds")