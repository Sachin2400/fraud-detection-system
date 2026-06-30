import joblib
import pandas as pd

class FraudPredictor:
    def __init__(self, model_path):
        """Loads the pre-trained model."""
        try:
            self.model = joblib.load(model_path)
            print(f"Model loaded successfully from {model_path}")
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {e}")

    def predict(self, df):
        """Returns fraud probability scores for the provided features."""
        try:
            # Drop non-feature columns if necessary before prediction
            predictions = self.model.predict_proba(df)[:, 1]
            return predictions
        except Exception as e:
            print(f"Error during inference: {e}")
            return None

# Note: In production, you would add a threshold logic:
# is_fraud = 1 if score > 0.8 else 0