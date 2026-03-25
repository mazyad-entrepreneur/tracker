import json
import datetime
import os

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(entries):
    with open(DATA_FILE, "w") as f:
        json.dump(entries, f)

def add_entry(subject):
    entries = load_data()
    entries.append({
        "date": str(datetime.date.today()),
        "subject": subject
    })
    save_data(entries)
    print(f"✅ Logged: {subject}")

def calculate_streak(entries):
    if not entries:
        return 0
    dates = sorted(set(e["date"] for e in entries), reverse=True)
    streak = 1
    for i in range(1, len(dates)):
        d1 = datetime.date.fromisoformat(dates[i-1])
        d2 = datetime.date.fromisoformat(dates[i])
        if (d1 - d2).days == 1:
            streak += 1
        else:
            break
    return streak

def show_log():
    entries = load_data()
    if not entries:
        print("No entries yet.")
        return
    for e in entries:
        print(f"{e['date']} → {e['subject']}")
    print(f"\n🔥 Current streak: {calculate_streak(entries)} day(s)")

print("1. Log revision")
print("2. Show log")
print("3. Delete last entry")
choice = input("Choose: ")

if choice == "1":
    subject = input("What did you revise? ")
    add_entry(subject)
    entries = load_data()
    print(f"🔥 Streak: {calculate_streak(entries)} day(s)")
elif choice == "2":
    show_log()
elif choice == "3":
    entries = load_data()
    if entries:
        removed = entries.pop()
        save_data(entries)
        print(f"🗑️ Deleted: {removed['subject']}")
    else:
        print("Nothing to delete.")
