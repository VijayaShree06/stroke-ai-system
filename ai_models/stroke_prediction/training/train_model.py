import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from imblearn.over_sampling import SMOTE

# -----------------------------
# 1. Load Dataset
# -----------------------------
data = pd.read_csv("../dataset/stroke_dataset.csv")

# -----------------------------
# 2. Data Cleaning
# -----------------------------

# Drop ID column
data = data.drop("id", axis=1)

# Fill missing BMI values
data["bmi"] = data["bmi"].fillna(data["bmi"].mean())

# Remove rare gender category
data = data[data["gender"] != "Other"]

# -----------------------------
# 3. Encode Categorical Data
# -----------------------------

encoder = LabelEncoder()

categorical_columns = [
    "gender",
    "ever_married",
    "work_type",
    "Residence_type",
    "smoking_status"
]

for col in categorical_columns:
    data[col] = encoder.fit_transform(data[col])

# -----------------------------
# 4. Split Features and Target
# -----------------------------

X = data.drop("stroke", axis=1)
y = data["stroke"]

# -----------------------------
# 5. Train-Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# 6. Handle Class Imbalance
# -----------------------------

smote = SMOTE(random_state=42)

X_train, y_train = smote.fit_resample(X_train, y_train)

# -----------------------------
# 7. Train Random Forest Model
# -----------------------------

model = XGBClassifier(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric="logloss"
)

model.fit(X_train, y_train)

# -----------------------------
# 8. Predictions
# -----------------------------

y_pred = model.predict(X_test)

# -----------------------------
# 9. Evaluation Metrics
# -----------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# -----------------------------
# 10. Confusion Matrix
# -----------------------------

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt="d")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# -----------------------------
# 11. Feature Importance
# -----------------------------

importances = model.feature_importances_
features = X.columns

plt.figure(figsize=(8,5))
plt.barh(features, importances)
plt.title("Feature Importance for Stroke Prediction")
plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.show()

# -----------------------------
# 12. Save Model
# -----------------------------

joblib.dump(model, "../saved_model/stroke_model.pkl")

print("\nModel saved as stroke_model.pkl")