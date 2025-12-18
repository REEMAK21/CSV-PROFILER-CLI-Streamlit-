# CSV Profiler - Week 1 Deliverable
This project provides **two interfaces** for profiling CSV files:  
1. **CLI program**  
2. **Streamlit web app**  

It was developed as part of the **AI Professionals Bootcamp - Week 1 deliverable**.

---

## Prerequisites
Before running the project, make sure you have:

- **Git** installed  
- **Python 3.10+** installed  
- **(Recommended)** Virtual environment support

---

## Clone the Project

```bash
git clone <REPO_URL>
cd csv-profiler


## Setup
1. Create and activate a virtual environment:
-#Windows (PowerShell)#:
python -m venv venv
.\venv\Scripts\Activate.ps1

-#Mac / Linux:#:
python3 -m venv venv
source venv/bin/activate


2. Install dependencies:
pip install -r requirements.txt


---CLI Program---:

Profile CSV files from the terminal.

Run Steps:
  1.Set Python path:
    csv-profiler> : $env:PYTHONPATH="src"
  
  2.Run CLI with CSV file:
    csv-profiler>: python -m csv_profiler.cli data\sample.csv --preview


---Streamlit App---:

Web-based interface for profiling CSV files.
Run Steps:
  1.Activate virtual environment:
  csv-profiler> : .\venv\Scripts\Activate.ps1
  
  2.Set Python path:
 csv-profiler\src>: $env:PYTHONPATH="src"
  
  3.Run Streamlit app:
 streamlit run src/app.py


























