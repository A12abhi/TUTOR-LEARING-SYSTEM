import sqlite3
conn = sqlite3.connect("demo.db")
print("opened database successfully")
conn.execute("CREATE TABLE qregister (username varchar,password varchar,phone varchar,email varchar)")
print("table created successfully")
conn.close()
