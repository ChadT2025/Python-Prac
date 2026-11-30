from datetime import datetime

def validate_date(date_text):
    """Return True if date_text is a real date in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_text.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False

# print(validate_date("2026-11-26"))
# print(validate_date("2026-02-30"))
# print(validate_date("2026/11/26"))


