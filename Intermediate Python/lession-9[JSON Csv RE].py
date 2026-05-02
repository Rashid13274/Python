# ─────────────────────────────────────────────
# INTERMEDIATE L9 — JSON, CSV & Regex
# json  → format for APIs and config files
# csv   → format for spreadsheet/tabular data
# re    → pattern matching and validation in strings
# ─────────────────────────────────────────────

import json, csv, re

# ════════════════════════════════════════════════
# JSON — the language of web APIs
# ════════════════════════════════════════════════

user = {"id": 1, "name": "Rashid", "skills": ["Python", "JS"], "active": True}

# dict → JSON string (for sending to API or saving)
json_str = json.dumps(user, indent=2)
print(json_str)
print(type(json_str))    # <class 'str'>

# JSON string → dict (receiving API response)
api_resp = '{"status":"ok","data":{"id":42}}'
parsed   = json.loads(api_resp)
print(parsed["data"]["id"])   # 42

# dict → JSON file
with open("user.json", "w") as f:
    json.dump(user, f, indent=2)

# JSON file → dict
with open("user.json") as f:
    data = json.load(f)
print(data["name"])     # Rashid


# ════════════════════════════════════════════════
# CSV — tabular data
# ════════════════════════════════════════════════

rows = [["Name","Dept","Salary"],["Rashid","Backend",85000],["Ali","Frontend",72000]]

with open("staff.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("staff.csv") as f:
    for row in csv.DictReader(f):
        print(f"{row['Name']:10} | ₹{row['Salary']}")


# ════════════════════════════════════════════════
# REGULAR EXPRESSIONS — pattern matching
# ════════════════════════════════════════════════

text = "Email dev@example.com or support@site.org for help."
email_re = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Find first match
match = re.search(email_re, text)
print(match.group())         # dev@example.com

# Find ALL matches
print(re.findall(email_re, text))   # both emails

# Replace matched text
log      = "User 9876543210 failed login"
safe_log = re.sub(r'\b\d{10}\b', '[REDACTED]', log)
print(safe_log)

# Validate full string (^ = start, $ = end)
def is_valid_email(e):
    return bool(re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', e))

def is_indian_mobile(p):
    return bool(re.match(r'^[6-9]\d{9}$', p))

print(is_valid_email("rashid@gmail.com"))  # True
print(is_valid_email("not-an-email"))      # False
print(is_indian_mobile("9876543210"))      # True

# ── Regex quick reference ──────────────────────
# \d       digit [0-9]
# \w       word char [a-zA-Z0-9_]
# \s       whitespace
# .        any char except newline
# +        one or more
# *        zero or more
# ?        optional (zero or one)
# {n,m}    between n and m times
# ^        start of string
# $        end of string
# [abc]    a or b or c
# [^abc]   NOT a, b, or c