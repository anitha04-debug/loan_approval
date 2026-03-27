from flask import Flask, render_template, request, redirect
import sqlite3
import pickle

app = Flask(__name__)

# ========================
# Database Create
# ========================

def create_table():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()


# ========================
# Load ML Model
# ========================

model = pickle.load(open("model.pkl","rb"))


# ========================
# Signup Page
# ========================

@app.route('/signup',methods=['GET','POST'])

def signup():

    if request.method=="POST":

        username=request.form['username']
        password=request.form['password']

        conn=sqlite3.connect("database.db")
        cur=conn.cursor()

        cur.execute("INSERT INTO users(username,password) VALUES (?,?)",(username,password))

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template("signup.html")


# ========================
# Login Page
# ========================

@app.route('/login',methods=['GET','POST'])

def login():

    if request.method=="POST":

        username=request.form['username']
        password=request.form['password']

        conn=sqlite3.connect("database.db")
        cur=conn.cursor()

        cur.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))

        user=cur.fetchone()

        conn.close()

        if user:

            return redirect('/home')

        else:

            return "Invalid Login"

    return render_template("login.html")


# ========================
# Home Page
# ========================

@app.route('/home')

def home():

    return render_template("home.html")


# ========================
# Prediction
# ========================

@app.route('/predict',methods=['POST'])

def predict():

 income=int(request.form['income'])

 loan=int(request.form['loan'])

 credit=int(request.form['credit'])

 age=int(request.form['age'])

 employment=int(request.form['employment'])

 property=int(request.form['property'])

 result=model.predict([[income,loan,credit,age,employment,property]])

 if result[0]==1:

  res="Loan Approved"

 else:

  res="Loan Rejected"

 return render_template("result.html",result=res)


# ========================
# Run Server
# ========================

if __name__=="__main__":

    app.run(debug=True)