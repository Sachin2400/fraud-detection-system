from src.data_loader import load_data, validate_schema
from src.feature_engine import add_rolling_features
from src.inference_engine import FraudPredictor

def run_pipeline(file_path):
    # 1. Load
    df = load_data(file_path)
    
    # 2. Validate (Assuming these are your expected columns)
    validate_schema(df, ['amount', 'user_id', 'timestamp'])
    
    # 3. Engineer Features
    clean_df = add_rolling_features(df)
    
    # 4. Predict
    predictor = FraudPredictor('models/fraud_model.pkl')
    results = predictor.predict(clean_df)
    
    print("Pipeline Execution Complete. Results:", results[:5])

if __name__ == "__main__":
    run_pipeline('data/transactions.csv')