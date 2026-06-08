from database.db import get_connection

def add_website(site):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO websites(website) VALUES(?)",
        (site,)
    )

    conn.commit()
    conn.close()


def get_websites():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM websites"
    )

    data = cursor.fetchall()

    conn.close()

    return data


def delete_website(id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM websites WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()