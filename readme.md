# Library Inventory Manager

Command-line based library inventory project for the course "Programming for Problem Solving using Python".

## Features
- Object-oriented design (`Book`, `LibraryInventory`)
- JSON-based persistence (`data/catalog.json`)
- Menu-driven CLI: add, issue, return, view, search
- Logging for operations and errors
- Basic unit tests

## Setup
1. (Optional) Create a virtual environment:
python -m venv venv
source venv/bin/activate # macOS/Linux
venv\Scripts\activate # Windows

2. Install requirements (none by default):
pip install -r requirements.txt


## Run

Data file will be created at `data/catalog.json`.

## Test

## Notes / Extensions
- Add user roles (staff vs student).
- Add due dates and fine calculation.
- Implement CSV import/export and an optional REST API.
