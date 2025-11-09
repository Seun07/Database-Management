import mysql.connector as SQLC

# Connect to MySQL
DataBase = SQLC.connect(
  host="localhost",
  user="root",
  password="Sheck1983$"
)
def showdatabases():

        Cursor.execute("SHOW DATABASES")
        for i in Cursor:
                print(i)
                
Cursor = DataBase.cursor()

showdatabases()
