import mysql.connector as SQLC

# Connect to MySQL
DataBase = SQLC.connect(
  host="localhost",
  user="root",
  password="Sheck1983$",
  database = "CustomerDB"
)
def showtables():
  
  Cursor = DataBase.cursor()
  Cursor.execute("SHOW TABLES")
  for i in Cursor:
    if len(i)>0:
      
      print(i)
    else:
      print("no tables to display")   
# Create a cursor object
Cursor = DataBase.cursor()
print("add the table to drop")
tablename=input()

# Execute command to create the database
Cursor.execute("DROP TABLE IF EXISTS" + tablename)

print("table shift dropped successfully")
# printing all the tables
showtables()

# finally closing the database connection
DataBase.close()
