# from flask import Flask, render_template, request, redirect, session


# import sqlite3
# from datetime import datetime
# import random
# from flask import jsonify


# from werkzeug.security import generate_password_hash, check_password_hash




# app = Flask(__name__)
# app.secret_key = "my_super_secret_key_123"
# @app.route("/")
# def home():
#     return render_template("index.html")


# # ---------------- DATABASE ----------------
# def get_db():
#     conn = sqlite3.connect("database.db")
#     conn.row_factory = sqlite3.Row
#     return conn


# # ---------------- CREATE TABLES ----------------
# def create_tables():
#     conn = get_db()
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         email TEXT UNIQUE,
#         password TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS notes(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         subject TEXT,
#         note TEXT,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS quiz(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         question TEXT,
#         user_answer TEXT,
#         correct_answer TEXT,
#         score INTEGER,
#         created_at TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS timetable(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         subject TEXT,
#         day TEXT,
#         start_time TEXT,
#         end_time TEXT
#     )
#     """)

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS chat_history(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         question TEXT,
#         answer TEXT,
#         created_at TEXT
#     )
#     """)
    
#     # ✅ ONLY ONE reminders table (fixed)
#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS reminders (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         subject TEXT,
#         day TEXT,
#         time TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()


# create_tables()


# # ---------------- REGISTER ----------------
# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if request.method == "POST":
#         name = request.form["name"]
#         email = request.form["email"]
#         password = request.form["password"]

#         # 🔐 HASH PASSWORD
#         hashed_password = generate_password_hash(password)

#         conn = get_db()
#         cursor = conn.cursor()

#         try:
#             cursor.execute(
#                 "INSERT INTO users(name,email,password) VALUES(?,?,?)",
#                 (name, email, hashed_password)
#             )
#             conn.commit()
#         except:
#             return "Email already exists"

#         conn.close()
#         return redirect("/login")

#     return render_template("register.html")


# # ---------------- LOGIN ----------------
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form["email"]
#         password = request.form["password"]

#         conn = get_db()
#         cursor = conn.cursor()

#         user = cursor.execute(
#             "SELECT * FROM users WHERE email=?",
#             (email,)
#         ).fetchone()

#         conn.close()

#         # 🔐 CHECK HASHED PASSWORD
#         if user and check_password_hash(user["password"], password):
#             session["user_id"] = user["id"]
#             session["name"] = user["name"]
#             return redirect("/dashboard")
#         else:
#             return "Invalid email or password"

#     return render_template("login.html")


# # ---------------- DASHBOARD ----------------
# @app.route("/dashboard")
# def dashboard():
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()
#     cursor = conn.cursor()

#     notes_count = cursor.execute(
#         "SELECT COUNT(*) FROM notes WHERE user_id=?",
#         (session["user_id"],)
#     ).fetchone()[0]

#     quiz_count = cursor.execute(
#         "SELECT COUNT(*) FROM quiz WHERE user_id=?",
#         (session["user_id"],)
#     ).fetchone()[0]

#     chat_count = cursor.execute(
#         "SELECT COUNT(*) FROM chat_history WHERE user_id=?",
#         (session["user_id"],)
#     ).fetchone()[0]

#     schedule = cursor.execute(
#         "SELECT subject, start_time, end_time FROM timetable WHERE user_id=?",
#         (session["user_id"],)
#     ).fetchall()

#     conn.close()

#     return render_template(
#         "dashboard_new.html",
#         name=session["name"],
#         notes=notes_count,
#         quiz=quiz_count,
#         chats=chat_count,
#         schedule=schedule
#     )




# # ---------------- QUIZ ----------------
# quiz_questions = [
#     {"question": "What is Python?", "options": ["Programming language", "Database", "Hardware", "Browser"], "answer": "Programming language"},
#     {"question": "Which language supports OOP?", "options": ["Java", "HTML", "CSS", "SQL"], "answer": "Java"},
#     {"question": "What is OS?", "options": ["Operating System", "Office System", "Open Software", "Output System"], "answer": "Operating System"}
# ]

# @app.route("/quiz", methods=["GET", "POST"])
# def quiz():
#     if "user_id" not in session:
#         return redirect("/login")

#     score = None

#     if request.method == "POST":
#         user_answer = request.form.get("answer")
#         correct = request.form.get("correct")
#         question_text = request.form.get("question")

#         score = 1 if user_answer == correct else 0

#         conn = get_db()
#         conn.execute("""
#         INSERT INTO quiz(user_id,question,user_answer,correct_answer,score,created_at)
#         VALUES (?,?,?,?,?,?)
#         """, (session["user_id"], question_text, user_answer, correct, score, datetime.now()))

#         conn.commit()
#         conn.close()

#     question = random.choice(quiz_questions)
#     return render_template("quiz.html", question=question, score=score)


# # ---------------- NOTES ----------------
# @app.route("/notes", methods=["GET", "POST"])
# def notes():
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()

#     if request.method == "POST":
#         subject = request.form["subject"]
#         note = request.form["note"]

#         conn.execute(
#             "INSERT INTO notes (subject, note, user_id) VALUES (?, ?, ?)",
#             (subject, note, session["user_id"])
#         )
#         conn.commit()

#     search = request.args.get("search")

#     if search:
#         notes = conn.execute(
#             "SELECT * FROM notes WHERE user_id=? AND subject LIKE ?",
#             (session["user_id"], '%' + search + '%')
#         ).fetchall()
#     else:
#         notes = conn.execute(
#             "SELECT * FROM notes WHERE user_id=?",
#             (session["user_id"],)
#         ).fetchall()

#     return render_template("notes.html", notes=notes)

# @app.route("/edit/<int:id>", methods=["GET", "POST"])
# def edit(id):
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()

#     note = conn.execute(
#         "SELECT * FROM notes WHERE id=? AND user_id=?",
#         (id, session["user_id"])
#     ).fetchone()

#     if not note:
#         return "Unauthorized"

#     if request.method == "POST":
#         subject = request.form["subject"]
#         note_text = request.form["note"]

#         conn.execute(
#             "UPDATE notes SET subject=?, note=? WHERE id=? AND user_id=?",
#             (subject, note_text, id, session["user_id"])
#         )
#         conn.commit()

#         return redirect("/notes")

#     return render_template("edit.html", note=note)

# @app.route("/delete/<int:id>")
# def delete(id):
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()

#     conn.execute(
#         "DELETE FROM notes WHERE id=? AND user_id=?",
#         (id, session["user_id"])
#     )
#     conn.commit()

#     return redirect("/notes")


# #--------------TIMETABLE------------
# @app.route("/timetable", methods=["GET", "POST"])
# def timetable():
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()
#     cursor = conn.cursor()

    

#     cursor.execute(
#         "SELECT subject, day, start_time, end_time FROM timetable WHERE user_id=?",
#         (session["user_id"],)
#     )
#     if request.method == "POST":
#         subject = request.form["subject"]
#         day = request.form["day"]
#         start_time = request.form["start_time"]
#         end_time = request.form["end_time"]

#         cursor.execute("""
#             INSERT INTO timetable(user_id, subject, day, start_time, end_time)
#             VALUES (?,?,?,?,?)
#             """, (session["user_id"], subject, day, start_time, end_time))

# # 🔥 ADD THIS LINE (VERY IMPORTANT)
#         cursor.execute(
#         "INSERT INTO reminders (user_id, subject, day, time) VALUES (?, ?, ?, ?)",
#          (session["user_id"], subject, day, start_time)
#          )

#         conn.commit()

        

#     schedule = cursor.fetchall()
#     conn.close()

#     return render_template("timetable.html", schedule=schedule)


# #---------------------AI TIMETABLE-----------------------
# @app.route("/ai_timetable", methods=["GET", "POST"])
# def ai_timetable():
#     if "user_id" not in session:
#         return redirect("/login")

#     timetable = {}

#     if request.method == "POST":
#         subjects_input = request.form.get("subjects")

#         if not subjects_input:
#             return "Enter subjects"

#         subjects = [s.strip() for s in subjects_input.split(",")]

#         days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

#         conn = get_db()

#         try:
#             # conn.execute("DELETE FROM reminders WHERE user_id=?", (session["user_id"],))

#             for day in days:
#                 timetable[day] = []
#                 time_slot = 7

#                 for subject in subjects:
#                     timetable[day].append(f"{subject} ({time_slot}:00)")

#                     # conn.execute(
#                     #     "INSERT INTO reminders (user_id, subject, day, time) VALUES (?, ?, ?, ?)",
#                     #     (session["user_id"], subject, day, f"{time_slot}:00")
#                     # )

#                     time_slot += 1

#             conn.commit()

#         except Exception as e:
#             return str(e)

#         finally:
#             conn.close()

#     return render_template("ai_timetable.html", timetable=timetable)



# #-------------------REMINDER----------------------


# @app.route("/reminder")
# def reminder():
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()

#     reminders = conn.execute(
#         "SELECT day, subject, time FROM reminders WHERE user_id=? ORDER BY day, time",
#         (session["user_id"],)
#     ).fetchall()

#     conn.close()

#     return render_template("reminder.html", reminders=reminders)





# # ---------------- CHATBOT ----------------
# knowledge = {
#     "python": "Python is a programming language.",
#     "html": "HTML is used to create web pages."
# }


# def get_answer(question):
#     question = question.lower()
#     for key in knowledge:
#         if key in question:
#             return knowledge[key]
#     return "I don't know yet."


# @app.route("/chatbot", methods=["GET", "POST"])
# def chatbot():
#     if "user_id" not in session:
#         return redirect("/login")

#     conn = get_db()
#     cursor = conn.cursor()

#     response = ""

#     if request.method == "POST":
#         question = request.form.get("message")

#         if question:
#             response = get_answer(question)

#             cursor.execute("""
#             INSERT INTO chat_history(user_id,question,answer,created_at)
#             VALUES (?,?,?,?)
#             """, (session["user_id"], question, response, datetime.now()))

#             conn.commit()

#     cursor.execute(
#         "SELECT question,answer FROM chat_history WHERE user_id=?",
#         (session["user_id"],)
#     )

#     chats = cursor.fetchall()
#     conn.close()

#     return render_template("chatbot.html", chats=chats, response=response)


# # ---------------- LOGOUT ----------------
# @app.route("/logout")
# def logout():
#     session.clear()
#     return redirect("/login")


# # ---------------- RUN APP ----------------
# if __name__ == "__main__":
#     app.run(debug=True)











from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
from datetime import datetime
import random
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "my_super_secret_key_123"


#------------------------
import smtplib
from email.mime.text import MIMEText

def send_email(to_email, subject, message):
    sender_email = "mayurigarad01@gmail.com"
    sender_password = "Mayuri@789"

    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = to_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()
        print("Email sent")
    except Exception as e:
        print("Email error:", e)

# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- CREATE TABLES ----------------
def create_tables():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS timetable(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        subject TEXT,
        day TEXT,
        start_time TEXT,
        end_time TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reminders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        subject TEXT,
        day TEXT,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()

create_tables()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO users(name,email,password) VALUES(?,?,?)",
                (name, email, password)
            )
            conn.commit()
        except:
            return "Email already exists"

        conn.close()
        return redirect("/login")

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            return redirect("/dashboard")
        else:
            return "Invalid login"

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    notes_count = cursor.execute(
        "SELECT COUNT(*) FROM notes WHERE user_id=?",
        (session["user_id"],)
    ).fetchone()[0]

    quiz_count = cursor.execute(
        "SELECT COUNT(*) FROM quiz WHERE user_id=?",
        (session["user_id"],)
    ).fetchone()[0]

    chat_count = cursor.execute(
        "SELECT COUNT(*) FROM chat_history WHERE user_id=?",
        (session["user_id"],)
    ).fetchone()[0]

    schedule = cursor.execute(
        "SELECT subject, start_time, end_time FROM timetable WHERE user_id=?",
        (session["user_id"],)
    ).fetchall()

    conn.close()

    return render_template(
        "dashboard_new.html",
        name=session["name"],
        notes=notes_count,
        quiz=quiz_count,
        chats=chat_count,
        schedule=schedule
    )

# ---------------- TIMETABLE ----------------
@app.route("/timetable", methods=["GET", "POST"])
def timetable():
    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        subject = request.form["subject"]
        day = request.form["day"]
        start_time = request.form["start_time"]
        end_time = request.form["end_time"]

        # Save timetable
        cursor.execute("""
        INSERT INTO timetable(user_id, subject, day, start_time, end_time)
        VALUES (?,?,?,?,?)
        """, (session["user_id"], subject, day, start_time, end_time))

        # 🔥 Save reminder (IMPORTANT)
        cursor.execute("""
        INSERT INTO reminders(user_id, subject, day, time)
        VALUES (?,?,?,?)
        """, (session["user_id"], subject, day, start_time))

        conn.commit()

    # Fetch timetable
    cursor.execute(
        "SELECT subject, day, start_time, end_time FROM timetable WHERE user_id=?",
        (session["user_id"],)
    )
    schedule = cursor.fetchall()

    conn.close()
    return render_template("timetable.html", schedule=schedule)

# ---------------- REMINDER PAGE ----------------
@app.route("/reminder")
def reminder():
    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    reminders = conn.execute(
        "SELECT day, subject, time FROM reminders WHERE user_id=? ORDER BY day, time",
        (session["user_id"],)
    ).fetchall()
    conn.close()

    return render_template("reminder.html", reminders=reminders)

# ---------------- API FOR POPUP ----------------
@app.route("/get_reminders")
def get_reminders():
    if "user_id" not in session:
        return jsonify([])

    conn = get_db()
    reminders = conn.execute(
        "SELECT day, subject, time FROM reminders WHERE user_id=?",
        (session["user_id"],)
    ).fetchall()
    conn.close()

    return jsonify([dict(r) for r in reminders])

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")



#------------------------
import threading
import time

def reminder_checker():
    while True:
        conn = sqlite3.connect("database.db")
        conn.row_factory = sqlite3.Row

        users = conn.execute("SELECT * FROM users").fetchall()

        now = datetime.now()
        current_time = now.strftime("%H:%M")
        today = now.strftime("%A")

        for user in users:
            reminders = conn.execute("""
                SELECT subject, day, start_time 
                FROM timetable 
                WHERE user_id=?
            """, (user["id"],)).fetchall()

            for r in reminders:
                if r["day"] == today and r["start_time"].startswith(current_time):

                    # 📧 SEND EMAIL
                    send_email(
                        user["email"],
                        "📚 Study Reminder",
                        f"Time to study {r['subject']} at {r['start_time']}"
                    )

        conn.close()
        time.sleep(60)  # check every 1 min


#----------------run ---------------
if __name__ == "__main__":
    threading.Thread(target=reminder_checker, daemon=True).start()
    app.run(debug=True)
