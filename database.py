import psycopg

import os

password = os.getenv("DB_PASSWORD")

def get_connection():
    return psycopg.connect(
        host="localhost",
        dbname="learningdb",
        user="postgres",
        password=password
    )