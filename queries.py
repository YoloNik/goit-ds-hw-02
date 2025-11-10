from db_connect import get_connection


# Отримати всіх користувачів
def get_users():
    """Return all users (id, fullname, email)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, fullname, email FROM users;")
    rows = cur.fetchall()
    conn.close()
    return rows


# Отримати всі завдання певного користувача.
def get_tasks_by_user(user_id: int):
    """Return all tasks belonging to a specific user (with readable status)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.id, t.title, t.description, s.name AS status, u.fullname
        FROM tasks t
        JOIN users u ON t.user_id = u.id
        JOIN status s ON t.status_id = s.id
        WHERE u.id = ?;
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows


# Вибрати завдання за певним статусом.
def get_tasks_by_status(status_name: str):
    """Return all tasks that have the given status name."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.id, t.title, t.description, s.name AS status, u.fullname
        FROM tasks t
        JOIN status s ON t.status_id = s.id
        JOIN users u ON t.user_id = u.id
        WHERE s.name = ?;
    """, (status_name,))
    rows = cur.fetchall()
    conn.close()
    return rows


# Оновити статус конкретного завдання.
def update_task_status(task_id: int, new_status: str):
    """Update task status by its ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE tasks
        SET status_id = (SELECT id FROM status WHERE name = ?)
        WHERE id = ?;
    """, (new_status, task_id))
    conn.commit()
    conn.close()


# Отримати список користувачів, які не мають жодного завдання.
def get_users_without_tasks():
    """Return users who have no tasks."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, fullname, email
        FROM users
        WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


# Додати нове завдання для конкретного користувача.
def add_task(title: str, description: str, status_name: str, user_id: int):
    """Insert new task for specific user."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tasks (title, description, status_id, user_id)
        VALUES (?, ?, (SELECT id FROM status WHERE name = ?), ?);
    """, (title, description, status_name, user_id))
    conn.commit()
    conn.close()


# Отримати всі завдання, які ще не завершено.
def get_unfinished_tasks():
    """Return all tasks that are not completed."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.id, t.title, t.description, s.name AS status, u.fullname
        FROM tasks t
        JOIN status s ON t.status_id = s.id
        JOIN users u ON t.user_id = u.id
        WHERE s.name != 'completed';
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


# Видалити конкретне завдання.
def delete_task(task_id: int):
    """Delete task by its ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = ?;", (task_id,))
    conn.commit()
    conn.close()


# Знайти користувачів з певною електронною поштою.
def find_users_by_email(pattern: str):
    """Find users whose email matches given pattern."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, fullname, email FROM users WHERE email LIKE ?;", (f"%{pattern}%",))
    rows = cur.fetchall()
    conn.close()
    return rows


# Оновити ім'я користувача.
def update_user_name(user_id: int, new_name: str):
    """Update user's fullname by ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE users SET fullname = ? WHERE id = ?;", (new_name, user_id))
    conn.commit()
    conn.close()


# Отримати кількість завдань для кожного статусу.
def count_tasks_by_status():
    """Return count of tasks for each status."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT s.name AS status, COUNT(t.id) AS total_tasks
        FROM status s
        LEFT JOIN tasks t ON t.status_id = s.id
        GROUP BY s.name;
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


# Отримати завдання, які призначені користувачам з певною доменною частиною електронної пошти.
def get_tasks_by_email_domain(domain: str):
    """Return tasks assigned to users with given email domain."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.title, u.fullname, u.email, s.name AS status
        FROM tasks t
        JOIN users u ON t.user_id = u.id
        JOIN status s ON t.status_id = s.id
        WHERE u.email LIKE ?;
    """, (f"%@{domain}",))
    rows = cur.fetchall()
    conn.close()
    return rows


# Отримати список завдань, що не мають опису.
def get_tasks_without_description():
    """Return tasks that have no description."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.id, t.title, u.fullname, s.name AS status
        FROM tasks t
        JOIN users u ON t.user_id = u.id
        JOIN status s ON t.status_id = s.id
        WHERE t.description IS NULL OR TRIM(t.description) = '';
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


# Вибрати користувачів та їхні завдання, які є у статусі 'in progress'
def get_users_with_in_progress_tasks():
    """Return users and their tasks with status 'in progress'."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.fullname, t.title
        FROM users u
        INNER JOIN tasks t ON u.id = t.user_id
        INNER JOIN status s ON t.status_id = s.id
        WHERE s.name = 'in progress';
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

# Отримати користувачів та кількість їхніх завдань.
def get_users_and_task_counts():
    """Return users and count of their tasks."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.fullname, COUNT(t.id) AS total_tasks
        FROM users u
        LEFT JOIN tasks t ON u.id = t.user_id
        GROUP BY u.id, u.fullname;
    """)
    rows = cur.fetchall()
    conn.close()
    return rows
