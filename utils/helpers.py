"""Helper utilities: date parsing and formatting."""
from dateutil import parser
from datetime import datetime


def parse_date(s: str):
    if not s:
        return None
    try:
        return parser.parse(s)
    except Exception:
        return None


def format_date(dt):
    if not dt:
        return None
    if isinstance(dt, str):
        return dt
    if isinstance(dt, datetime):
        return dt.strftime("%Y-%m-%d")
    return str(dt)
