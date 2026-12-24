
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load training dataset
df = pd.read_csv("tasks_dataset.csv")

# Separate input and output
X = df["task"]
y = df["category"]

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model on training data
model.fit(X_train, y_train)

# Predict on unseen test data
y_pred = model.predict(X_test)

# Model evaluation
print("\nMODEL EVALUATION")

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Train final model on complete dataset
model.fit(X, y)

print("\nFinal model trained on complete dataset!")

# Test predictions
test_tasks = [
    "Complete my Python homework",
    "Go for morning exercise",
    "Buy vegetables",
    "Prepare office report"
]

predictions = model.predict(test_tasks)

print("\nTESTING MODEL")

for task, category in zip(test_tasks, predictions):
    print(f"Task: {task}")
    print(f"Predicted Category: {category}")
    print("----------------------")


# Function for future use in our app
def predict_category(task):
    return model.predict([task])[0]
