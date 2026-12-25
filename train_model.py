import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# 1. Load Data
df = pd.read_csv('sales_data.csv')

# 2. Features (X) and Target (y)
# We want to predict 'quantity_sold' based on market conditions and price
X = df[['competitor_price', 'seasonality', 'holiday', 'our_price']]
y = df['quantity_sold']

# 3. Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train Model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate
accuracy = model.score(X_test, y_test)
print(f"Model Accuracy (R^2 Score): {accuracy:.2f}")

# 6. Save Model
joblib.dump(model, 'pricing_model.pkl')
print("Model saved as pricing_model.pkl")
