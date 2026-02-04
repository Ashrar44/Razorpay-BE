import mysql.connector
from mysql.connector import Error

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'razorpay'
}

def db_config_repo():
    return db_config

class Database:
    def get_connection(self):
        try:
            return mysql.connector.connect(**db_config)
        except Error as e:
            print(f"Database connection error: {e}")
            return None

db = Database()