"""Datetime: working with dates and times.
Use case: timestamps, schedules and date calculations.
Built into Python; no installation needed.
"""
from datetime import datetime, timedelta

now = datetime.now()
deadline = now + timedelta(days=7)
print("Current date and time:", now.strftime("%Y-%m-%d %H:%M"))
print("Date after 7 days:", deadline.strftime("%Y-%m-%d"))
