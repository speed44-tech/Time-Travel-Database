# Time Travel Database
### Automatic Change Tracking and Recovery Using MySQL Triggers

## Project Overview
The Time Travel Database is a database management project that automatically tracks changes made to employee records using MySQL triggers.

It maintains a history of database operations and allows users to view employee records as they existed at a selected point in time. It also includes a recovery procedure to restore deleted employee records.

## Features
- Automatic change tracking using MySQL triggers.
- History logging for INSERT, UPDATE and DELETE operations.
- Records operation type, user and timestamp.
- View employee records at a selected past time.
- Restore deleted employee records using a stored procedure.
- Audit history of database operations.
- Flask-based web interface.
- MySQL database backup and recovery.

## Technologies Used
- Python
- Flask
- MySQL 8.0
- MySQL Triggers
- Stored Procedures
- HTML
- CSS

## Project Structure

```text
Time-Travel-Database/
├── app.py
├── database/
│   └── timetravel_backup.sql
├── requirements.txt
├── .gitignore
└── README.md
cd ~/Time-Travel-Database

cat > README.md <<'EOF'
# Time Travel Database
### Automatic Change Tracking and Recovery Using MySQL Triggers

## Project Overview
The Time Travel Database is a database management project that automatically tracks changes made to employee records using MySQL triggers.

It maintains a history of database operations and allows users to view employee records as they existed at a selected point in time. It also includes a recovery procedure to restore deleted employee records.

## Features
- Automatic change tracking using MySQL triggers.
- History logging for INSERT, UPDATE and DELETE operations.
- Records operation type, user and timestamp.
- View employee records at a selected past time.
- Restore deleted employee records using a stored procedure.
- Audit history of database operations.
- Flask-based web interface.
- MySQL database backup and recovery.

## Technologies Used
- Python
- Flask
- MySQL 8.0
- MySQL Triggers
- Stored Procedures
- HTML
- CSS

## Project Structure

```text
Time-Travel-Database/
├── app.py
├── database/
│   └── timetravel_backup.sql
├── requirements.txt
├── .gitignore
└── README.md


eof
