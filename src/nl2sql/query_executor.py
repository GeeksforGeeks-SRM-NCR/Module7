import sqlite3

def run_query(sql):

    conn = sqlite3.connect("data/database.db")

    cursor = conn.cursor()

    cursor.execute(sql)

    results = cursor.fetchall()

    conn.close()

    return results
