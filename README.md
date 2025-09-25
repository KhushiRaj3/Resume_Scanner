
# 📂 ATS Resume Keyword Scanner (GUI Version)

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Project Overview

The ATS Resume Keyword Scanner is a **desktop application built with Python** that scans PDF resumes against job descriptions.  
It highlights skills found, missing skills, and gives an ATS match score.  

**Tech Used:** Python, Tkinter (GUI), PyPDF2 (PDF parsing), Regular Expressions

---

## Features

- Browse & select PDF resumes  
- Paste or type job description  
- Input skills to check (comma separated)  
- Scan resume to get:
  - ✅ Found Skills
  - ❌ Missing Skills
  - 📊 ATS Match Score  
- Scrollable, user-friendly GUI

---

## How to Run

1. Clone the repo:
```bash
git clone https://github.com/YOUR_USERNAME/ATS-Resume-Scanner.git
```

2. Navigate to the project folder:
```bash
cd ATS-Resume-Scanner
```


3.Install dependencies:
```bash
python -m pip install -r requirements.txt
```

4.Run the app:
```bash
python resume_scanner.py
```
Example Output
```bash
✅ Found Skills: Python, SQL, AWS

❌ Missing Skills: Machine Learning, Cloud, Deep Learning

📊 ATS Match Score: 50%
```
Future Improvements
```bash
Batch scan multiple resumes

Export results to Excel/CSV

Highlight found/missing skills with colors

Web/Streamlit version
```
License
```bash
MIT License


Permission is hereby granted, free of charge, to any person obtaining a copy...

```
---
