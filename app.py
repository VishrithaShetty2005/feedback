from flask import Flask,render_template,request
import sqlite3
app=Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")
@app.route('/submit',methods=['POST'])
def submit():
    fullname=request.form.get('fullname')
    usn=request.form.get('usn')
    contact=request.form.get('contact') 
    email=request.form.get('email')
    message=request.form.get('message')
    connection = sqlite3.connect("feedback form.db")
    cursor = connection.cursor()
    cursor.execute("INSERT INTO FEEDBACK(fullname, usn, contact, email, message) VALUES (?, ?, ?, ?, ?)", (fullname, usn, contact, email, message))
    connection.commit()
    feedbacks = cursor.execute("select fullname,message from FEEDBACK").fetchall()
    return feedbacks
    return "Hello"+fullname 

if __name__=='__main__':
    app.run(debug=True)


