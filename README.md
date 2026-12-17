# ⚙️ Python IT Automation & Reporting Toolkit

<a href="https://www.python.org/">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
</a>
<a href="https://docs.python.org/3/library/csv.html">
  <img src="https://img.shields.io/badge/Automation-IT_Operations-green?style=for-the-badge" alt="Automation" />
</a>
<a href="https://psutil.readthedocs.io/">
  <img src="https://img.shields.io/badge/Reporting-System_Audit-blue?style=for-the-badge" alt="Reporting" />
</a>

## 📌 Executive Summary
A modular Python toolkit designed to automate repetitive IT support, system administration, and business spreadsheet tasks. It reduces manual workload, standardizes reporting, and maintains clean file systems—valuable for both IT Support and Security Operations teams.

---

## 🖥️ Interactive Demo / Preview

![Automation Menu](https://raw.githubusercontent.com/sunsum24/Portfolio-Images/main/images/automation-menu.png)

<details>
<summary><b>🔽 Click to view Module 1: Automated File Organizer</b></summary>

- Scans a target directory and automatically sorts files into categories:
  - `Documents` (`.pdf`, `.docx`, `.txt`, `.xlsx`, `.pptx`)
  - `Images` (`.jpg`, `.png`, `.gif`, `.bmp`)
  - `Archives` (`.zip`, `.rar`, `.tar`, `.gz`)
  - `Scripts` (`.py`, `.sh`, `.ps1`, `.js`, `.html`)
  - `Data` (`.csv`, `.json`, `.xml`, `.sql`)
  - `Other` (anything else)
- Uses `shutil.move` and `os.makedirs` for safe, non-destructive organization.
</details>

<details>
<summary><b>🔽 Click to view Module 2: System Health & Process Report</b></summary>

- Uses `psutil` to collect live OS, CPU, RAM, and disk usage.
- Lists the top 5 memory-consuming processes by PID and name.
- Exports a timestamped `system_report.txt` file for IT audits.

![System Report](https://raw.githubusercontent.com/sunsum24/Portfolio-Images/main/images/automation-report.png)
</details>

<details>
<summary><b>🔽 Click to view Module 3: CSV Spreadsheet Processor</b></summary>

- Reads raw enterprise CSV files (tested with 50 rows in `sample_data.csv`).
- Cleans whitespace, validates headers, and adds audit columns (`Processed_Date`, `Status`).
- Outputs a standardized `processed_summary.csv` ready for HR/Finance/IT review.

![CSV Output](https://raw.githubusercontent.com/sunsum24/Portfolio-Images/main/images/csv-processed.png)
</details>

---

## 🛠️ Prerequisites & Installation
```bash
pip install psutil
git clone https://github.com/sunsum24/Python-IT-Automation-Toolkit.git
cd Python-IT-Automation-Toolkit
