from datetime import datetime

def log_action(text):
    """APPEND one timestamp to log.txt"""
    with open('log.txt', 'a')as file:
        file.write(f"{datetime.now(): %Y-%m-%d %H:%M}  {text}\n")