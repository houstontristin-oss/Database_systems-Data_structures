import time
import sqlite3
import pandas as pd
import numpy as np

csv_file = "olympic_data_set1.csv"



print("\n--Load from Disk--")
"""LOAD"""

time1 = time.perf_counter()
df = pd.read_csv(csv_file)
time2 = time.perf_counter()
print(f"{'Pandas Load:':15} {time2-time1:10.8f}")

time1 = time.perf_counter()
conn = sqlite3.connect(":memory:")
df.to_sql("olympic", conn, if_exists='replace', index=False)
cur = conn.cursor()
time2 = time.perf_counter()
print(f"{'SQLite Load:':15} {time2-time1:10.8f}")



print("\n-- Select (Name, Team) --")
"""SELECT"""

time1 = time.perf_counter()
cur.execute('SELECT Name, Team FROM olympic;').fetchall()
time2 = time.perf_counter()
print(f"{'SQL Select:':18} {time2-time1:10.8}")

time1 = time.perf_counter()
df[['Name', 'Team']]
time2 = time.perf_counter()
print(f"{'Pandas Select:':18} {time2-time1:10.8f}")



print("\n-- Filter (Team == 'USA') --")
"""FILTER"""
time1 = time.perf_counter()
cur.execute('SELECT * FROM olympic WHERE Team="USA";').fetchall()
time2 = time.perf_counter()
print(f"{'SQL Filter:':18} {time2-time1:10.8f}")

time1 = time.perf_counter()
df[df['Team'] == 'USA']
time2 = time.perf_counter()
print(f"{'Pandas Filter:':18} {time2-time1:10.8f}")

print("\n--Sort By Age--")
"""SORT"""
time1 = time.perf_counter()
cur.execute('SELECT * FROM olympic ORDER BY Age;').fetchall()
time2 = time.perf_counter()
print(f"{'SQL Sort:':18} {time2-time1:10.8f}")

time1 = time.perf_counter()
df.sort_values(by='Age')
time2 = time.perf_counter()
print(f"{'Pandas Sort:':18} {time2-time1:10.8}")

print("\--Sort With Index on AGE--")
""" SORT w/ Index """
cur.execute("CREATE INDEX idx_age ON olympic(Age);")

time1 = time.perf_counter()
cur.execute('SELECT * FROM olympic ORDER BY Age;').fetchall()
time2 = time.perf_counter()
print(f"{'SQL Sort + Index:':18} {time2-time1:10.8f}")


print("\n --Group By TEAM (mean Age, count athletes)--")
""" GROUP BY """

time1 = time.perf_counter()
cur.execute('SELECT Team, AVG(age), COUNT(*) FROM olympic GROUP BY Team;').fetchall()
time2 = time.perf_counter()
print(f"{'SQL Groupby:':18} {time2-time1:10.8f}")

time1 = time.perf_counter()
df.groupby("Team").agg({'Age': 'mean', 'ID':'count'})
time2 = time.perf_counter()
print(f"{'Pandas Groupby:':18} {time2-time1:10.8f}")

