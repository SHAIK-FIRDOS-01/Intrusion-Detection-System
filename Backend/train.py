import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# Load a sample dataset
# For this example, we're using the NSL-KDD dataset (You can load your dataset here)
df = pd.read_csv("network_traffic_dataset.csv")

# Preprocessing (example: feature engineering)
X = df.drop(columns=['label'])  # Assume 'label' is the target variable
y = df['label'].apply(lambda x: 1 if x == 'malicious' else 0)  # 1 for malicious, 0 for normal

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save the model
joblib.dump(model, 'intrusion_detection_model.pkl')
