import joblib
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import pandas as pd

# Load test data again (make sure preprocessing is consistent)
df = pd.read_csv('network_traffic_dataset.csv')
X = df[['packet_size', 'protocol', 'src_port', 'dst_port']]
X = pd.get_dummies(X)
y = df['label']

# Make sure to use same train-test split
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Load the saved model
clf = joblib.load('intrusion_detection_model.pkl')

# Predict
y_pred = clf.predict(X_test)

# Accuracy
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))





