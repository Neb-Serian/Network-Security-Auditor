# Network Configuration Security Auditor

CS 158B - Network Management  
Group 6 | Fall 2026

## Project Overview

The Network Configuration Security Auditor is an offline 
Python application that evaluates synthetic network 
configuration files against predefined security policies.

The application identifies security misconfigurations, 
calculates a compliance score, and provides recommended 
corrections for failed security checks.

## Features

- Upload network configuration files in JSON format
- Evaluate eight predefined security policies
- Calculate configuration compliance scores
- Identify passed and failed security checks
- Display expected and actual configuration values
- Provide severity levels and recommended corrections
- Download audit reports in JSON format

## Technologies Used

- Python
- Streamlit
- JSON

## Security Policies

The application evaluates the following eight security policies:

1. Secure remote access using SSH
2. SNMPv3
3. Secure password storage
4. Security logging
5. Disabled unused network ports
6. Multi-factor authentication
7. Disabled shared administrator accounts
8. Default-deny access policy

## Installation

Make sure Python is installed before running the application.

Open a terminal in the project directory.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Start the application using:

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## How to Use

1. Click Browse files.
2. Select a JSON configuration from the configs folder.
3. Review the compliance score and security audit results.
4. Expand individual security checks to view their details.
5. Review recommended corrections for failed checks.
6. Download the audit report.

## Test Cases

| Configuration | Description | Expected Compliance |
|---|---|---|
| compliant.json | Normal behavior | 100% |
| noncompliant.json | Abnormal behavior | 25% |
| corrected.json | Defensive correction | 100% |

Supporting screenshots, audit reports, and test results 
are located in the evidence folder.

## Project Structure

network-security-auditor/
├── app.py
├── auditor.py
├── rules.py
├── requirements.txt
├── README.md
├── configs/
│   ├── compliant.json
│   ├── noncompliant.json
│   └── corrected.json
└── evidence/

## Limitations

The application only evaluates predefined security policies.
It does not detect active cyberattacks, outdated firmware,
or vulnerabilities outside its implemented security rules.

Passing a configuration audit does not guarantee complete 
network security.

## Disclaimer

This project is intended for educational purposes only.
All configurations and tests are synthetic and performed
offline. No actual network devices are accessed or modified.