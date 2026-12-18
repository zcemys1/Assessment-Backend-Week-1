"""Functions for working with dates."""

from datetime import datetime, date



def convert_to_datetime(date_val: str) -> datetime:
    if not isinstance(date_val,str):
        raise TypeError("Date must be a string")
    if date_val == "":
        raise ValueError("Date cannot be empty")
    
    time_format = "%d.%m.%Y"
    try:
        dt = datetime.strptime(date_val,time_format)
    except ValueError:
        raise ValueError("Unable to convert value to datetime.")
    return dt


def get_days_between(first: datetime, last: datetime) -> int:

    if not isinstance(first,datetime) or not isinstance(last,datetime) :
        raise TypeError("Datetimes required.")
    

    difference = last - first
    return difference.days



def get_day_of_week_on(date_val: datetime) -> str:
    if not isinstance(date_val, datetime):
        raise TypeError("Datetime required.")
    
    return date_val.strftime("%A")

def get_current_age(birthdate: date) -> int:
    if not isinstance(birthdate,date):
        raise TypeError("Date required.")

    today = date.today()

    age = today.year - birthdate.year

    if today.month < birthdate.month:
        age -= 1
    if today.month == birthdate.month and today.day < birthdate.day:
        age -= 1
    return age