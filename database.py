import sqlite3
DB="tickets.db"
def init_db():
    con=sqlite3.connect(DB);cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY,title TEXT,user TEXT,status TEXT)")
    con.commit();con.close()
def add_ticket(title,user):
    con=sqlite3.connect(DB);cur=con.cursor()
    cur.execute("INSERT INTO tickets(title,user,status) VALUES(?,?,?)",(title,user,"Open"))
    con.commit();con.close()
def list_tickets():
    con=sqlite3.connect(DB);cur=con.cursor()
    rows=cur.execute("SELECT * FROM tickets").fetchall()
    con.close();return rows
