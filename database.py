import os

import psycopg

from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg.connect(
        host="localhost",
        dbname="learningdb",
        user="postgres",
        password = os.getenv("DB_PASSWORD")
    )