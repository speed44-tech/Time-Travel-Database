
import os
from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)


def db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "timetravel")
    )


def q(sql, params=()):
    con = db()
    cur = con.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall()
    cur.close()
    con.close()
    return rows


PAGE = """
<!doctype html>
<title>Time Travel DB</title>

<style>
body {
    font-family: Arial;
    max-width: 800px;
    margin: 30px auto;
    padding: 0 10px;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin-bottom: 20px;
}

th, td {
    border: 1px solid #999;
    padding: 6px;
    text-align: left;
}

th {
    background: #eee;
}
</style>

<h2>Time Travel Database</h2>

<h3>1. View table at a past time</h3>

<form method="post" action="/">
    <input type="datetime-local" name="t" step="1"
           required value="{{t}}">
    <button>Show</button>
</form>

{% if past is not none %}
<table>
<tr><th>ID</th><th>Name</th><th>Dept</th><th>Salary</th></tr>
{% for r in past %}
<tr>{% for c in r %}<td>{{c}}</td>{% endfor %}</tr>
{% endfor %}
</table>
{% endif %}

<h3>2. Current table</h3>

<table>
<tr><th>ID</th><th>Name</th><th>Dept</th><th>Salary</th></tr>
{% for r in current %}
<tr>{% for c in r %}<td>{{c}}</td>{% endfor %}</tr>
{% endfor %}
</table>

<h3>3. Undo a delete</h3>

<form method="post" action="/undo">
    Employee ID: <input type="number" name="eid" required>
    <button>Undo delete</button>
</form>

<p>{{msg}}</p>

<h3>4. Audit history</h3>

<table>
<tr>
<th>#</th><th>ID</th><th>Name</th><th>Salary</th>
<th>Operation</th><th>By</th><th>Time</th>
</tr>
{% for r in hist %}
<tr>{% for c in r %}<td>{{c}}</td>{% endfor %}</tr>
{% endfor %}
</table>
"""


def render(past=None, t="", msg=""):
    current = q(
        "SELECT emp_id,name,dept,salary FROM employees"
    )

    hist = q(
        """SELECT hist_id,emp_id,name,salary,operation,
                  changed_by,changed_at
           FROM employees_history
           ORDER BY hist_id DESC"""
    )

    return render_template_string(
        PAGE,
        past=past,
        t=t,
        msg=msg,
        current=current,
        hist=hist
    )


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        t = request.form["t"].replace("T", " ")

        past = q(
            """SELECT h.emp_id,h.name,h.dept,h.salary
               FROM employees_history h
               JOIN (
                   SELECT emp_id, MAX(hist_id) m
                   FROM employees_history
                   WHERE changed_at <= %s
                   GROUP BY emp_id
               ) x ON h.hist_id = x.m
               WHERE h.operation <> 'DELETE'""",
            (t,)
        )

        return render(past=past, t=request.form["t"])

    return render()


@app.route("/undo", methods=["POST"])
def undo():
    eid = int(request.form["eid"])

    try:
        con = db()
        cur = con.cursor()
        cur.callproc("undo_delete", (eid,))
        con.commit()
        cur.close()
        con.close()

        msg = f"Employee {eid} restored."

    except Exception as e:
        msg = f"Could not restore: {e}"

    return render(msg=msg)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
