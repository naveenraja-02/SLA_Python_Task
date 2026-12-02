import mysql.connector

dbconnection = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="root",
    database="emp_db"
)
#
# print(dbconnection.is_connected())

name = input("Enter your name: ")
department = input("Enter your department: ")
experience = int(input("Enter your experience: "))
if (dbconnection.is_connected()):
    cursor = dbconnection.cursor()
    query = "insert into employee(name,department,experience) values(%s,%s,%s)"
    values = (name,department,experience)

    # query = "update employee set department = %s where emp_id = %s"
    # values = (department,3)
    #
    # query = "delete from employee where emp_id = %s"
    # values = (4,)
    cursor.execute(query, values)
    dbconnection.commit()
    cursor.execute("select * from employee")
    rows = cursor.fetchall()



-----------------------------------------------------------------------------
MySQL : 

create database emp_db;

use emp_db;

create table employee(
	emp_id int auto_increment primary key,
    name varchar(50),
    department varchar(50),
    experience int
    );

select * from employee;
