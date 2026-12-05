import sqlite3
import matplotlib.pyplot as plt
from collections import defaultdict
import datetime

# Connect to the SQLite database
conn = sqlite3.connect("gym.db")
cur = conn.cursor()

# -------------------------
# 1. Most Popular Classes
# -------------------------
cur.execute("""
    SELECT c.name, COUNT(a.attendance_id) as attendees
    FROM Attendance a
    JOIN ClassSession s ON a.session_id = s.session_id
    JOIN Class c ON s.class_id = c.class_id
    WHERE a.status='attended'
    GROUP BY c.name
    ORDER BY attendees DESC
""")
results = cur.fetchall()
classes = [row[0] for row in results]
attendees_counts = [row[1] for row in results]

plt.figure(figsize=(10,5))
plt.bar(classes, attendees_counts, color='skyblue')
plt.xticks(rotation=45, ha='right')
plt.ylabel("Number of Attendees")
plt.title("Most Popular Classes")
plt.tight_layout()
plt.show()

# -------------------------
# 2. Average Attendance per Session
# -------------------------
cur.execute("""
    SELECT s.session_id, COUNT(a.attendance_id) as attendees
    FROM ClassSession s
    LEFT JOIN Attendance a ON s.session_id = a.session_id AND a.status='attended'
    GROUP BY s.session_id
""")
session_counts = [row[1] for row in cur.fetchall()]
average_attendance = sum(session_counts)/len(session_counts) if session_counts else 0
print(f"Average attendance per session: {average_attendance:.2f}")

# -------------------------
# 3. Attendance Over Time
# -------------------------
cur.execute("""
    SELECT s.date, COUNT(a.attendance_id) as attendees
    FROM ClassSession s
    LEFT JOIN Attendance a ON s.session_id = a.session_id AND a.status='attended'
    GROUP BY s.date
    ORDER BY s.date
""")
date_results = cur.fetchall()
dates = [datetime.datetime.strptime(row[0], "%Y-%m-%d") for row in date_results]
attendees_by_date = [row[1] for row in date_results]

plt.figure(figsize=(10,5))
plt.plot(dates, attendees_by_date, marker='o', linestyle='-', color='green')
plt.xticks(rotation=45, ha='right')
plt.ylabel("Number of Attendees")
plt.title("Attendance Trend Over Time")
plt.tight_layout()
plt.show()

# -------------------------
# 4. Optional: Print Top 5 Sessions
# -------------------------
cur.execute("""
    SELECT s.session_id, c.name, COUNT(a.attendance_id) as attendees
    FROM ClassSession s
    JOIN Class c ON s.class_id = c.class_id
    LEFT JOIN Attendance a ON s.session_id = a.session_id AND a.status='attended'
    GROUP BY s.session_id
    ORDER BY attendees DESC
    LIMIT 5
""")
top_sessions = cur.fetchall()
print("\nTop 5 Sessions by Attendance:")
for sess in top_sessions:
    print(f"Session ID {sess[0]} ({sess[1]}): {sess[2]} attendees")

# Close DB connection
conn.close()
