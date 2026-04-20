League Ranking Application (Python)

A production-ready, maintainable, testable command-line application written in Python to calculate the ranking table for a league.

📂 Project Structure

league-ranking/
├── __init__.py          # marks project root as a package
├── league.py            # core logic for parsing, scoring, ranking
├── main.py              # CLI entry point
├── tests/
│   ├── __init__.py      # marks tests as a package
│   └── test_league.py   # automated tests using pytest
└── README.md            # documentation

⚙️ Setup Instructions

Clone or create project folder

mkdir league-ranking
cd league-ranking

Ensure Python is installed

Python 3.9+ recommended (tested on Python 3.13)

Install dependencies

pip install pytest

No external libraries are required beyond the Python standard library.

Create __init__.py files

touch __init__.py
touch tests/__init__.py
