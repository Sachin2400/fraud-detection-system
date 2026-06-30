import pandas as pd

def add_rolling_features(df, window_size=3):
    """
    Calculates rolling averages for transaction amounts.
    This helps identify if a current transaction is unusually high 
    compared to the user's recent history.
    """
    # Ensure data is sorted by user and time
    df = df.sort_values(by=['user_id', 'timestamp'])
    
    # Calculate rolling mean of transaction amount
    # This creates a 'behavioral baseline' for each user
    df[f'rolling_mean_amt_{window_size}'] = df.groupby('user_id')['amount'] \
                                              .transform(lambda x: x.rolling(window=window_size).mean())
    
    # Fill NaN values (e.g., for a user's first transaction)
    df = df.fillna(0)
    
    print(f"Feature engineering complete. Added rolling average baseline.")
    return df