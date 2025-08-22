import sqlite3






def create_table():
    conn = sqlite3.connect('studyTracker.db')
    c = conn.cursor()


    user_table_query="""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        );"""

    c.execute(user_table_query)

    conn.commit()
    conn.close()
def register_user(username, email, password):
    conn = sqlite3.connect('studyTracker.db')
    cursor=conn.cursor()

    try:
        cursor.execute("INSERT INTO users(username,email,password) VALUES(?,?,?);",(username,email,password))
        conn.commit()
        result="User registered successfully"
    except sqlite3.IntegrityError:
        result="User already exists"

    conn.close()

    return result
def get_login(username):
    conn = sqlite3.connect('studyTracker.db')
    cursor=conn.cursor()


    cursor.execute("SELECT * FROM users WHERE username=?",(username,))
    user=cursor.fetchone()
    conn.close()

    return user


def login_user(username,email, password):

    conn = sqlite3.connect('studyTracker.db')
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND email=? AND password=? ",(username,email,password))
    user=cursor.fetchone()
    conn.close()

    return user is not None


def get_all_users():
    conn=sqlite3.connect('studyTracker.db')
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM users")
    users=cursor.fetchall()
    conn.close()
    return users
