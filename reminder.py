from datetime import datetime, timedelta
from database import get_items

def check_expiry():
    items = get_items()
    today = datetime.today()
    print("\n--- Expiry Check ---")
    for item in items:
        item_id, name, qty, expiry = item
        expiry_date = datetime.strptime(expiry, "%Y-%m-%d")
        days_left = (expiry_date - today).days
        if days_left < 0:
            print(f"{name} (x{qty}) has expired!")
        elif days_left <= 3:
            print(f"{name} (x{qty}) will expire in {days_left} days.")
