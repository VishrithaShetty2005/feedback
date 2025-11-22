import sqlite3

connection=sqlite3.connect("feedback form.db")
cursor=connection.cursor()

cmd="""
CREATE TABLE IF NOT EXISTS FEEDBACK(
id integer primary key,
fullname text not null,
usn varchar(10) not null,
contact varchar(10) not null,
email text not null,
message text not null
)
"""
cursor.execute(cmd)
connection.commit()
cmd="INSERT INTO FEEDBACK(fullname,usn,contact,email,message)values(?,?,?,?,?)"
cursor.execute(cmd,('Vishritha','accd123','7975024585','vish@12345.com','this is good time to learn devops'))
connection.commit()
f = cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)
connection.close()                                                                                                         