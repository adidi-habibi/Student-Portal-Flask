
import os
import secrets
from datetime import date

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFProtect
from models import db, User, Course, Assignment

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///student_portal.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
CSRFProtect(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or len(password) < 8:
            flash("Enter valid details and a password of at least 8 characters.")
            return redirect(url_for("register"))

        if len(username) > 80 or len(email) > 120:
            flash("Username or email is too long.")
            return redirect(url_for("register"))

        existing_user = User.query.filter(
            (User.email == email) | (User.username == username)
        ).first()

        if existing_user:
            flash("Username or email already exists.")
            return redirect(url_for("register"))

        user = User(username=username, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Account created successfully!")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    courses = Course.query.filter_by(
        user_id=current_user.id
    ).all()

    grade_points = {
        "A": 4.0,
        "B": 3.0,
        "C": 2.0,
        "D": 1.0,
        "F": 0.0
    }

    total_credits = sum(c.credits for c in courses)

    total_points = sum(
        grade_points[c.grade] * c.credits
        for c in courses
    )

    gpa = (
        round(total_points / total_credits, 2)
        if total_credits > 0 else "N/A"
    )

    assignments = Assignment.query.filter_by(
        user_id=current_user.id
    ).order_by(Assignment.due_date).all()

    pending_count = sum(
        1 for a in assignments if not a.completed
    )

    return render_template(
        "dashboard.html",
        courses=courses,
        gpa=gpa,
        assignments=assignments,
        pending_count=pending_count,
        today=date.today()
    )


@app.route("/add_course", methods=["POST"])
@login_required
def add_course():
    name = request.form.get("name", "").strip()
    code = request.form.get("code", "").strip()
    credits = request.form.get("credits", type=int)
    grade = request.form.get("grade")

    if (
        not name
        or not code
        or len(name) > 100
        or len(code) > 20
        or credits not in range(1, 7)
        or grade not in ["A", "B", "C", "D", "F"]
    ):
        flash("Please enter valid course information.")
        return redirect(url_for("dashboard"))

    course = Course(
        name=name,
        code=code,
        credits=credits,
        grade=grade,
        user_id=current_user.id
    )

    db.session.add(course)
    db.session.commit()

    flash("Course added successfully!")
    return redirect(url_for("dashboard"))


@app.route("/delete_course/<int:course_id>", methods=["POST"])
@login_required
def delete_course(course_id):
    course = Course.query.filter_by(
        id=course_id,
        user_id=current_user.id
    ).first_or_404()

    Assignment.query.filter_by(
        course_id=course.id,
        user_id=current_user.id
    ).delete()

    db.session.delete(course)
    db.session.commit()

    flash("Course deleted successfully!")
    return redirect(url_for("dashboard"))


@app.route("/add_assignment", methods=["POST"])
@login_required
def add_assignment():
    title = request.form.get("title", "").strip()
    course_id = request.form.get("course_id", type=int)

    try:
        due_date = date.fromisoformat(
            request.form.get("due_date", "")
        )
    except ValueError:
        flash("Invalid due date.")
        return redirect(url_for("dashboard"))

    course = Course.query.filter_by(
        id=course_id,
        user_id=current_user.id
    ).first()

    if not title or len(title) > 150 or not course:
        flash("Invalid assignment information.")
        return redirect(url_for("dashboard"))

    assignment = Assignment(
        title=title,
        course_id=course_id,
        due_date=due_date,
        user_id=current_user.id
    )

    db.session.add(assignment)
    db.session.commit()

    flash("Assignment added successfully!")
    return redirect(url_for("dashboard"))


@app.route("/toggle_assignment/<int:assignment_id>", methods=["POST"])
@login_required
def toggle_assignment(assignment_id):
    assignment = Assignment.query.filter_by(
        id=assignment_id,
        user_id=current_user.id
    ).first_or_404()

    assignment.completed = not assignment.completed
    db.session.commit()

    return redirect(url_for("dashboard"))


@app.route("/delete_assignment/<int:assignment_id>", methods=["POST"])
@login_required
def delete_assignment(assignment_id):
    assignment = Assignment.query.filter_by(
        id=assignment_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(assignment)
    db.session.commit()

    flash("Assignment deleted successfully!")
    return redirect(url_for("dashboard"))


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
