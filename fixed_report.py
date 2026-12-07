import sqlite3

def load_enrollments(db_path):
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT enrollment_id, status, duration_hours FROM enrollments").fetchall()
    conn.close()
    return rows

def average_duration(rows):
    if not rows: return 0
    total = 0
    for _, _, hours in rows:
        if hours is not None:
            total += hours
    return total / len(rows)

def top_courses(rows, limit=3):
    counts = {}
    for row in rows:
        counts[row[0]] = counts.get(row[0], 0) + 1
    ordered = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    return ordered[:limit]

def find_by_status(rows, status):
    return [r for r in rows if r[1] == status]

def report_line(enrollment_id, status):
    return "Заявка " + str(enrollment_id) + " в статусе " + str(status)  
