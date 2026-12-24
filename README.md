# AI Smart To-Do List 📝

An intelligent task management application built using Python, Streamlit, SQLite, and Machine Learning.

## 📌 About the Project

AI Smart To-Do List helps users organize their daily activities, manage deadlines, and improve productivity.

It uses Machine Learning models to automatically categorize tasks and predict their priority, making task management smarter and easier.

## ✨ Features

- Add, edit, delete, and complete tasks.
- AI-based task categorization.
- AI-based priority prediction.
- Task deadlines and overdue reminders.
- Search and filter tasks.
- Sort tasks by priority and deadline.
- Productivity dashboard.
- Visual analytics and charts.
- SQLite database for storing tasks.

## 🤖 Machine Learning Models

### 1. Task Categorization
Uses TF-IDF vectorization and Multinomial Naive Bayes to classify tasks into:

- Academic
- Health
- Personal
- Work

Training dataset: 200 examples.

Test accuracy: 85%.

### 2. Priority Prediction
Uses TF-IDF vectorization and Logistic Regression to predict:

- High
- Medium
- Low

Training dataset: 60 examples.

Test accuracy: 91.67%.

*Note: These accuracy scores are based on small test datasets and may vary on real-world tasks.*

## 🛠️ Technologies Used

- Python
- Streamlit
- Machine Learning
- Scikit-learn
- Pandas
- Matplotlib
- SQLite
- Git and GitHub

## 📂 Project Structure

```text
AI-Smart-To-Do-List/
│
├── app.py
├── database.py
├── task_model.py
├── priority_model.py
├── tasks_dataset.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── tasks.db (created automatically)
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd AI-Smart-To-Do-List
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 📊 Model Evaluation

| Model | Algorithm | Test Accuracy |
|---|---|---:|
| Task Categorization | Multinomial Naive Bayes | 85% |
| Priority Prediction | Logistic Regression | 91.67% |

## 🎯 Project Objective

The objective of this project is to combine task management with Machine Learning to create a smart productivity application that helps users organize and prioritize their daily activities.

## 👩‍💻 Developer

**Vatsala Parashar**

B.Tech – Computer Science and Engineering  
IILM University, Greater Noida

## 📜 License

This project is open-source and available for educational and learning purposes.

## 📸 Application Screenshots

### 1. Home Page
![Home Page](screenshots/home.png)

### 2. My Tasks
![My Tasks](screenshots/my_tasks.png)

### 3. Analytics Dashboard
![Analytics Dashboard](screenshots/analytics.png)

### 4. Graph 1
![Graph 1](screenshots/graph_1.png)

### 5. Graph 2
![Graph 2](screenshots/graph_2.png)

### 6. Graph 3
![Graph 3](screenshots/graph_3.png)