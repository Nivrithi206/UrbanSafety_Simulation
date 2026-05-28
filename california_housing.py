import pandas as pd
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

def main():
    print("Fetching California Housing Dataset...")
    # 1. Load the dataset
    california = fetch_california_housing()
    
    # Create a DataFrame for better inspection (optional but good practice)
    X = pd.DataFrame(california.data, columns=california.feature_names)
    y = pd.Series(california.target, name='MedHouseVal')
    
    print(f"Dataset loaded. Number of samples: {X.shape[0]}, Number of features: {X.shape[1]}")
    
    # 2. Split the data into training and testing sets (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")
    
    # 3. Build a preprocessing and modeling pipeline
    # We use StandardScaler to scale the features, which is often important for ML algorithms.
    # We use RandomForestRegressor as it is robust and handles non-linear relationships well.
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('model', RandomForestRegressor(n_estimators=100, random_state=42))
    ])
    
    print("\nTraining Random Forest Regressor...")
    # 4. Train the model
    pipeline.fit(X_train, y_train)
    
    print("Training complete. Evaluating model...")
    # 5. Evaluate the model
    y_pred = pipeline.predict(X_test)
    
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    print("\n--- Model Evaluation ---")
    print(f"Mean Squared Error (MSE): {mse:.4f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
    print(f"R-squared (R2): {r2:.4f}")
    
    # Show a few sample predictions vs actual values
    print("\n--- Sample Predictions ---")
    sample_results = pd.DataFrame({
        'Actual (MedHouseVal)': y_test.values[:5],
        'Predicted': y_pred[:5]
    })
    print(sample_results)

if __name__ == "__main__":
    main()
