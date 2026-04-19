# 🛡️ SQL Injection Vulnerability Attack — Mini Project 2

> **Third Year — Artificial Intelligence & Data Science**
> **Subject:** Cyber Security
> **Mini Project 2**

---

## 📋 Problem Statement

> *Implement SQL injection vulnerability attack that causes the application to display details of all the products available on the website.*

This project demonstrates how **SQL Injection** works in a real-world-like web application. It simulates a **Student Result Portal** where an attacker can manipulate input fields to bypass authentication and extract **all records** from the database — exactly how a malicious user could dump every product (or in our case, every student record) from a vulnerable website.

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+** installed on your machine
- **pip** (comes bundled with Python)
- **Git** installed

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/AlbatrossC/CS_mini_project_Sql.git
```

**2. Navigate into the project directory**

```bash
cd CS_mini_project_Sql
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

The app will start a local development server. Open your browser and go to:

```
http://127.0.0.1:5000
```

That's it — the portal is live and ready to test! 🎉

---

## 📁 Project Structure

```
CS_mini_project_Sql/
├── app.py                  # Main Flask backend (server + routes + DB logic)
├── requirements.txt        # Python dependencies (Flask)
├── students.db             # SQLite database (auto-created on first run)
├── static/
│   ├── styles.css          # All the styling for the portal
│   └── script.js           # Frontend helper functions (quick-fill buttons)
├── templates/
│   ├── index.html          # Home page — search form + SQL injection lab
│   └── result.html         # Result page — displays student records
├── .gitignore
└── README.md
```

---

## 🔍 How It Works — Explained Simply

### The Concept

Imagine a website where you log in by entering your **Roll Number** and **Mother's Name**. Behind the scenes, the server builds a database query (SQL) using whatever you typed. If the server blindly trusts your input and pastes it directly into the query, you can type something sneaky that **changes the meaning of the query itself**. That's SQL Injection.

### The App at a Glance

This app is a **Student Result Portal** built with Flask (a lightweight Python web framework). It has a simple database with 5 students and their marks across 5 subjects.

| Roll No | Name   | Mother's Name | Subject Marks (5 subjects)   |
|---------|--------|---------------|------------------------------|
| 101     | Amit   | Sunita        | 85, 78, 88, 90, 82          |
| 102     | Neha   | Kavita        | 75, 80, 79, 85, 77          |
| 103     | Rahul  | Meena         | 92, 89, 94, 91, 90          |
| 104     | Priya  | Rekha         | 68, 72, 74, 70, 65          |
| 105     | Vikram | Anita         | 88, 91, 87, 93, 89          |

To view a student's result, you **must** enter the correct Roll Number **and** the correct Mother's Name — acting as a simple two-factor authentication.

---

## ⚙️ File-by-File Explanation

### `app.py` — The Backend (Brain of the App)

This is the main Python file that runs the entire application. Here's what each part does:

- **`init_db()`** — When the app starts, this function checks if the database (`students.db`) exists. If it doesn't, it creates a `students` table and inserts the 5 sample student records shown above.

