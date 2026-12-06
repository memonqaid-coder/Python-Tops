import sqlite3 as sql
con = sql.connect("mydb.db")
qry=" insert into student values(1,'John','john@example.com',2011122222)"
con.execute(qry)
con.commit()

