import pandas as pd
import os

def load_data(file_path):
    """Loads transaction data from a CSV file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found at: {file_path}")
    
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully loaded data: {df.shape[0]} rows, {df.shape[1]} columns.")
        return df
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None

def validate_schema(df, required_columns):
    """Ensures the dataset has the necessary columns."""
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    print("Schema validation successful.")
    return True

# Example usage (for testing)
if __name__ == "__main__":
    # Ensure you have a dummy CSV in the data/ folder to test this
    # df = load_data('data/transactions.csv')
    pass