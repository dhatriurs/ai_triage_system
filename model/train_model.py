import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# Load CSV (NOT ipynb)
df = pd.read_csv("D:/ai_triage_system/dataset/triage-application-with-machine-learning-models.ipynb", sep=";")

print(df.shape)
print(df.columns)

# Drop ID columns if any
drop_cols = ["Group", "Arrival mode", "Disposition", "Diagnosis in ED"]
df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

# Encode categorical columns
for col in df.select_dtypes(include="object").columns:
    df[col] = LabelEncoder().fit_transform(df[col].astype(str))

# Target
y = df["KTAS_expert"]
X = df.drop("KTAS_expert", axis=1)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train model
model = DecisionTreeClassifier(max_depth=6, random_state=42)
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Save model
joblib.dump(model, "triage_model.pkl")
print("✅ Model trained and saved")
