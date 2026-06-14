import psycopg2


def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="tfm_sanidad",
        user="postgres",
        password="tfm1234"
    )

    return conn