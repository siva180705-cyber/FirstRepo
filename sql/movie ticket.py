import mysql.connector 
connection = None
try:
    print("Connecting to MySQL")
    connection = mysql.connector.MySQLConnection()

    connection.connect(
        host="::1",
        port=3306,
        user="root",
        password="saravanan",
        connection_timeout=5
    )
    print("Connected to MySQL successfully")
except mysql.connector.Error as e:
    print("Error:", e)

cursor = connection.cursor()
cursor.execute("use movieticket")
sql = """
CREATE TABLE movieticket (
    Booking_No INT PRIMARY KEY,
    Customer_Name VARCHAR(50),
    Movie_Name VARCHAR(50),
    Price INT
)
"""
def  create_movie_ticket():
    Booking_NO = int(input("Enter Number: "))
    Customer_Name  = input("Enter your Name: ")
    Movie_Name = input("Enter Movie Name: ")
    Price = int(input("Enter Price: "))

    sql  = """ 
    INSERT INTO movieticket (Booking_NO,Customer_Name,Movie_Name,Price)
    VALUES (%s,%s,%s,%s)
    """
    values =(Booking_NO, Customer_Name , Movie_Name ,Price)
    cursor.execute(sql,values)
    connection.commit()
    print("Ticket Booking successfully")

def read_movie_ticket():
    sql = "SELECT*FROM movieticket"
    cursor.execute(sql)
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No Booking found")
    else:
        print("\nBooking_No | Customer_Name | Movie_Name | Price")
    for row in rows:
                print(row[0], "|", row[1], "|", row[2], "|", row[3])

def update_booking():
    booking_no = int(input("Enter Booking No to update: "))
    new_customer = input("Enter New Customer Name: ")
    new_movie = input("Enter New Movie Name: ")
    new_price = int(input("Enter New Price: "))
    sql =""" UPDATE movieticket SET Customer_Name=%s, Movie_Name =%s,
    Price=%s WHERE Booking_No=%s 
    """
    values = (new_customer,new_movie,new_price,booking_no)
    cursor.execute(sql,values)
    connection.commit()
    if cursor.rowcount >0:
         print("Booling updated successfully")
    else:
         print("Booking No not found")
def delete_booking():
        booking_no = int(input("Enter Booking No to delete: "))
        sql = "DELETE FROM movieticket WHERE Booking_No=%s"
        values = (booking_no,)
        cursor.execute(sql, values)
        connection.commit()
        if cursor.rowcount > 0:
            print("Booking deleted successfully!")
        else:
            print("Booking No not found.")

while True:
        print("\n MOVIE TICKET MANAGEMENT ")
        print("1. Add Booking")
        print("2. View Bookings")
        print("3. Update Booking")
        print("4. Delete Booking")
        print("5. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            create_movie_ticket()
        elif choice == "2":
             read_movie_ticket()
        elif choice == "3":
            update_booking()
        elif choice == "4":
            delete_booking()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("try again choice")
