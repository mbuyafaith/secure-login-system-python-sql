# Secure Login System — Python, SQL, Windows

A secure login system built by Faith Mbuya to demonstrate secure coding, password protection, and brute-force prevention.

## Features
- **Bcrypt Password Hashing:** Passwords are never stored in plain text
- **SQL Injection Protection:** Uses parameterized queries (?, ?) — no direct string concatenation
- **XSS Protection:** Input validation and stripping of user input
- **Account Lockout:** Account locks after 3 failed attempts to prevent brute-force attacks
- **SQLite Database:** Lightweight, easy to run locally

## Tools Used
- Python
- SQLite (SQL)
- Bcrypt
- Windows

## How to Run
1. Install Python
2. Install dependencies:
   pip install -r requirements.txt
3. Run the app:
   python login.py
4. Choose 1 to Register, 2 to Login

## What I Learned
- How to hash passwords securely with bcrypt
- How SQL Injection works and how to prevent it with parameterized queries
- How to implement account lockout to stop brute-force attacks
- How to document login issues and root causes

## Author
Faith Mbuya — Computer Science Professional
LinkedIn: linkedin.com/in/faith-mbuya | GitHub: github.com/mbuyafaith
