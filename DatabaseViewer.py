import sqlite3

conn = sqlite3.connect("water_levels.db")
cursor = conn.cursor()

# Show the first few rows
cursor.execute("SELECT * FROM water_data LIMIT 10")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
