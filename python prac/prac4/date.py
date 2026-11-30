from datetime import datetime

def valid_date(date_text):
    """RETURN TRUE if date_text is a real date in YYYY-DD-MM format"""
    try:
        datetime.strptime(date_text.strip(), "%Y-%d-%m")
        return True
    except:
        return False


# print(valid_date("2026-30-11"))
# print(valid_date("2026-30-02"))
# print(valid_date("2026/30/11"))