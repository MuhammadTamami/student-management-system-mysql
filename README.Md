# Student Management System (Python + MySQL)

A CLI-based Student Management System built using Python, Object-Oriented Programming (OOP), and MySQL database integration.

This project includes login authentication and full CRUD operations for managing student data.

---

## Features

* Admin Login System
* Add Student Data
* View All Students
* Search Student by Name
* Update Student Information
* Delete Student Data
* MySQL Database Integration
* CLI (Command Line Interface)

---

## Technologies Used

* Python
* MySQL
* mysql.connector
* Object-Oriented Programming (OOP)
* Git & GitHub

---

## Database Structure

### Table: mahasiswa

* id
* nama
* umur
* jurusan

### Table: users

* id
* username
* password

---

## How to Run

1. Install Python
2. Install MySQL
3. Install mysql connector:

```bash
pip install mysql-connector-python
```

4. Create database:

```sql
student_db
```

5. Create required tables (`mahasiswa` and `users`)
6. Run the project:

```bash
python sms.py
```

---

## Future Improvements

* GUI Version using Tkinter
* Web Version using Flask / Laravel
* Password Hashing
* Admin Dashboard
* Export to Excel / PDF

---

## Author

Muhammad Tamami
