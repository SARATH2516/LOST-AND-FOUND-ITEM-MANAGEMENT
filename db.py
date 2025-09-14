import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",         # 🔁 Replace this
            password="sarathroot@12",     # 🔁 Replace this
            database="lost_and_found"           # ✅ We created this earlier
        )
        return connection
    except Error as e:
        print("❌ Error connecting to MySQL:", e)
        return None
