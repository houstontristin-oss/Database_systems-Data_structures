import sqlite3
import random
import datetime
from pathlib import Path

DB_PATH = Path("gym.db")

# Generate classes
CLASSES = [
    ("Yoga","Gentle flow for all levels"),
    ("HIIT","High intensity interval training"),
    ("Spin","Indoor cycling"),
    ("Pilates","Core strength and mobility"),
    ("Zumba","Dance cardio")
]

# Generate staff
STAFF = [
    ("Alex Morgan","Trainer"),
    ("Jamie Lee","Instructor"),
    ("Taylor Rivers","Trainer"),
    ("Morgan Park","FrontDesk"),
    ("Sam Rivera","Manager")
]

#Generate members
MEMBERS = [
    ("Maya Reed","maya@example.com","555-0101","monthly"),
    ("Liam Chen","liam@example.com","555-0102","annual"),
    ("Sophia Patel","sophia@example.com","555-0103","student"),
    ("Noah Kim","noah@example.com","555-0104","monthly"),
    ("Olivia Park","olivia@example.com","555-0105","monthly"),
    ("Ethan Brown","ethan@example.com","555-0106","trial")
]

# Generate non-members
NONMEMBERS = [
    ("Aaron Guest","aaron.guest@example.com","555-0201"),
    ("Tina Visitor","tina.visit@example.com","555-0202")
]

def iso_date(days_offset=0):
    return (datetime.date.today() + datetime.timedelta(days=days_offset)).isoformat()

def iso_datetime(days_offset=0, hour=10, minute=0):
    d = datetime.datetime.combine(datetime.date.today() + datetime.timedelta(days=days_offset),
                                  datetime.time(hour, minute))
    return d.strftime("%Y-%m-%d %H:%M")

def create_and_seed():
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(str(DB_PATH))
    cur = conn.cursor()
    with open("schema.sql", "r") as f:
        cur.executescript(f.read())

    # Insert classes
    for name, desc in CLASSES:
        cur.execute("INSERT INTO Class (name, description) VALUES (?,?)", (name, desc))
    conn.commit()

    # Insert staff
    for name, role in STAFF:
        cur.execute("INSERT INTO Staff (name, role) VALUES (?, ?)", (name, role))
    conn.commit()

    # Insert members
    join = iso_date(-120)
    for name,email,phone,memtype in MEMBERS:
        cur.execute(
            "INSERT INTO Member (name,email,phone,join_date,membership_type,active) VALUES (?,?,?,?,?,1)",
            (name,email,phone,join,memtype)
        )
    conn.commit()

    # Insert nonmembers
    cur.execute(
        "INSERT INTO NonMember (name,email,phone,visit_count) VALUES (?,?,?,?)",
        (name, email, phone, 0)
    )

    # Create a few sessions (next 10 days)
    cur.execute("SELECT class_id FROM Class")
    classes = [r[0] for r in cur.fetchall()]
    cur.execute("SELECT staff_id FROM Staff WHERE role IN ('Trainer','Instructor')")
    instructors = [r[0] for r in cur.fetchall()]
    for day in range(1, 12):
        # two sessions per day
        for cls in random.sample(classes, 2):
            instr = random.choice(instructors)
            date = iso_date(day)
            start = f"{8 + random.randint(0,8)}:00"
            capacity = random.choice([12,15,20])
            cur.execute("INSERT INTO ClassSession (class_id,instructor_id,date,start_time,capacity) VALUES (?,?,?,?,?)",
                        (cls, instr, date, start, capacity))
    conn.commit()

    # Create random attendance and payments
    cur.execute("SELECT session_id FROM ClassSession")
    sessions = [r[0] for r in cur.fetchall()]
    cur.execute("SELECT member_id FROM Member")
    member_ids = [r[0] for r in cur.fetchall()]

    for s in sessions:
        # random number of attendees
        attendees = random.randint(2, min(8, len(member_ids)))
        sampled = random.sample(member_ids, attendees)
        for m in sampled:
            status = 'attended' if random.random() > 0.1 else 'no-show'
            checkin = iso_datetime(random.randint(0,11), hour=9 + random.randint(0,6))
            cur.execute("INSERT INTO Attendance (session_id, member_id, status, checkin_time) VALUES (?,?,?,?)",
                        (s, m, status, checkin))
    conn.commit()

    # Payments
    for m in member_ids:
        for i in range(random.randint(1,3)):
            amount = random.choice([35.0,50.0,120.0])
            d = iso_date(-30 * (i+1))
            method = random.choice(['card','cash','online'])
            cur.execute("INSERT INTO Payment (member_id, amount, date, method) VALUES (?,?,?,?)",
                        (m, amount, d, method))
    conn.commit()

    print(f"Seeded database at {DB_PATH}")
    conn.close()

if __name__ == "__main__":
    create_and_seed()
