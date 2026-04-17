from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="cyber_project"
)

# 🔴 LOGIN ROUTE (SQL Injection)
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        cursor = db.cursor()

        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        cursor.execute(query)

        user = cursor.fetchone()

        if user:
            return "Login Successful 😈"
        else:
            return "Invalid Credentials ❌"

    return render_template('login.html')


# 🔴 XSS ROUTE
comments_list = []

@app.route('/comments', methods=['GET', 'POST'])
def comments():
    if request.method == 'POST':
        comment = request.form['comment']
        comments_list.append(comment)

    return render_template('comments.html', comments=comments_list)


# 🚀 RUN SERVER (ALWAYS LAST)
if __name__ == '__main__':
    app.run(debug=True)