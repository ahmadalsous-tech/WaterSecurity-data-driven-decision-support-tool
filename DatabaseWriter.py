import sqlite3
import time

# File and database paths
txt_path = "water_level.txt"
db_path = "water_levels.db"

# Connect to (or create) the database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS water_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    level REAL
)
""")
conn.commit()

# Read from text file
with open(txt_path, "r") as f:
    lines = [line.strip() for line in f if line.strip()]

# Insert each line as a record
for line in lines:
    try:
        level = float(line)
    except ValueError:
        print(f"Skipping invalid value: {line}")
        continue

    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO water_data (timestamp, level) VALUES (?, ?)", (timestamp, level))
    conn.commit()

conn.close()
print(f"✅ Imported {len(lines)} readings from '{txt_path}' into '{db_path}'")
