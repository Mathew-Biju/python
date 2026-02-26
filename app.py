from flask import Flask,render_template

import mysql.connector

DB_CONFIG ={
    'host':'localhost',
    'user':'root',
    'password':'root',
    'database':'training'
}
 
app=Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/user/add")
def add_user():
    conn=get_db_connection()
    cursor=conn.cursor()
    sql="INSERT INTO users (name,email)VALUES(%s,%s)"
    values=('Mathew','mathewbiju2004@gamil.com')
    cursor.execute(sql,values)
    conn.commit()
    cursor.close()
    conn.close()
    return "User added succesfully"

@app.route("/")
def Home():
    return "Hello World"

@app.route("/second")
def second():
    return "second page"
@app.route("/user/<username>")
def users(username):
    return f"<h1> Hello {username} welcome to programming</h1> "
app.run(debug=True)
