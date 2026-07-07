import pymysql

conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="1234",
    database="hoteldb",
    port=3306
)

cursor = conn.cursor()

# to add
def add_customer():

    id = int(input("Enter Customer ID : "))
    cus_name = input("Enter Customer Name : ")
    age = int(input("Enter Age : "))
    gender = input("Enter Gender : ")
    roomno = int(input("Enter Room Number : "))
    room_type = input("Enter Room Type : ")
    no_of_days = int(input("Enter Number of Days : "))

    bill = no_of_days * 2000

    sql = """INSERT INTO customer
    (id,cus_name,age,gender,roomno,room_type,no_of_days,bill)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s)"""

    cursor.execute(sql,(id,cus_name,age,gender,roomno,room_type,no_of_days,bill))

    conn.commit()

    print("Customer Added Successfully")

# to read
def view_customer():

    cursor.execute("SELECT * FROM customer")

    rows = cursor.fetchall()

    print("ID\tNAME\tAGE\tGENDER\tROOM\tTYPE\tDAYS\tBILL")
    print("-"*70)

    for row in rows:
        print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}\t{row[5]}\t{row[6]}\t{row[7]}")
# to update
def update_customer():

    id = int(input("Enter Customer ID : "))

    cus_name = input("Enter New Name : ")
    age = int(input("Enter New Age : "))
    gender = input("Enter New Gender : ")
    roomno = int(input("Enter New Room Number : "))
    room_type = input("Enter New Room Type : ")
    no_of_days = int(input("Enter Number of Days : "))

    bill = no_of_days * 2000

    sql = """UPDATE customer
    SET cus_name=%s,
    age=%s,
    gender=%s,
    roomno=%s,
    room_type=%s,
    no_of_days=%s,
    bill=%s
    WHERE id=%s"""

    cursor.execute(sql,(cus_name,age,gender,roomno,room_type,no_of_days,bill,id))

    conn.commit()

    print("Customer Updated Successfully")
# to delete 
def delete_customer():

    id = int(input("Enter Customer ID : "))

    sql = "DELETE FROM customer WHERE id=%s"

    cursor.execute(sql,(id,))

    conn.commit()

    print("Customer Deleted Successfully")
# using while 
while True:

    print("\nHOTEL MANAGEMENT SYSTEM")
    print("1. Add Customer")
    print("2. View Customer")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Exit")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        add_customer()

    elif choice == 2:
        view_customer()

    elif choice == 3:
        update_customer()

    elif choice == 4:
        delete_customer()

    elif choice == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")






# create database hoteldb;
# use hoteldb;
# create table customer(
# id int primary key,
# cus_name varchar(100)
# ,age int not null,
# gender varchar(1123),
# roomno int not null,
# room_type varchar(121),
# no_of_days varchar(1213),
# bill float)
# select* from customer

# statement for connction
# pip install pymysql








