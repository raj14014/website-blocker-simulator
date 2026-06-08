from database.db import get_connection

def add_log(action):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO logs(action) VALUES(?)",
        (action,)
    )

    conn.commit()
    conn.close()