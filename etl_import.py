import csv, sqlite3, validators as v

def load(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]

def run():
    courses = {r["course_code"] for r in load("data/final/courses.csv")}
    rows = load("data/final/enrollments_raw.csv")
    ok, bad = [], []
    
    for r in rows:
        if not v.ok_id(r.get("enrollment_id")): bad.append(r)
        elif not v.ok_email(r.get("student_email")): bad.append(r)
        elif r.get("course_code") not in courses: bad.append(r)
        elif not v.ok_status(r.get("status")): bad.append(r)
        elif not v.ok_dur(r.get("duration_hours")): bad.append(r)
        elif not v.ok_date(r.get("created_date")): bad.append(r)
        else: ok.append(r)
        
    with sqlite3.connect("output/edu.db") as c:
        c.executemany("INSERT OR IGNORE INTO enrollments VALUES(?,?,?,?,?,?,?)", 
                      [(r["enrollment_id"], r["student_email"], r["course_code"], 
                        r["status"], r["created_date"], int(r["duration_hours"]), r["format"]) for r in ok])
    return len(ok), len(bad)  
