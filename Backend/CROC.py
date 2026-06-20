import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    ConfusionMatrixDisplay, roc_auc_score, roc_curve
)
from sklearn.preprocessing import label_binarize

# Load data
df = pd.read_csv('network_traffic_dataset.csv')
X = pd.get_dummies(df[['packet_size', 'protocol', 'src_port', 'dst_port']])
y = df['label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Binarize y_test for ROC-AUC
class_names = sorted(y.unique())
y_test_bin = label_binarize(y_test, classes=class_names)

# Load the saved model
clf = joblib.load('intrusion_detection_model.pkl')

# Predictions
y_pred = clf.predict(X_test)
y_score = clf.predict_proba(X_test)

# --- Confusion Matrix ---
plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=clf.classes_)
disp.plot(cmap='Blues', ax=plt.gca())
plt.title("Confusion Matrix")

# --- ROC-AUC Curve ---
plt.subplot(1, 2, 2)

if y_test_bin.shape[1] > 1:
    for i, class_name in enumerate(class_names):
        fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_score[:, i])
        auc = roc_auc_score(y_test_bin[:, i], y_score[:, i])
        plt.plot(fpr, tpr, label=f'{class_name} (AUC = {auc:.2f})')
else:
    fpr, tpr, _ = roc_curve(y_test, y_score[:, 1])
    auc = roc_auc_score(y_test, y_score[:, 1])
    plt.plot(fpr, tpr, label=f'ROC curve (AUC = {auc:.2f})')

plt.plot([0, 1], [0, 1], 'k--')
plt.title("ROC-AUC Curve")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="lower right")

plt.tight_layout()
plt.show()
