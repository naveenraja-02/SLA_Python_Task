import mysql.connector

dbconnection = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="root",
    database="student_db"
)

# print(dbconnection.is_connected())

id = int(input("Enter your ID: "))
name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter your course: ")

if (dbconnection.is_connected()):
    cursor = dbconnection.cursor()
    query = "insert into student(id,name,age,course) values(%s,%s,%s,%s)"
    values = (id,name,age,course)
    # query = "update student set age=%s where id=%s"
    # values = (30,1)
    # query = "delete from student where id=%s"
    # values = (1)
    cursor.execute(query, values)
    dbconnection.commit()
    cursor.execute("select * from student")
    result = cursor.fetchall()
    for row in result:
        print(row)