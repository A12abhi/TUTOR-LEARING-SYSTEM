import sqlite3
conn = sqlite3.connect("abhishek v.db")
print("opened database successfully")
conn.execute("CREATE TABLE register (username varchar,password varchar,phone varchar,gender varchar)")
print("table created successfully")
conn.close()
