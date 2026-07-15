# Project Work - Python & Database Analysis

A Python-based project focused on analyzing student-related data using PostgreSQL, generating reports, and identifying academic risk cases.

## Overview
This repository contains a Python script that connects to a PostgreSQL database, retrieves student academic and payment information, and produces useful outputs such as risk reports.

## What’s Included
- 1.py — main Python script for database interaction and analysis
- risk.json — JSON output containing low GPA risk records
- risk.txt — text report with student risk details
- questions.docx — project questions and task description

## Main Features
- Connect to a PostgreSQL database
- Query student, academic, and payment data
- Analyze GPA and attendance information
- Generate risk-based reports
- Demonstrate Python database integration and basic data processing

## Technologies Used
- Python
- PostgreSQL
- psycopg2
- JSON and text file output

## Getting Started
1. Install the required Python package:
   ```bash
   pip install psycopg2-binary
   ```
2. Make sure PostgreSQL is running and the database is available.
3. Update the database connection settings in the Python script.
4. Run the script:
   ```bash
   python 1.py
   ```

## Summary
This project is a practical example of using Python with a database to perform data analysis, generate reports, and support academic risk evaluation.
