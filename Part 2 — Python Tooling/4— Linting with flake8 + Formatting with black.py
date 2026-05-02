# linting_demo.py
# ─────────────────────────────────────────────────────────────
# flake8 = LINTER  → reads your code, reports style violations
#                    but DOES NOT change any files
# black  = FORMATTER → rewrites your files to follow a style
#
# Install: pip install flake8 black
# ─────────────────────────────────────────────────────────────

# ── BEFORE black formats it (bad style) ──────────────────────

x=1+2                           # flake8: E225 missing whitespace around operator
def greet(name,age,city):       # flake8: E231 missing whitespace after ','
    print( "Hello "+name )      # flake8: E211, extra space inside parens
    if age>18:
        return True
    else:
        return False

my_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]  # too long!

# ── AFTER black runs (auto-formatted) ─────────────────────────

x = 1 + 2


def greet(name, age, city):
    print("Hello " + name)
    if age > 18:
        return True
    else:
        return False


my_list = [
    1, 2, 3, 4, 5, 6, 7, 8,
    9, 10, 11, 12, 13, 14, 15,
    16, 17, 18, 19, 20,
]


# ── Common flake8 error codes ─────────────────────────────────
# E1xx  Indentation
# E2xx  Whitespace
# E3xx  Blank lines
# E4xx  Imports
# E5xx  Line length
# E7xx  Statement (e.g. bare 'except:', comparison to None with ==)
# W     Warnings
# F     pyflakes (unused imports, undefined names)

# ── Terminal commands ─────────────────────────────────────────
# flake8 .                  check all files, report problems
# flake8 students/views.py  check one file
# black .                   format ALL files in place
# black --check .           dry run — show what would change
# black --diff .            show exact diff without writing

# ── Pre-commit hook (optional best practice) ──────────────────
# pip install pre-commit
# Runs black + flake8 automatically before every git commit
# .pre-commit-config.yaml:
# repos:
#   - repo: https://github.com/psf/black
#     hooks: [{id: black}]
#   - repo: https://github.com/pycqa/flake8
#     hooks: [{id: flake8}]