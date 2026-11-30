import sqlite3
conn = sqlite3.connect("demo.db")
print("opened database successfully")
conn.execute("delete from register where username=abhishekv")
print("table deleted successfully")
conn.close()