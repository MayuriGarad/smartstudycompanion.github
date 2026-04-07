import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# USERS
print("\nUsers Table Data:")
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for r in rows:
    print(r)

# NOTES
print("\nNotes Table Data:")
cursor.execute("SELECT * FROM notes")
rows = cursor.fetchall()
for r in rows:
    print(r)

# QUIZ
print("\nQuiz Table Data:")
cursor.execute("SELECT * FROM quiz")
rows = cursor.fetchall()
for r in rows:
    print(r)

# CHAT HISTORY
print("\nChat History Data:")
cursor.execute("SELECT * FROM chat_history")
rows = cursor.fetchall()
for r in rows:
    print(r)

# TIMETABLE
print("\nTimetable Data:")
cursor.execute("SELECT * FROM timetable")
rows = cursor.fetchall()
for r in rows:
    print(r)

conn.close()