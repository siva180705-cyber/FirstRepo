import mysql.connector

connection = None

try:
    print("Connecting to MySQL...")

    connection = mysql.connector.MySQLConnection()

    connection.connect(
        host="::1",
        port=3306,
        user="root",
        password="saravanan",
        database="product",
        connection_timeout=5
    )

    print("Connected to MySQL successfully!")

except mysql.connector.Error as e:
    print("MySQL Error:", e)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")