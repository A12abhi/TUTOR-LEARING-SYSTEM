from flask import Flask, request, render_template,redirect,session,jsonify, url_for
import sqlite3 as sql
import random
import os
from os.path import join, dirname, realpath
from werkzeug.utils import secure_filename
from werkzeug.datastructures import  FileStorage

UPLOADS_PATH = join(dirname(realpath(__file__)), 'static\\images')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super secret key'

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register")
def register():
     return render_template("register.html")

@app.route("/exams")
def exams():
    return render_template("exams.html")

@app.route("/home")
def home():
    return render_template("home.html")


@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/video')
def video():
    return render_template('video.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/team')
def team():
    return render_template('team.html')

@app.route('/courses')
def courses():
    return render_template('courses.html')

@app.route('/no')
def no():
    return render_template('no.html')


@app.route('/testimonial')
def testimonial():
    return render_template('testimonial.html')

@app.route('/certificate')
def certificate():
    return render_template('certificate.html')

@app.route('/Test')
def Test():
    return render_template('Test.html')

@app.route('/vv')
def vv():
    return render_template('vv.html')


@app.route('/Adminlog')
def Adminlog():
    return render_template('Adminlog.html')

@app.route('/rege')
def rege():
    return render_template('rege.html')


@app.route("/regAction", methods = ["GET","POST"])
def regAction():
    msg=None
    if(request.method=="POST"):
        if (request.form["username"]!="" and request.form["password"]!=""and request.form["phone"]!=""and request.form["gender"]!="" ):
            name = request.form["username"]
            pasword = request.form["password"]
            phone = request.form["phone"]
            gender = request.form["gender"]
                       
            with sql.connect("demo.db") as con:
                c=con.cursor()
                c.execute("INSERT INTO  register(username,password,phone,gender) VALUES('"+name+"','"+pasword+"','"+phone+"','"+gender+"')")
                msg = "Register Details submitted successfully "

                con.commit()
        else:
            msg="Something went wrong"
        
        return render_template("login.html", msg=msg)
    
@app.route("/qregAction", methods = ["GET","POST"])
def qregAction():
    msg=None
    if(request.method=="POST"):
        if (request.form["username"]!="" and request.form["password"]!=""and request.form["phone"]!=""and request.form["gender"]!="" ):
            name = request.form["username"]
            pasword = request.form["password"]
            phone = request.form["phone"]
            gender = request.form["gender"]
                       
            with sql.connect("demo.db") as con:
                c=con.cursor()
                c.execute("INSERT INTO  register(username,password,phone,gender) VALUES('"+name+"','"+pasword+"','"+phone+"','"+gender+"')")
                msg = "Register Details submitted successfully "

                con.commit()
        else:
            msg="Something went wrong"
        
        return render_template("certificate.html", msg=msg)


@app.route('/loginAction',methods=['GET','POST'])
def loginAction():
    msg=None
    if (request.method == "POST"):
        username = request.form['username']
      
        password = request.form['password']
        
        with sql.connect("demo.db") as con:
            c=con.cursor()
            c.execute("SELECT username,password  FROM register WHERE username = '"+username+"' and password ='"+password+"'")
            r=c.fetchall()
            for i in r:
                if(username==i[0] and password==i[1]):
                    session["logedin"]=True
                    session["ausername"]=username
                    return redirect(url_for("index"))
                else:
                    msg= "please enter valid username and password"
    
    return render_template("index.html",msg=msg)

@app.route('/AdminloginAction',methods=['GET','POST'])
def AdminloginAction():
    msg=None
    if (request.method == "POST"):
        username = request.form['username']
      
        password = request.form['password']
        
        with sql.connect("demo.db") as con:
            c=con.cursor()
            c.execute("SELECT username,password  FROM register WHERE username = '"+username+"' and password ='"+password+"'")
            r=c.fetchall()
            for i in r:
                if(username==i[0] and password==i[1]):
                    session["logedin"]=True
                    session["ausername"]=username
                    return redirect(url_for("home"))
                else:
                    msg= "please enter valid username and password"
    
    return render_template("home.html",msg=msg)





@app.route('/message', methods=['POST'])
def reply_message():
    data = request.get_json()
    user_message = data['message']

    # Replace with actual AI logic to generate responses
    bot_message = "This is a sample response from AI."

    return jsonify({"message": bot_message})

@app.route("/AI")
def AI():
    return render_template("AI.html")

@app.route("/watch")
def watch():
    return render_template("watch.html")

@app.route("/ab")
def ab():
    return render_template("ab.html")


@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/qrege")
def qrege():
    return render_template("qrege.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/admin_page")
def admin_page():
    return render_template("admin_page.html")

@app.route("/ad")
def ad():
    return render_template("ad.html")

@app.route("/DataScience")
def DataScience():
    return render_template("DataScience.html")

@app.route("/feedback")
def  feedback():
    return render_template("feedback.html")


db_file = 'course_registrations.db'

def initialize_database():
    conn = sql.connect(db_file)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize the database on application startup
initialize_database()

# Route to handle form submission

@app.route('/i')
def i():
    return render_template('i.html')


@app.route('/aregister', methods=['POST'])
def aregister():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        # Insert data into SQLite database
        conn = sql.connect(db_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO registrations (name, email, course)
            VALUES (?, ?, ?)
        ''', (name, email, course))
        conn.commit()
        conn.close()

        # Redirect to a different page upon successful registration
        return redirect(url_for('index'))
    
@app.route('/AloginAction', methods=['POST'])
def AloginAction():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        # Insert data into SQLite database
        conn = sql.connect(db_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO registrations (name, email, course)
            VALUES (?, ?, ?)
        ''', (name, email, course))
        conn.commit()
        conn.close()

        # Redirect to a different page upon successful registration
        return redirect(url_for('shome'))

# Route to handle success page

@app.route('/success')
def success():
    # Fetch all registrations from database to display (optional)
    conn = sql.connect(db_file)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM registrations')
    registrations = cursor.fetchall()
    conn.close()

    return render_template('success.html', registrations=registrations)


@app.route('/viewreg')
def viewreg():
    con=sql.connect("demo.db")
    con.row_factory = sql.Row
    cur = con.cursor()
    cur.execute("select username,phone,gender from register")
    rows=cur.fetchall()
    print(rows)
    return render_template("viewreg.html",rows=rows)

if __name__ == "__main__":
    app.run(debug=True)





# SQLite database file path
db_file = 'course_registrations.db'

# Function to initialize database and table
def initialize_database():
    conn = sql.connect(db_file)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize the database on application startup
initialize_database()

# Route to handle form submission

@app.route('/')
def i():
    return render_template('i.html')

@app.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        # Insert data into SQLite database
        conn = sql.connect(db_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO registrations (name, email, course)
            VALUES (?, ?, ?)
        ''', (name, email, course))
        conn.commit()
        conn.close()

        # Redirect to a different page upon successful registration
        return redirect(url_for('success'))

# Route to handle success page
@app.route('/success')
def success():
    # Fetch all registrations from database to display (optional)
    conn = sql.connect(db_file)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM registrations')
    registrations = cursor.fetchall()
    conn.close()

    return render_template('success.html', registrations=registrations)




if __name__ == '__main__':
    app.run(debug=True)


































