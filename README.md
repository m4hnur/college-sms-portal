# College Student Management System (`sms_portal.py`)

## Purpose
A Python CLI application using a 3-tier architecture that authenticates users with SHA-256 password hashing, loads student records from `grades_2026.csv`, supports student lookup by ID, and displays a cohort summary (total, average, highest, lowest, passed, and failed).

## Setup & Installation
1. Ensure **Python 3.10+** is installed.
2. Install `pytest`:
   `pip install pytest`

## How to Use
1. Ensure `grades_2026.csv` is in the same folder as `sms_portal.py`.
2. Run the portal:
   `python sms_portal.py`
3. Run the automated tests:
   `pytest -v`
