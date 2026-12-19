<<<<<<< HEAD
import sqlite3

DATABASE = "database/skillforge.db"


# ============================================================
# CREATE DATABASE
# ============================================================

def create_database():

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    # --------------------------------------------------------
    # Users table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # --------------------------------------------------------
    # Skills table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skill_name TEXT NOT NULL,
            category TEXT,
            current_level INTEGER DEFAULT 0,
            target_level INTEGER DEFAULT 100,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # --------------------------------------------------------
    # Activities table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            activity_name TEXT NOT NULL,
            description TEXT,
            activity_date DATE NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # --------------------------------------------------------
    # Safely add skill_id to existing activities table
    # --------------------------------------------------------

    cursor.execute("PRAGMA table_info(activities)")

    columns = [column[1] for column in cursor.fetchall()]

    if "skill_id" not in columns:

        cursor.execute("""
            ALTER TABLE activities
            ADD COLUMN skill_id INTEGER
        """)

    connection.commit()

    connection.close()


# ============================================================
# USER FUNCTIONS
# ============================================================

def add_user(name, email, password):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO users
        (name, email, password)
        VALUES (?, ?, ?)
        """,
        (name, email, password)
    )

    connection.commit()

    connection.close()


def get_user_by_email(email):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email = ?
        """,
        (email,)
    )

    user = cursor.fetchone()

    connection.close()

    return user


# ============================================================
# SKILL FUNCTIONS
# ============================================================

def add_skill(
    user_id,
    skill_name,
    category,
    current_level,
    target_level
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO skills
        (
            user_id,
            skill_name,
            category,
            current_level,
            target_level
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            skill_name,
            category,
            current_level,
            target_level
        )
    )

    connection.commit()

    connection.close()


def get_skills_by_user(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            skill_name,
            category,
            current_level,
            target_level
        FROM skills
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    )

    skills = cursor.fetchall()

    connection.close()

    return skills


# ============================================================
# ACTIVITY FUNCTIONS
# ============================================================

def add_activity(
    user_id,
    activity_name,
    description,
    activity_date,
    skill_id=None
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO activities
        (
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )
    )

    connection.commit()

    connection.close()


def get_activities_by_user(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            activity_name,
            description,
            activity_date,
            completed,
            skill_id
        FROM activities
        WHERE user_id = ?
        ORDER BY activity_date DESC, id DESC
        """,
        (user_id,)
    )

    activities = cursor.fetchall()

    connection.close()

    return activities


def complete_activity(user_id, activity_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE activities
        SET completed = 1
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    connection.commit()

    connection.close()


# ============================================================
# OVERALL ACTIVITY PROGRESS
# ============================================================

def get_activity_progress(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        """,
        (user_id,)
    )

    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND completed = 1
        """,
        (user_id,)
    )

    completed = cursor.fetchone()[0]

    connection.close()

    if total == 0:

        return 0

    progress = int(
        (completed / total) * 100
    )

    return progress


# ============================================================
# DAY STREAK
# ============================================================

def get_day_streak(user_id):

    from datetime import date, timedelta

    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT activity_date
        FROM activities
        WHERE user_id = ?
        AND completed = 1
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    connection.close()

    completed_dates = set()

    for row in rows:

        if row[0]:

            date_text = str(row[0])[:10]

            try:

                completed_date = date.fromisoformat(
                    date_text
                )

                completed_dates.add(
                    completed_date
                )

            except ValueError:

                pass

    today = date.today()

    if today not in completed_dates:

        return 0

    streak = 0

    current_date = today

    while current_date in completed_dates:

        streak += 1

        current_date -= timedelta(days=1)

    return streak


# ============================================================
# SKILL-SPECIFIC PROGRESS
# ============================================================

def get_skill_progress(user_id, skill_id):

    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND skill_id = ?
        """,
        (
            user_id,
            skill_id
        )
    )

    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND skill_id = ?
        AND completed = 1
        """,
        (
            user_id,
            skill_id
        )
    )

    completed = cursor.fetchone()[0]

    connection.close()

    if total == 0:

        return 0

    progress = int(
        (completed / total) * 100
    )

    return progress

def delete_activity(user_id, activity_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM activities
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    connection.commit()

    connection.close()

def update_activity(
    user_id,
    activity_id,
    activity_name,
    description,
    activity_date,
    skill_id
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE activities
        SET activity_name = ?,
            description = ?,
            activity_date = ?,
            skill_id = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            activity_name,
            description,
            activity_date,
            skill_id,
            activity_id,
            user_id
        )
    )

    connection.commit()

=======
import sqlite3

DATABASE = "database/skillforge.db"


# ============================================================
# CREATE DATABASE
# ============================================================

def create_database():

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    # --------------------------------------------------------
    # Users table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # --------------------------------------------------------
    # Skills table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skill_name TEXT NOT NULL,
            category TEXT,
            current_level INTEGER DEFAULT 0,
            target_level INTEGER DEFAULT 100,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # --------------------------------------------------------
    # Activities table
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            activity_name TEXT NOT NULL,
            description TEXT,
            activity_date DATE NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # --------------------------------------------------------
    # Safely add skill_id to existing activities table
    # --------------------------------------------------------

    cursor.execute("PRAGMA table_info(activities)")

    columns = [column[1] for column in cursor.fetchall()]

    if "skill_id" not in columns:

        cursor.execute("""
            ALTER TABLE activities
            ADD COLUMN skill_id INTEGER
        """)

    connection.commit()

    connection.close()


# ============================================================
# USER FUNCTIONS
# ============================================================

def add_user(name, email, password):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO users
        (name, email, password)
        VALUES (?, ?, ?)
        """,
        (name, email, password)
    )

    connection.commit()

    connection.close()


