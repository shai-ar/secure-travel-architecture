"""Atomic local inventory holds with expiry."""
import sqlite3
class Holds:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.executescript("CREATE TABLE IF NOT EXISTS stock(id TEXT PRIMARY KEY, available INTEGER CHECK(available>=0)); CREATE TABLE IF NOT EXISTS holds(id TEXT PRIMARY KEY, item TEXT, expires INTEGER);")
    def seed(self,item,count):
        if type(count) is not int or count<0:
            raise ValueError("stock")
        with self.db:
            self.db.execute("INSERT INTO stock VALUES (?,?)",(item,count))
    def hold(self,key,item,now,ttl):
        if type(now) is not int or type(ttl) is not int or not 0<ttl<=3600:
            raise ValueError("expiry")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if self.db.execute("UPDATE stock SET available=available-1 WHERE id=? AND available>0",(item,)).rowcount!=1:
                return False
            self.db.execute("INSERT INTO holds VALUES (?,?,?)",(key,item,now+ttl))
            return True
    def expire(self,now):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            rows=self.db.execute("SELECT id,item FROM holds WHERE expires<=?",(now,)).fetchall()
            for key,item in rows:
                self.db.execute("UPDATE stock SET available=available+1 WHERE id=?",(item,))
                self.db.execute("DELETE FROM holds WHERE id=?",(key,))
            return len(rows)
    def close(self):
        self.db.close()
