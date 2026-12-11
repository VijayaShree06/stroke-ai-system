import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

data = pd.read_csv("../dataset/stroke_dataset.csv")

data = data.drop("id", axis=1)

data["bmi"] = data["bmi"].fillna(data["bmi"].mean())

data = data[data["gender"] != "Other"]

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

X = data.drop("stroke", axis=1)
y = data["stroke"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training samples:", X_train.shape)
print("Testing samples:", X_test.shape)