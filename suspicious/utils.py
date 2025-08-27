import pandas as pd

def load_data(csv_path="CloudWatch_Traffic_Web_Attack.csv"):
    """Load and clean the CloudWatch CSV data."""
    df = pd.read_csv(csv_path)
    # Convert time columns to datetime
    for col in ["creation_time", "end_time", "time"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    return df