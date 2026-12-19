<<<<<<< HEAD
# from flask import Flask

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "Welcome to SkillForge!"

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)
# from flask import Flask, render_template

# app = Flask(__name__)


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/login")
# def login():
#     return render_template("login.html")


# @app.route("/register")
# def register():
#     return render_template("register.html")


# from database import create_database
# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

DATABASE = "database/skillforge.db"

from database import (
    create_database,
    add_user,
    get_user_by_email,
    add_skill,
    get_skills_by_user,
    add_activity,
    get_activities_by_user,
    complete_activity,
    get_activity_progress,
    get_day_streak,
    get_skill_progress,
    delete_activity,
    update_activity
)
app = Flask(__name__)

app.secret_key = "skillforge-secret-key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = get_user_by_email(email)

        if user is None:
            return "Invalid email or password"

        stored_password = user[3]

        if check_password_hash(stored_password, password):

            session["user_id"] = user[0]
            session["user_name"] = user[1]
            session["user_email"] = user[2]

            return redirect(url_for("dashboard"))

        return "Invalid email or password"

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Passwords do not match"

        password = generate_password_hash(password)

        add_user(name, email, password)

        return "Account created successfully!"

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    skills = get_skills_by_user(user_id)

    activities = get_activities_by_user(user_id)

    progress = get_activity_progress(user_id)

    streak = get_day_streak(user_id)

    skill_progress = {}

    for skill in skills:

        skill_id = skill[0]

        skill_progress[skill_id] = get_skill_progress(
            user_id,
            skill_id
        )

    return render_template(
        "dashboard.html",
        name=session["user_name"],
        skills=skills,
        activities=activities,
        progress=progress,
        streak=streak,
        skill_progress=skill_progress
    )


@app.route("/add-skill", methods=["GET", "POST"])
def add_skill_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        skill_name = request.form["skill_name"]
        category = request.form["category"]
        current_level = request.form["current_level"]
        target_level = request.form["target_level"]

        add_skill(
            session["user_id"],
            skill_name,
            category,
            current_level,
            target_level
        )

        return redirect(url_for("dashboard"))

    return render_template("add_skill.html")


@app.route("/add-activity", methods=["GET", "POST"])
def add_activity_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    skills = get_skills_by_user(user_id)

    if request.method == "POST":

        activity_name = request.form["activity_name"]
        description = request.form["description"]
        activity_date = request.form["activity_date"]
        skill_id = request.form["skill_id"]

        add_activity(
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )

        return redirect(url_for("dashboard"))

    return render_template(
        "add_activity.html",
        skills=skills
    )
@app.route("/complete-activity/<int:activity_id>")
def complete_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    complete_activity(
        session["user_id"],
        activity_id
    )

    return redirect(url_for("dashboard"))

@app.route("/delete-activity/<int:activity_id>")
def delete_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    delete_activity(
        session["user_id"],
        activity_id
    )

    return redirect(url_for("dashboard"))
@app.route("/edit-activity/<int:activity_id>", methods=["GET", "POST"])
def edit_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, activity_name, description, activity_date, skill_id
        FROM activities
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    activity = cursor.fetchone()

    connection.close()

    if activity is None:
        return "Activity not found"

    skills = get_skills_by_user(user_id)

    if request.method == "POST":

        activity_name = request.form["activity_name"]
        description = request.form["description"]
        activity_date = request.form["activity_date"]
        skill_id = request.form["skill_id"]

        update_activity(
            user_id,
            activity_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )

        return redirect(url_for("dashboard"))

    return render_template(
        "edit_activity.html",
        activity=activity,
        skills=skills
    )
create_database()


if __name__ == "__main__":
=======
# from flask import Flask

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "Welcome to SkillForge!"

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)
# from flask import Flask, render_template

# app = Flask(__name__)


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/login")
# def login():
#     return render_template("login.html")


# @app.route("/register")
# def register():
#     return render_template("register.html")


# from database import create_database
# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

DATABASE = "database/skillforge.db"

from database import (
    create_database,
    add_user,
    get_user_by_email,
    add_skill,
    get_skills_by_user,
    add_activity,
    get_activities_by_user,
    complete_activity,
    get_activity_progress,
    get_day_streak,
    get_skill_progress,
    delete_activity,
    update_activity
)
app = Flask(__name__)

app.secret_key = "skillforge-secret-key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = get_user_by_email(email)

        if user is None:
            return "Invalid email or password"

        stored_password = user[3]

        if check_password_hash(stored_password, password):

            session["user_id"] = user[0]
            session["user_name"] = user[1]
            session["user_email"] = user[2]

            return redirect(url_for("dashboard"))

        return "Invalid email or password"

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Passwords do not match"

        password = generate_password_hash(password)

        add_user(name, email, password)

        return "Account created successfully!"

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    skills = get_skills_by_user(user_id)

    activities = get_activities_by_user(user_id)

    progress = get_activity_progress(user_id)

    streak = get_day_streak(user_id)

    skill_progress = {}

    for skill in skills:

        skill_id = skill[0]

        skill_progress[skill_id] = get_skill_progress(
            user_id,
            skill_id
        )

    return render_template(
        "dashboard.html",
        name=session["user_name"],
        skills=skills,
        activities=activities,
        progress=progress,
        streak=streak,
        skill_progress=skill_progress
    )


@app.route("/add-skill", methods=["GET", "POST"])
def add_skill_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        skill_name = request.form["skill_name"]
        category = request.form["category"]
        current_level = request.form["current_level"]
        target_level = request.form["target_level"]

        add_skill(
            session["user_id"],
            skill_name,
            category,
            current_level,
            target_level
        )

        return redirect(url_for("dashboard"))

    return render_template("add_skill.html")


@app.route("/add-activity", methods=["GET", "POST"])
def add_activity_page():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    skills = get_skills_by_user(user_id)

    if request.method == "POST":

        activity_name = request.form["activity_name"]
        description = request.form["description"]
        activity_date = request.form["activity_date"]
        skill_id = request.form["skill_id"]

        add_activity(
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )

        return redirect(url_for("dashboard"))

    return render_template(
        "add_activity.html",
        skills=skills
    )
@app.route("/complete-activity/<int:activity_id>")
def complete_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    complete_activity(
        session["user_id"],
        activity_id
    )

    return redirect(url_for("dashboard"))

@app.route("/delete-activity/<int:activity_id>")
def delete_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    delete_activity(
        session["user_id"],
        activity_id
    )

    return redirect(url_for("dashboard"))
@app.route("/edit-activity/<int:activity_id>", methods=["GET", "POST"])
def edit_activity_page(activity_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    user_id = session["user_id"]

    connection = sqlite3.connect(DATABASE, timeout=10)
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, activity_name, description, activity_date, skill_id
        FROM activities
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    activity = cursor.fetchone()

    connection.close()

    if activity is None:
        return "Activity not found"

    skills = get_skills_by_user(user_id)

    if request.method == "POST":

        activity_name = request.form["activity_name"]
        description = request.form["description"]
        activity_date = request.form["activity_date"]
        skill_id = request.form["skill_id"]

        update_activity(
            user_id,
            activity_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )

        return redirect(url_for("dashboard"))

    return render_template(
        "edit_activity.html",
        activity=activity,
        skills=skills
    )
create_database()


if __name__ == "__main__":
>>>>>>> origin/main
    app.run(debug=True)