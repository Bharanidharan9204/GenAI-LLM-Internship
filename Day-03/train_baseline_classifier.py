import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score


# Step 1: Load the dataset

df = pd.read_csv("college_students_120_task9.csv")

print("First 5 Student Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# Step 2: Select Features and Target

X = df[[
    "Age",
    "Attendance_Percent",
    "Study_Hours_Per_Day",
    "Internal_Marks",
    "Previous_CGPA",
    "Backlogs"
]]

y = df["Placement_Status"]


# Step 3: Split Training and Testing Data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Step 4: Majority Classifier
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_pred = baseline.predict(X_test)
baseline_accuracy = accuracy_score(y_test, baseline_pred)

# Step 5: Decision Tree Classifier
model = make_pipeline(
    SimpleImputer(strategy="mean"),
    DecisionTreeClassifier(random_state=42)
)
model.fit(X_train, y_train)
tree_pred = model.predict(X_test)
tree_accuracy = accuracy_score(y_test, tree_pred)

# Step 6: Display Accuracy
print("\n----- MODEL ACCURACY -----")
print("Majority Classifier Accuracy:",
      round(baseline_accuracy * 100, 2), "%")
print("Decision Tree Accuracy:",
      round(tree_accuracy * 100, 2), "%")

# Step 7: Compare Both Models
print("\n----- MODEL COMPARISON -----")
if tree_accuracy > baseline_accuracy:
    print("Decision Tree performs better than baseline.")
elif tree_accuracy < baseline_accuracy:
    print("Decision Tree performs worse than baseline.")
else:
    print("Both models have equal accuracy.")
