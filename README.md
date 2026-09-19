# Sorting Algorithms with MySQL

This project stores 10,000 random integer values in MySQL and compares six sorting algorithms:

- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Heap Sort

The sorting algorithms are implemented in `sorting_algorithms.py`. The database setup is handled by `setup_database.py`, and the benchmark is handled by `main.py`.

## Requirements

- Python 3.10 or newer
- MySQL Server
- An existing MySQL database

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependency:

```bash
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and replace the values with the credentials for an existing MySQL database. The scripts load this file automatically.

The Python scripts read the following environment variables:

```text
MYSQL_HOST
MYSQL_PORT
MYSQL_USER
MYSQL_PASSWORD
MYSQL_DATABASE
```

You can also load these variables in your shell before running the scripts. For example, in a Unix-like shell:

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=your_mysql_user
export MYSQL_PASSWORD=your_mysql_password
export MYSQL_DATABASE=your_database_name
```

On Windows PowerShell:

```powershell
$env:MYSQL_HOST = "localhost"
$env:MYSQL_PORT = "3306"
$env:MYSQL_USER = "your_mysql_user"
$env:MYSQL_PASSWORD = "your_mysql_password"
$env:MYSQL_DATABASE = "your_database_name"
```

## Running the project

Generate and insert a fresh set of 10,000 random values:

```bash
python setup_database.py
```

Read the values from MySQL and benchmark every sorting algorithm:

```bash
python main.py
```

The benchmark prints the execution time in seconds for each algorithm and checks that every algorithm produced the expected sorted result.
