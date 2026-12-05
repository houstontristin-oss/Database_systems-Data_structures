from flask import Flask, g, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

DB_PATH = Path("gym.db")
app = Flask(__name__)
app.secret_key = "dev-key"  # replace for production

def get_db():
    db = getattr(g, "_db", None)
    if db is None:
        db = g._db = sqlite3.connect(str(DB_PATH))
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_db(exc):
    db = getattr(g, "_db", None)
    if db is not None:
        db.close()

# Home
@app.route("/")
def index():
    db = get_db()
    cur = db.execute("SELECT COUNT(*) as c FROM Member")
    members = cur.fetchone()["c"]
    cur = db.execute("SELECT COUNT(*) as c FROM Class")
    classes = cur.fetchone()["c"]
    return render_template("index.html", members=members, classes=classes)

# Members CRUD
@app.route("/members")
def members():
    db = get_db()
    cur = db.execute("SELECT * FROM Member ORDER BY name")
    rows = cur.fetchall()
    return render_template("members.html", members=rows)

@app.route("/member/add", methods=["GET","POST"])
def add_member():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form.get("phone","").strip()
        mtype = request.form.get("membership_type","monthly")
        db = get_db()
        try:
            db.execute("INSERT INTO Member (name,email,phone,join_date,membership_type,active) VALUES (?,?,?,?,?,1)",
                       (name, email, phone, __import__("datetime").date.today().isoformat(), mtype))
            db.commit()
            flash("Member added", "success")
            return redirect(url_for("members"))
        except sqlite3.IntegrityError:
            flash("Email already exists or invalid data", "danger")
    return render_template("add_member.html")

@app.route("/member/<int:member_id>/edit", methods=["GET","POST"])
def edit_member(member_id):
    db = get_db()
    cur = db.execute("SELECT * FROM Member WHERE member_id=?", (member_id,))
    mem = cur.fetchone()
    if not mem:
        flash("Member not found", "warning")
        return redirect(url_for("members"))
    if request.method == "POST":
        name = request.form["name"].strip()
        phone = request.form.get("phone","").strip()
        mtype = request.form.get("membership_type","monthly")
        active = 1 if request.form.get("active") == "1" else 0
        db.execute("UPDATE Member SET name=?, phone=?, membership_type=?, active=? WHERE member_id=?",
                   (name, phone, mtype, active, member_id))
        db.commit()
        flash("Updated", "success")
        return redirect(url_for("members"))
    return render_template("edit_member.html", member=mem)

@app.route("/member/<int:member_id>/delete", methods=["POST"])
def delete_member(member_id):
    db = get_db()
    db.execute("DELETE FROM Member WHERE member_id=?", (member_id,))
    db.commit()
    flash("Deleted member", "info")
    return redirect(url_for("members"))

# Classes and sessions
@app.route("/classes")
def classes():
    db = get_db()
    cur = db.execute("SELECT * FROM Class ORDER BY name")
    classes = cur.fetchall()
    return render_template("classes.html", classes=classes)

@app.route("/sessions")
def sessions():
    db = get_db()
    q = """
      SELECT s.session_id, c.name as class_name, st.name as instructor, s.date, s.start_time, s.capacity,
             (SELECT COUNT(*) FROM Attendance a WHERE a.session_id = s.session_id AND a.status='attended') AS attendees
      FROM ClassSession s
      JOIN Class c ON s.class_id=c.class_id
      JOIN Staff st ON s.instructor_id=st.staff_id
      ORDER BY s.date, s.start_time
    """
    cur = db.execute(q)
    rows = cur.fetchall()
    return render_template("sessions.html", sessions=rows)

@app.route("/session/<int:session_id>/attend", methods=["GET","POST"])
def attend(session_id):
    db = get_db()
    if request.method == "POST":
        member_id = request.form.get("member_id")
        non_member_name = request.form.get("non_member_name","").strip()
        if member_id:
            try:
                db.execute("INSERT INTO Attendance (session_id, member_id, status, checkin_time) VALUES (?,?,?,?)",
                           (session_id, int(member_id), "attended", __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M")))
                db.commit()
                flash("Checked in member", "success")
            except Exception as e:
                flash("Error checking in: " + str(e), "danger")
        elif non_member_name:
            # create nonmember and check in
            cur = db.execute("INSERT INTO NonMember (name, visit_count) VALUES (?,1)", (non_member_name,))
            nid = cur.lastrowid
            db.execute("INSERT INTO Attendance (session_id, non_member_id, status, checkin_time) VALUES (?,?,?,?)",
                       (session_id, nid, "attended", __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M")))
            db.commit()
            flash("Checked in non-member", "success")
        return redirect(url_for("sessions"))
    # GET: show members list
    cur = db.execute("SELECT member_id, name FROM Member ORDER BY name")
    members = cur.fetchall()
    return render_template("attend.html", session_id=session_id, members=members)

# Example user-defined query: member attendance history
@app.route("/member/<int:member_id>/history")
def member_history(member_id):
    db = get_db()
    q = """
    SELECT a.attendance_id, c.name AS class_name, s.date, s.start_time, a.status
    FROM Attendance a
    JOIN ClassSession s ON a.session_id = s.session_id
    JOIN Class c ON s.class_id = c.class_id
    WHERE a.member_id = ?
    ORDER BY s.date DESC
    """
    cur = db.execute(q, (member_id,))
    rows = cur.fetchall()
    return render_template("history.html", rows=rows)

if __name__ == "__main__":
    if not DB_PATH.exists():
        print("Database gym.db not found. Run seed.py first.")
    app.run(debug=True)
