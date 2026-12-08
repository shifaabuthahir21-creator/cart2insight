import sqlite3

conn = sqlite3.connect("cart2insights.db")
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")

tables = cursor.fetchall()

print("Tables in Database:")
for table in tables:
    print(table[0])

print("Total Tables:", len(tables))

conn.close()
