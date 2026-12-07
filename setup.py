import csv, json, re, sqlite3, unittest, xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent

files = {
"validators.py": '''import re
RE_ID = re.compile(r"^EDU-(?P<y>\\d{4})(?P<m>\\d{2})-(?P<n>\\d{4})$")
RE_EMAIL = re.compile(r"^[\\w.+-]+@[\\w-]+\\.[\\w.-]+$")
RE_DATE = re.compile(r"^(?P<y>\\d{4})-(?P<m>\\d{2})-(?P<d>\\d{2})$")
RE_COURSE = re.compile(r"^[A-Z]{2}-\\d{3}$")
def ok_id(v): return isinstance(v,str) and RE_ID.fullmatch(v) is not None
def ok_email(v): return isinstance(v,str) and bool(v) and RE_EMAIL.fullmatch(v) is not None
def ok_date(v): return RE_DATE.fullmatch(v or "") is not None
def ok_course(v): return RE_COURSE.fullmatch(v or "") is not None
def ok_status(v): return v in {"new","on_review","enrolled","completed","paused","cancelled"}
def ok_dur(v):
    try: return int(v) >= 0
    except: return False
''',
"create_db.py": '''import sqlite3
def init_db(path="edu.db"):
    with sqlite3.connect(path) as c:
        c.executescript("""CREATE TABLE IF NOT EXISTS students(email TEXT PRIMARY KEY, full_name TEXT, reg_date TEXT);
        CREATE TABLE IF NOT EXISTS courses(course_code TEXT PRIMARY KEY, title TEXT, price_rub INTEGER, default_format TEXT);
        CREATE TABLE IF NOT EXISTS enrollments(enrollment_id TEXT PRIMARY KEY, student_email TEXT, course_code TEXT, status TEXT, created_date TEXT, duration_hours INTEGER, format TEXT);""")
''',
"etl_import.py": '''import csv, sqlite3, validators as v
def load(p):
    with open(p,encoding="utf-8-sig",newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]
def run():
    courses = {r["course_code"] for r in load("data/final/courses.csv")}
    rows = load("data/final/enrollments_raw.csv")
    ok, bad = [], []
    for r in rows:
        if not v.ok_id(r["enrollment_id"]): bad.append(r)
        elif not v.ok_email(r["student_email"]): bad.append(r)
        elif r["course_code"] not in courses: bad.append(r)
        else: ok.append(r)
    with sqlite3.connect("edu.db") as c:
        c.executemany("INSERT OR IGNORE INTO enrollments VALUES(?,?,?,?,?,?,?)", [(r["enrollment_id"],r["student_email"],r["course_code"],r["status"],r["created_date"],int(r["duration_hours"]),r["format"]) for r in ok])
    return len(ok), len(bad)
''',
"run_all.py": '''import create_db, etl_import
create_db.init_db()
print("Загружено валидных заявок:", etl_import.run()[0])
print("Отклонено ошибочных:", etl_import.run()[1])
print("ГОТОВО")
'''
}

for name, code in files.items():
    (BASE / name).write_text(code, encoding="utf-8")

print("Готово! Теперь запусти run_all.py")