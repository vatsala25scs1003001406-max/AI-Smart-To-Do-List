
import pandas as pd

# Training dataset
data = {
    "task": [
        "Complete Python assignment",
        "Study machine learning",
        "Prepare college notes",
        "Finish mathematics homework",
        "Revise computer science",
        "Attend college lecture",
        
        "Go to gym",
        "Drink more water",
        "Go for a walk",
        "Exercise for 30 minutes",
        "Eat healthy food",
        "Visit doctor",

        "Buy groceries",
        "Clean my room",
        "Call my friend",
        "Watch a movie",
        "Pay electricity bill",
        "Organize my wardrobe",

        "Prepare project presentation",
        "Complete office report",
        "Attend team meeting",
        "Send project email",
        "Finish client work",
        "Prepare work schedule"
    ],

    "category": [
        "Academic", "Academic", "Academic",
        "Academic", "Academic", "Academic",

        "Health", "Health", "Health",
        "Health", "Health", "Health",

        "Personal", "Personal", "Personal",
        "Personal", "Personal", "Personal",

        "Work", "Work", "Work",
        "Work", "Work", "Work"
    ]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

# Display dataset
print("TRAINING DATASET")
print(df)

# Save dataset
df.to_csv("tasks_dataset.csv", index=False)

print("\nDataset created successfully!")