def get_user_by_email(email):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email = ?
        """,
        (email,)
    )

    user = cursor.fetchone()

    connection.close()

    return user


# ============================================================
# SKILL FUNCTIONS
# ============================================================

def add_skill(
    user_id,
    skill_name,
    category,
    current_level,
    target_level
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO skills
        (
            user_id,
            skill_name,
            category,
            current_level,
            target_level
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            skill_name,
            category,
            current_level,
            target_level
        )
    )

    connection.commit()

    connection.close()


def get_skills_by_user(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            skill_name,
            category,
            current_level,
            target_level
        FROM skills
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    )

    skills = cursor.fetchall()

    connection.close()

    return skills


# ============================================================
# ACTIVITY FUNCTIONS
# ============================================================

def add_activity(
    user_id,
    activity_name,
    description,
    activity_date,
    skill_id=None
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO activities
        (
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            activity_name,
            description,
            activity_date,
            skill_id
        )
    )

    connection.commit()

    connection.close()


def get_activities_by_user(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            activity_name,
            description,
            activity_date,
            completed,
            skill_id
        FROM activities
        WHERE user_id = ?
        ORDER BY activity_date DESC, id DESC
        """,
        (user_id,)
    )

    activities = cursor.fetchall()

    connection.close()

    return activities


def complete_activity(user_id, activity_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE activities
        SET completed = 1
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    connection.commit()

    connection.close()


# ============================================================
# OVERALL ACTIVITY PROGRESS
# ============================================================

def get_activity_progress(user_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        """,
        (user_id,)
    )

    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND completed = 1
        """,
        (user_id,)
    )

    completed = cursor.fetchone()[0]

    connection.close()

    if total == 0:

        return 0

    progress = int(
        (completed / total) * 100
    )

    return progress


# ============================================================
# DAY STREAK
# ============================================================

def get_day_streak(user_id):

    from datetime import date, timedelta

    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT activity_date
        FROM activities
        WHERE user_id = ?
        AND completed = 1
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    connection.close()

    completed_dates = set()

    for row in rows:

        if row[0]:

            date_text = str(row[0])[:10]

            try:

                completed_date = date.fromisoformat(
                    date_text
                )

                completed_dates.add(
                    completed_date
                )

            except ValueError:

                pass

    today = date.today()

    if today not in completed_dates:

        return 0

    streak = 0

    current_date = today

    while current_date in completed_dates:

        streak += 1

        current_date -= timedelta(days=1)

    return streak


# ============================================================
# SKILL-SPECIFIC PROGRESS
# ============================================================

def get_skill_progress(user_id, skill_id):

    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND skill_id = ?
        """,
        (
            user_id,
            skill_id
        )
    )

    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM activities
        WHERE user_id = ?
        AND skill_id = ?
        AND completed = 1
        """,
        (
            user_id,
            skill_id
        )
    )

    completed = cursor.fetchone()[0]

    connection.close()

    if total == 0:

        return 0

    progress = int(
        (completed / total) * 100
    )

    return progress

def delete_activity(user_id, activity_id):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM activities
        WHERE id = ? AND user_id = ?
        """,
        (activity_id, user_id)
    )

    connection.commit()

    connection.close()

def update_activity(
    user_id,
    activity_id,
    activity_name,
    description,
    activity_date,
    skill_id
):

    connection = sqlite3.connect(DATABASE, timeout=10)

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE activities
        SET activity_name = ?,
            description = ?,
            activity_date = ?,
            skill_id = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            activity_name,
            description,
            activity_date,
            skill_id,
            activity_id,
            user_id
        )
    )

    connection.commit()

>>>>>>> origin/main
    connection.close()