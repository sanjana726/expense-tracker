# Expense Tracker

A beginner-friendly expense tracker built with Python, Django, SQLite, HTML and CSS.

## Features
- Add, edit and delete expenses
- Record amount, category, date and description
- View expense history
- See total spending and category summaries
- Filter expenses by month

## Setup
1. Install Python 3.11 or newer.
2. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Start the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/

## Notes
This is a learning/demo project. Do not store sensitive financial information in a public demo deployment.
