import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="nullpointers"
)

print(mydb)

mycursor = mydb.cursor()

mycursor.execute("USE testdb")
mycursor.execute("select * from JOBS")
for db in mycursor:
    print(db[0])
    print(db)