- **`/` (Home Route)** — Simply serves the `index.html` page (the portal's homepage).

- **`/get_result` (POST Route)** — This is the **core route** where the magic (and the vulnerability) happens. It reads the Roll Number and Mother's Name from the form and queries the database. It operates in **two modes**:

  - **🔴 Vulnerable Mode (Raw Query)** — The user's input is directly concatenated into the SQL string. This is where SQL injection is possible:
    ```python
    query = "SELECT * FROM students WHERE roll_no = '" + roll + "' AND mother_name = '" + mother + "'"
    ```
    If someone types `' OR 1=1 --` in the Mother's Name field, the query becomes:
    ```sql
    SELECT * FROM students WHERE roll_no = '101' AND mother_name = '' OR 1=1 --'
    ```
    Since `1=1` is always true, **every row** in the table is returned.

  - **🟢 Secure Mode (Parameterized Query)** — The user's input is passed safely through placeholders (`?`). The database driver treats the input as plain data, not as SQL code:
    ```python
    query = "SELECT * FROM students WHERE roll_no = ? AND mother_name = ?"
    cursor.execute(query, (roll, mother))
    ```
    Even if someone types `' OR 1=1 --`, it's treated as a literal string — no injection happens.

- **`/result` (Result Page)** — After the query runs, the results are stored in a **Flask session** and the user is redirected to `result.html` to view them. This follows the **Post/Redirect/Get (PRG)** pattern to avoid form resubmission on page refresh.

---

### `templates/index.html` — The Homepage

The homepage is divided into **three sections**:

1. **Hero Form (Student Lookup)** — A clean form with Roll Number and Mother's Name fields. It also has:
   - **Quick-Fill Buttons** — Click "Amit", "Neha", or "Rahul" to auto-fill valid credentials for quick testing.
   - **Mode Selector** — Radio buttons to switch between **Secure Mode** and **Vulnerable Mode**.

2. **SQL Injection Lab** — Three interactive attack cards that explain and demonstrate different SQL injection techniques. Each card has a **"Try Payload"** button that submits the injection directly so you can see it in action.

3. **Mitigation Section** — Explains the difference between the vulnerable (raw concatenation) and secure (parameterized queries) approaches with code snippets.

---

### `templates/result.html` — The Results Page

After a form is submitted, this page shows:

- **SQL Executed** — The actual SQL query that was sent to the database (so you can see exactly how the injection altered it).
- **Injection Alert** — If more than 1 record is returned, a red warning banner appears saying *"SQL Injection Successful!"* with the count of exposed records.
- **Student Cards** — Each student's result is shown in a styled card with their marks table, total, average, and pass/fail status.
- **No Record Found** — If the credentials don't match, a friendly empty state is displayed.

---

### `static/styles.css` — The Styling

A clean, professional CSS file that styles the entire portal with:
- A **navy blue and amber** color scheme resembling a government institute portal.
- DM Sans Google Font for modern typography.
- Responsive grid layout for the attack cards.
- Color-coded marks (green for 80+, amber for 60-79, red for below 60).
- Distinct styling for the injection alert banner, error boxes, and code blocks.

---

### `static/script.js` — Frontend Helper Script

A minimal JavaScript file containing one function:

```javascript
function fillForm(roll, mother) { ... }
```

This powers the **Quick-Fill buttons** on the homepage. When you click "Amit", it fills in Roll Number `101` and Mother's Name `Sunita` automatically — making it easy to test without typing every time.

---

### `requirements.txt` — Dependencies

```
flask>=2.3.0
```

The only external dependency is **Flask**, a lightweight Python web framework. SQLite comes built-in with Python, so no database setup is needed.

---

## 🧪 SQL Injection Attacks Demonstrated

> ⚠️ **Important:** Switch to **Vulnerable Mode** on the homepage before testing these payloads.

### Attack 1 — Classic Bypass (`' OR 1=1 --`)

| Field         | Value           |
|---------------|-----------------|
| Roll Number   | `101`           |
| Mother's Name | `' OR 1=1 --`  |

**What happens:** The `OR 1=1` condition is always true, so the database returns **all 5 student records** instead of just one. The `--` comments out the rest of the query so it doesn't cause a syntax error.

**Resulting SQL:**
```sql
SELECT * FROM students WHERE roll_no = '101' AND mother_name = '' OR 1=1 --'
```

---

### Attack 2 — Targeted Extraction (`' OR roll_no='102' --`)

| Field         | Value                    |
|---------------|--------------------------|
| Roll Number   | `101`                    |
| Mother's Name | `' OR roll_no='102' --`  |

**What happens:** The attacker injects a specific condition to extract **Neha's record** (Roll 102) without knowing her mother's name. This is a targeted data theft.

**Resulting SQL:**
```sql
SELECT * FROM students WHERE roll_no = '101' AND mother_name = '' OR roll_no='102' --'
```

---

### Attack 3 — Boolean-Based (`' OR 'a'='a`)

| Field         | Value            |
|---------------|------------------|
| Roll Number   | `101`            |
| Mother's Name | `' OR 'a'='a`   |

**What happens:** Instead of using numbers (`1=1`), this uses a string comparison (`'a'='a'`) which is also always true. The result is the same — **all records are dumped**. This shows that any tautology (always-true condition) can be used for injection.

**Resulting SQL:**
```sql
SELECT * FROM students WHERE roll_no = '101' AND mother_name = '' OR 'a'='a'
```

---

## 🛡️ How to Prevent SQL Injection

The fix is simple: **never concatenate user input directly into SQL queries**. Instead, use **Parameterized Queries** (also known as **Prepared Statements**).

### ❌ Vulnerable (Don't do this)

```python
query = "SELECT * FROM students WHERE roll_no = '" + roll + "' AND mother_name = '" + mother + "'"
cursor.execute(query)
```

The user's input directly becomes part of the SQL code. An attacker can inject SQL logic.

### ✅ Secure (Do this)

```python
query = "SELECT * FROM students WHERE roll_no = ? AND mother_name = ?"
cursor.execute(query, (roll, mother))
```

The `?` placeholders tell the database driver to treat the input as **data**, not **code**. Even if someone types `' OR 1=1 --`, it's treated as a literal string — the injection is neutralized.

You can test this yourself by switching to **Secure Mode** on the portal and trying any of the above payloads — they'll all return "No Record Found".

---

## 🛠️ Tech Stack

| Technology | Purpose                                           |
|------------|---------------------------------------------------|
| **Python** | Backend programming language                      |
| **Flask**  | Lightweight web framework for routing & templating |
| **SQLite** | Embedded database (no setup required)             |
| **Jinja2** | HTML templating engine (bundled with Flask)        |
| **HTML/CSS/JS** | Frontend (UI, styling, interactivity)        |

---

## 📜 License

This project is built for **educational purposes only** as part of the Cyber Security curriculum. Do not use these techniques on real-world applications without authorization.

---

<p align="center">
  <b>Third Year — AI & DS | Cyber Security Mini Project 2</b>
</p>
