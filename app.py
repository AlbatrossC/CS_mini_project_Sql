from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "super_secret_key"
DB_PATH = "students.db"

def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT,
                name TEXT,
                mother_name TEXT,
                subject1 INTEGER,
                subject2 INTEGER,
                subject3 INTEGER,
                subject4 INTEGER,
                subject5 INTEGER
            )
        ''')
        conn.commit()
        conn.close()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS students (roll_no TEXT, name TEXT, mother_name TEXT, subject1 INTEGER, subject2 INTEGER, subject3 INTEGER, subject4 INTEGER, subject5 INTEGER)")

    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    if count == 0:
        sample_data = [
            ("101", "Amit",   "Sunita",  85, 78, 88, 90, 82),
            ("102", "Neha",   "Kavita",  75, 80, 79, 85, 77),
            ("103", "Rahul",  "Meena",   92, 89, 94, 91, 90),
            ("104", "Priya",  "Rekha",   68, 72, 74, 70, 65),
            ("105", "Vikram", "Anita",   88, 91, 87, 93, 89),
        ]
        cursor.executemany(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            sample_data
        )
        conn.commit()

    conn.close()

init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_result", methods=["POST"])
def get_result():
    if request.is_json:
        data = request.get_json()
        roll = data.get("roll_no", "")
        mother = data.get("mother_name", "")
        injection_mode = data.get("injection_mode", True)
    else:
        roll = request.form.get("roll_no", "")
        mother = request.form.get("mother_name", "")
        injection_mode = request.form.get("injection_mode") == "on"

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        if injection_mode:
            # ⚠️ VULNERABLE: raw string concatenation — SQL injection possible
            query = "SELECT * FROM students WHERE roll_no = '" + roll + "' AND mother_name = '" + mother + "'"
            cursor.execute(query)
        else:
            # ✅ SECURE: parameterized query
            query = "SELECT * FROM students WHERE roll_no = ? AND mother_name = ?"
            cursor.execute(query, (roll, mother))

        rows = cursor.fetchall()
        results = [dict(row) for row in rows]
    except Exception as e:
        results = [{"error": str(e)}]
        query = str(e)
    finally:
        conn.close()

    session['results'] = results
    session['query'] = query if injection_mode else "PARAMETERIZED (hidden)"
    
    return redirect(url_for('result_page'))

@app.route("/result")
def result_page():
    results = session.get('results', [])
    query = session.get('query', '')
    return render_template("result.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=False)