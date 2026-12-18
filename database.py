import psycopg
from getpass import getpass


def get_connection():
    password = getpass("Enter database password: ")

    connection = psycopg.connect(
        host="localhost",
        port=5433,
        dbname="placetrack",
        user="postgres",
        password=password
    )

    return connection

if __name__ == "__main__":
    connection = get_connection()
    print("Database connected successfully.")
    connection.close()