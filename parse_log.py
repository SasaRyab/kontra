import csv, re

def parse_audit_log():
    clean_rows = []
    pattern = re.compile(r'(INFO|WARNING|ERROR)\s*,+\s*(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s*,.*?[\'"](EDU-\d{6}-\d{4})[\'"].*')
    
    with open("data/final/audit_messy.log", "r", encoding="utf-8-sig") as f:
        for line in f:
            match = pattern.search(line)
            if match:
                level, date, edu_id = match.groups()
                action = line.split(edu_id)[-1].strip(" ,'\"\n")
                clean_rows.append({"level": level.strip(), "date": date.strip(), "enrollment_id": edu_id.strip(), "action": action})
    
    with open("output/audit_clean.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["level", "date", "enrollment_id", "action"])
        writer.writeheader()
        writer.writerows(clean_rows)
    print(f"✅ Лог очищен: output/audit_clean.csv ({len(clean_rows)} записей)")

if __name__ == "__main__":
    parse_audit_log()  
