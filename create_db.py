import sqlite3
def init_db(path="output/edu.db"):
    with sqlite3.connect(path) as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS students(email TEXT PRIMARY KEY, full_name TEXT, reg_date TEXT);
        CREATE TABLE IF NOT EXISTS courses(course_code TEXT PRIMARY KEY, title TEXT, price_rub INTEGER, default_format TEXT);
        CREATE TABLE IF NOT EXISTS enrollments(enrollment_id TEXT PRIMARY KEY, student_email TEXT, course_code TEXT, status TEXT, created_date TEXT, duration_hours INTEGER, format TEXT);
        """)
