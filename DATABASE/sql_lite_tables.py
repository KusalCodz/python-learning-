import sqlite3

# Connect to database
connection = sqlite3.connect("database.db")

# Create cursor
cursor = connection.cursor()

# 1. Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    salary DECIMAL(10, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

print("Table created successfully")

# 2. List tables
cursor.execute("""
SELECT name FROM sqlite_master
WHERE type = 'table'
AND name NOT LIKE 'sqlite_%'
""")

print("\nAvailable tables:")

for table in cursor.fetchall():
    print(table[0])

# Save changes
connection.commit()

# Close connection
connection.close()