import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# TRAINING DATASET - 60 EXAMPLES

data = {

    "task": [

        # HIGH PRIORITY - 20 examples
        "Complete urgent assignment",
        "Submit project tomorrow",
        "Prepare for exam tomorrow",
        "Finish important report today",
        "Pay bill before deadline",
        "Complete pending urgent work",
        "Submit college assignment today",
        "Prepare for final examination",
        "Finish project before submission deadline",
        "Attend important client meeting",
        "Pay electricity bill before due date",
        "Complete urgent office presentation",
        "Fix critical project errors immediately",
        "Submit scholarship application before deadline",
        "Prepare for interview tomorrow",
        "Complete pending work immediately",
        "Renew important documents before expiry",
        "Send final project report today",
        "Attend scheduled examination",
        "Finish urgent presentation for tomorrow",

        # MEDIUM PRIORITY - 20 examples
        "Study Python this week",
        "Revise computer science",
        "Prepare project notes",
        "Practice coding",
        "Read a technical book",
        "Complete regular homework",
        "Learn a new programming concept",
        "Organize study materials",
        "Practice data structures",
        "Review machine learning notes",
        "Prepare weekly study schedule",
        "Update personal resume",
        "Learn Excel basics",
        "Practice English speaking",
        "Read a newspaper",
        "Organize computer files",
        "Complete regular office tasks",
        "Prepare notes for next class",
        "Review previous lecture",
        "Practice mathematics questions",

        # LOW PRIORITY - 20 examples
        "Watch a movie",
        "Play games",
        "Listen to music",
        "Browse social media",
        "Go shopping for fun",
        "Watch television",
        "Explore new songs",
        "Watch comedy videos",
        "Play a mobile game",
        "Browse entertainment websites",
        "Read a novel for fun",
        "Explore funny memes",
        "Watch a documentary for entertainment",
        "Listen to a podcast for fun",
        "Try a new hobby someday",
        "Organize my photo collection for fun",
        "Explore movie recommendations",
        "Play outdoor games for fun",
        "Watch travel videos",
        "Browse online shopping websites for fun"
    ],

    "priority": [
        "High"
    ] * 20 + [
        "Medium"
    ] * 20 + [
        "Low"
    ] * 20
}


# CREATE DATAFRAME
df = pd.DataFrame(data)


# INPUT AND OUTPUT
X = df["task"]
y = df["priority"]


# CREATE MACHINE LEARNING MODEL
priority_model = Pipeline([

    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2)
    )),

    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))

])


# SPLIT DATA INTO TRAINING AND TESTING SETS
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# TRAIN MODEL ON TRAINING DATA
priority_model.fit(X_train, y_train)

# PREDICT ON UNSEEN TEST DATA
y_pred = priority_model.predict(X_test)

# MODEL EVALUATION
print("\nMODEL EVALUATION")

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["High", "Medium", "Low"]
))

# TRAIN FINAL MODEL ON COMPLETE DATASET
priority_model.fit(X, y)
print("\nFinal model trained on all 60 examples!")


print("AI Priority Prediction Model Trained Successfully!")

print("\nTRAINING DATASET")
print("Total Examples:", len(df))
print("High Priority:", len(df[df["priority"] == "High"]))
print("Medium Priority:", len(df[df["priority"] == "Medium"]))
print("Low Priority:", len(df[df["priority"] == "Low"]))


# TEST PREDICTIONS
test_tasks = [

    "Submit my assignment tomorrow",
    "Practice Python coding",
    "Watch a movie tonight",
    "Pay my urgent electricity bill",
    "Listen to music",
    "Prepare for my examination tomorrow"

]


predictions = priority_model.predict(test_tasks)


print("\nPRIORITY PREDICTIONS")

for task, priority in zip(test_tasks, predictions):

    print("Task:", task)
    print("Priority:", priority)
    print("----------------------")


# PREDICTION FUNCTION
def predict_priority(task):

    return priority_model.predict([task])[0]
