import sqlite3
import os

# 1. Create database
connection = sqlite3.connect("database.db")
print("Database created successfully")

# 2. Create cursor
cursor = connection.cursor()

# 3. List attached databases
cursor.execute("PRAGMA database_list")

print("\nAvailable databases:")
for db in cursor.fetchall():
    print(db)

# 4. Close connection
connection.close()

# 5. Delete database
# os.remove("database.db")

# print("\nDatabase deleted successfully")






