import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="dev@1234"
)
cursor = mydb.cursor()
#mycursor.execute("CREATE DATABASE fitness_tracker")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="dev@1234",
    database="fitness_tracker"
)
cursor = mydb.cursor()
'''
cursor.execute(""" 
create table userinfo(
               Name varchar(20) Primary Key,
               Age int,
               Weight int,
               Height int,
               BMI int
)               
""")
'''
mydb.commit()
cursor.execute("select * from userinfo")
records = cursor.fetchall()
for row in records:
    print(row)