# Secure Authentication System (Python, Console-Based)

## 📌 Project Overview
The **Secure Authentication System** is a console-based security prototype developed in Python that demonstrates core authentication and access control principles.

The project focuses on backend security logic rather than graphical interfaces, simulating how real-world systems manage user identity, permissions, and security events. This project was built as part of a cybersecurity learning initiative to practice secure coding, authentication workflows, and defensive mechanisms against common attacks.

## 🎯 System Purpose
The main goal of this system is to protect user accounts and sensitive operations through secure authentication mechanisms.

**Core objectives include:**
* **Secure user registration and login** using industry-standard practices.
* **Protection against brute-force login attempts** via automated account locking.
* **Role-based access control (RBAC)** to enforce privilege boundaries.
* **Security event tracking** through immutable audit logs.

## 🔐 Security Features Implemented

### 1. Password Hashing (bcrypt)
* User passwords are **never** stored in plaintext.
* Passwords are hashed using `bcrypt`, which includes automatic salting and a computational work factor.
* This makes password cracking attacks significantly harder and protects data at rest.

### 2. Account Lockout Protection
* After **three consecutive failed login attempts**, the account is automatically locked.
* This effectively prevents brute-force and credential-stuffing attacks.
* Locked accounts require administrator intervention to be restored.

### 3. Role-Based Access Control (RBAC)
* Users are assigned specific roles (e.g., `USER`, `ADMIN`).
* Sensitive features, such as viewing audit logs, are restricted exclusively to administrators.
* This enforces the **principle of least privilege**, reducing the attack surface.

### 4. Security Audit Logging
* All critical security events are logged to a dedicated database table, including:
    * Login attempts (Success/Failure)
    * Account lockouts
    * Unauthorized access attempts
* These logs support real-time monitoring, accountability, and forensic analysis.

## 🏗️ System Architecture
The system follows a tiered structure:

* **Application Layer**
    * `main.py`: The application entry point.
    * **Authentication module:** Handles secure login & registration workflows.
    * **Access control logic:** Enforces RBAC checks.
* **Data & Audit Layer**
    * **SQLite database:** persistent storage for user credentials and account state.
    * **Logging module:** dedicated system for recording security events.

## 🛠️ Technologies Used
* **Python 3.x** — Core programming language.
* **SQLite** — Embedded database for users and logs.
* **bcrypt** — Secure password hashing library.

## ▶️ How to Run the Project

1.  **Clone the repository** to your local machine.
2.  **Install dependencies** (ensure your virtual environment is active):
    ```bash
    pip install bcrypt
    ```
3.  **Initialize the database** (this creates the necessary tables):
    ```bash
    python -m database.db_init
    ```
4.  **Run the application**:
    ```bash
    python main.py
    ```

## 📸 Screenshots
Screenshots demonstrating system behavior are located in the `docs/screenshots/` folder. Examples include:
* Successful user registration.
* Account lockout message after failed attempts.
* Admin access to security audit logs.

## 📚 Learning Outcomes
This project demonstrates competency in:
* **Secure authentication design** (hashing, salting).
* **Defensive programming practices** (input validation, error handling).
* **Access control enforcement** (RBAC).
* **Security-focused backend development** (auditing, logging).

## 📌 Notes
* This is a console-based project by design to focus on logic and correctness.
* The system prioritizes backend security mechanisms over user interface development.

## ✅ Conclusion
The Secure Authentication System showcases essential cybersecurity concepts such as strong password hashing, role-based access control, account lockout mechanisms, and audit logging. These features collectively simulate a realistic and secure authentication workflow suitable for learning and demonstration purposes.