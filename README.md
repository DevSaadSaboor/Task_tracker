# 📝 Task Tracker CLI (Python)

A simple **Command Line Task Tracker** built in Python to practice **clean architecture**, **file persistence**, and **service-based design**.

This project is part of my **backend learning journey**, focusing on writing structured, maintainable code instead of messy scripts.

---

## 🚀 Features

- Add a new task
- View all tasks
- Update task status (Pending / Completed)
- Delete a task
- Persist tasks using CSV file storage
- Menu-driven CLI interface

---

## 🧠 Project Purpose

This project was built to learn and practice:

- Clean separation of concerns
- Service-based architecture
- File-based data persistence
- Working with CSV files
- Returning structured responses from services
- Avoiding logic inside `main.py`

---

## 🏗️ Project Structure

task_tracker/
│
├── main.py # Input/output only (CLI)
│
├── services/
│ └── task_service.py # Business logic
│
├── storage/
│ └── task_storage.py # Load/save tasks from CSV
│
├── models/
│ └── task.py # Task data structure
│
├── utils/
│ └── helpers.py # Helper functions
│
├── data/
│ └── tasks.csv # Persistent task storage
│
├── README.md
└── .gitignore


---

## 📐 Architecture Rules Followed

- `main.py` → only input/output
- `service` → business logic only
- `storage` → file read/write only
- Consistent task data shape
- Service methods return:


---

## ▶️ How to Run

1. Clone the repository
```bash
git clone https://github.com/your-username/task-tracker-cli.git

2. Navigate into the project

cd task-tracker-cli

3. Run the application
python main.py


🧪 Example Task Structure
{
    "id": 1,
    "title": "Learn Python",
    "status": "Pending"
}

🛠️ Technologies Used

Python 3
CSV file handling
Git & GitHub
VS Code

📚 Learning Outcomes

How to assign and manage unique task IDs
How to persist data without databases
How to design services that return meaningful responses
How to debug file path and persistence issues
Improved confidence in building projects independently

🔮 Future Improvements

Task deadlines
Priority levels
Search and filter tasks
Database integration (SQLite)
Unit testing

👤 Author
Saad Saboor