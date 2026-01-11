import mysql.connector
from mysql.connector import Error
import sys

def test_connection():
    print("Trying to connect to MySQL...", flush=True)
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="flexi",
            password="FlexiPass123",
            database="fleximart",
            auth_plugin='mysql_native_password'
        )
        if conn.is_connected():
            print("✅ Connection successful!", flush=True)
        else:
            print("❌ Connection failed", flush=True)
    except Error as e:
        print(f"Error: {e}", flush=True)
    finally:
        try:
            if conn.is_connected():
                conn.close()
                print("Connection closed.", flush=True)
        except NameError:
            print("Connection object not created.", flush=True)

if __name__ == "__main__":
    test_connection()
