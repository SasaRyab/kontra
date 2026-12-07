import re
RE_ID = re.compile(r"^EDU-(?P<y>\d{4})(?P<m>\d{2})-(?P<n>\d{4})$")
RE_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
RE_DATE = re.compile(r"^(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})$")
RE_COURSE = re.compile(r"^[A-Z]{2}-\d{3}$")

def ok_id(v): return isinstance(v,str) and RE_ID.fullmatch(v) is not None
def ok_email(v): return isinstance(v,str) and bool(v) and RE_EMAIL.fullmatch(v) is not None
def ok_date(v): return RE_DATE.fullmatch(v or "") is not None
def ok_course(v): return RE_COURSE.fullmatch(v or "") is not None
def ok_status(v): return v in {"new","on_review","enrolled","completed","paused","cancelled"}
def ok_dur(v):
    try: return int(v) >= 0
    except: return False  
