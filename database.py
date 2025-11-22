import sqlite3

connection = sqlite3.connect("feedback form.db")
cursor = connection.cursor()

# Drop old table
cursor.execute("DROP TABLE IF EXISTS FEEDBACK")

# Create fresh table
cmd = """
CREATE TABLE IF NOT EXISTS FEEDBACK(
    id INTEGER PRIMARY KEY,
    fullname TEXT NOT NULL,
    usn VARCHAR(10) NOT NULL,
    contact VARCHAR(10) NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()

# Insert data
cmd = "INSERT INTO FEEDBACK(fullname, usn, contact, email, message) VALUES (?, ?, ?, ?, ?)"
cursor.execute(cmd, ('Vishritha', 'accd123', '7975024585', 'vish@12345.com', 'this is good time to learn devops'))
connection.commit()

# Fetch and print data
f = cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)

connection.close()
