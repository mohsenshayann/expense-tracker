# Expense Tracker API

A simple REST API application built with **FastAPI** for tracking personal expenses.

---

## 📌 Features
✔ Add an expense  
✔ Delete an expense  
✔ Automatically stores data in a local JSON file  
✔ Auto-generated Swagger documentation

---

## 🛠 Installation & Run
```bash
# Clone the repository
git clone <YOUR-REPO-URL>
cd expense-tracker

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows → venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
