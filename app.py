from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="votingdb"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/register', methods=['POST'])
def register():

    username = request.form['username']
    password = request.form['password']

    cursor.execute(
        "INSERT INTO users(username,password) VALUES(%s,%s)",
        (username,password)
    )

    db.commit()

    return "<h2>Registration Successful ✅</h2><a href='/'>Login Now</a>"


@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username,password)
    )

    user = cursor.fetchone()

    if user:
        return """
        <h1 style='color:green'>
        Vote Submitted Successfully ✅
        </h1>
        """

    return """
    <h2 style='color:red'>
    Invalid Login ❌
    </h2>
    <a href='/'>Try Again</a>
    """


if __name__ == '__main__':
    app.run(debug=True)