# Module Lab: Automating Python Projects with Pip, PyPi & Scripting

## Learning Goals

- Automate Python tasks using command-line scripts.
- Use pip to install and manage external packages.
- Write modular Python scripts with clean entry points.
- Track dependencies using a requirements.txt file.
- Generate structured outputs using file I/O techniques.

## Introduction

In this lab, you will build a **Python automation tool** that uses pip-installed packages and scriptable logic to automate a real-world task. Your script will:

- Use pip to install third-party packages (e.g., `requests`).
- Fetch or process external data.
- Write structured output to a local file.
- Track all dependencies in `requirements.txt` for reproducibility.

This lab emphasizes automation, scripting practices, and environment management using the standard Python ecosystem.

## Setup Instructions

### Fork and Clone the Repository

1. Go to the provided GitHub repository link.
2. Fork the repository to your GitHub account.
3. Clone the forked repository to your local machine using:

```bash
git clone <repo-url>
cd module-lab-pip-pypi-scripting
```

### Install Python and pip

Ensure Python and pip are installed:

```bash
python --version
pip --version
```

Optionally, create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate   # Windows
```

Install any required dependencies:

```bash
pip install -r requirements.txt
```

## Tasks

### Task 1: Define the Problem

Your goal is to create a **Python script** that automates a small task:

- Uses one or more pip-installed packages (e.g., `requests`, `pandas`, `rich`)
- Outputs data to a `.txt` or `.csv` file using File I/O
- Logs or prints messages to confirm behavior
- Is executable from the command line
- Records dependencies in `requirements.txt`

---

### Task 2: Determine the Design

You will implement a script with the following design principles:

- Use `pip` to install packages
- Import modules inside a Python script
- Wrap logic in `if __name__ == "__main__"` to support reusability
- Structure output files with filenames that include timestamps
- Track dependencies using `pip freeze > requirements.txt`

---

### Task 3: Develop and Run Your Script

#### Step 1: Create a script called `generate_log.py`

```python
from datetime import datetime

log_data = ["User logged in", "User updated profile", "Report exported"]
filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

with open(filename, "w") as file:
    for entry in log_data:
        file.write(f"{entry}\n")

print(f"Log written to {filename}")
```

#### Step 2: Add an API integration using `requests`

```python
import requests

def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}

if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
```

#### Step 3: Track your dependencies

After installing any packages with `pip install ...`, run:

```bash
pip freeze > requirements.txt
```

---

## Best Practices

- Use clear function names (`fetch_data`, `write_log`) for clarity.
- Always check file write success with print or logging statements.
- Avoid hardcoding data—use variables and functions where appropriate.
- Use virtual environments to isolate dependencies.
- Wrap script logic in `if __name__ == "__main__"` for script reusability.

---

## Conclusion

After completing this lab, you will:

✅ Automate tasks with Python scripting  
✅ Use external packages from PyPi with pip  
✅ Track project dependencies with `requirements.txt`  
✅ Generate structured output files from your script  
✅ Structure projects for portability and collaboration

These scripting and packaging skills are essential for building automation tools and working in modern Python development workflows.

---

## My Solution

### Project structure

```
.
├── lib/
│   └── generate_log.py      # generate_log() and fetch_data()
├── testing/
│   └── test_generate_log.py # provided tests
├── requirements.txt         # pinned dependencies
├── pytest.ini
└── README.md
```

### What `lib/generate_log.py` contains

- `generate_log(data)`
  - Raises `ValueError` if `data` is not a list.
  - Creates a file named `log_YYYYMMDD.txt` using today's date.
  - Writes each entry on its own line. An empty list creates an empty file.
  - Prints a confirmation message with the filename and returns the filename.
- `fetch_data()`
  - Uses the third-party `requests` package to fetch a post from a public API
    (`https://jsonplaceholder.typicode.com/posts/1`).
  - Returns the JSON data, or an empty dictionary if the request fails.
- Script logic is wrapped in `if __name__ == "__main__":` so the file can be run
  from the command line or imported without side effects.

### Dependencies

External packages are installed with pip and tracked in `requirements.txt`:

```bash
pip install requests
pip freeze > requirements.txt
```

To recreate the environment on another machine:

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
```

### Running the script

```bash
python lib/generate_log.py
```

This writes a `log_YYYYMMDD.txt` file and prints:

```
Log written to log_YYYYMMDD.txt
```

### Running the tests

```bash
python -m pytest
```

The tests check that the log file is created, that its name follows the
`log_YYYYMMDD.txt` pattern, that its contents match the input list, that a
`ValueError` is raised for non-list input, and that an empty list creates an
empty file.

### Git workflow used

```bash
git checkout -b feature-automation-tool
git add .
git commit -m "Add automation script with API and file output"
git push origin feature-automation-tool
# open a Pull Request on GitHub and merge it into main
git checkout main
git pull origin main
git branch -d feature-automation-tool
```