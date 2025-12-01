import pandas as pd
import os


# ---------------------------------------------------
# ✔ 1. Safe CSV Loader with Error Handling
# ---------------------------------------------------

def load_csv_safe(filepath):
    """
    Safely loads a CSV file with error handling and prints status.
    """
    if not os.path.exists(filepath):
        print(f"❌ ERROR: File not found → {filepath}")
        return None

    try:
        df = pd.read_csv(filepath)
        print(f"✔ Loaded: {os.path.basename(filepath)} | Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"❌ ERROR reading file {filepath}: {e}")
        return None


# ---------------------------------------------------
# ✔ 2. Check Column Exists
# ---------------------------------------------------

def check_column_exists(df, column_name):
    """
    Checks if a column exists in the dataframe.
    Helps prevent KeyErrors.
    """
    if column_name not in df.columns:
        print(f"❌ ERROR: Column '{column_name}' not found! Available columns:")
        print(list(df.columns))
        return False
    return True


# ---------------------------------------------------
# ✔ 3. Convert Column to Date Format
# ---------------------------------------------------

def convert_to_datetime(df, column):
    """
    Converts a column to datetime format safely.
    """
    if column not in df.columns:
        print(f"❌ ERROR: Cannot convert missing column '{column}' to datetime.")
        return df

    try:
        df[column] = pd.to_datetime(df[column], errors="coerce")
        print(f"✔ Converted {column} to datetime")
    except Exception as e:
        print(f"❌ ERROR converting {column} to datetime: {e}")

    return df


# ---------------------------------------------------
# ✔ 4. Handle Missing Values
# ---------------------------------------------------

def fill_missing(df, fill_value=0):
    """
    Fill all missing values in a dataframe with a default value.
    """
    df = df.fillna(fill_value)
    print(f"✔ Missing values filled with '{fill_value}'")
    return df


# ---------------------------------------------------
# ✔ 5. Reduce Memory Usage
# ---------------------------------------------------

def reduce_memory_usage(df):
    """
    Downcasts numeric columns to reduce memory usage.
    """
    start_mem = df.memory_usage(deep=True).sum() / 1024 ** 2

    for col in df.columns:
        col_type = df[col].dtype

        if pd.api.types.is_integer_dtype(col_type):
            df[col] = pd.to_numeric(df[col], downcast="integer")

        elif pd.api.types.is_float_dtype(col_type):
            df[col] = pd.to_numeric(df[col], downcast="float")

    end_mem = df.memory_usage(deep=True).sum() / 1024 ** 2

    print(f"✔ Memory reduced from {start_mem:.2f} MB → {end_mem:.2f} MB")
    return df


# ---------------------------------------------------
# ✔ 6. Pretty Print (Head + Shape)
# ---------------------------------------------------

def preview(df, rows=5):
    """
    Quick preview of a dataframe with shape.
    """
    print(f"\n===== PREVIEW ({rows} rows) | Shape: {df.shape} =====")
    print(df.head(rows))
    print("=====================================================")
    return None

if __name__ == "__main__":
    print("utils.py loaded successfully!")
    print("This file contains helper functions and is not meant to run alone.")