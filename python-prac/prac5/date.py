from datetime import datetime

def valid_date(date_text):
    """RETURN TRUE if date_text is a real date in YYYY-MM-DD format"""
    try:
        datetime.strptime(date_text.strip(), '%Y-%m-%d')
        return True
    except:
        return False

# print(valid_date("2026-10-17"))
# print(valid_date("2026-02-30"))
# print(valid_date("2026/10/17"))
