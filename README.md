# Fraud Detection Pipeline (Production-Ready)

This project implements a modular, scalable machine learning pipeline for real-time fraud detection. Designed for maintainability and high performance, the system decouples data ingestion, feature engineering, and model inference.

## System Architecture
* **Data Ingestion (`data_loader.py`):** Implements strict schema validation to ensure data integrity before processing.
* **Feature Engineering (`feature_engine.py`):** Computes rolling behavioral features, capturing temporal patterns essential for detecting anomalous activity.
* **Inference Engine (`inference_engine.py`):** A class-based wrapper for the predictive model, designed for easy integration into high-concurrency backend services.

## Engineering Highlights
* **Modularity:** Separated concerns allow for independent testing and future scaling (e.g., migrating from CSV to Kafka/Hadoop).
* **Robustness:** Built-in error handling and schema validation ensure the pipeline fails gracefully.
* **Version Control:** Includes `requirements.txt` to ensure reproducible environments.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Place your `transactions.csv` in the `data/` folder.
3. Execute the pipeline: `python main.py`

## Performance & Scalability
The system is designed with a "production-first" mindset. The separation of the `inference_engine` allows for deployment as a microservice (e.g., via FastAPI or Java/Spring Boot) capable of serving sub-50ms predictions.