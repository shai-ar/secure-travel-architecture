import unittest,tempfile,sqlite3
from pathlib import Path
from booking import Booking
class Tests(unittest.TestCase):
    def test_booking(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"db"); b=Booking(p)
            with sqlite3.connect(p) as db:
                db.execute("INSERT INTO inventory VALUES(?,?,?)",("a","r",1))
            self.assertEqual(b.reserve("a","1","r"),"1")
            self.assertEqual(Booking(p).reserve("a","1","r"),"1")
            for args in [("a","2","r"),("b","1","r"),("a","1","other")]:
                with self.assertRaises(ValueError): b.reserve(*args)
            with sqlite3.connect(p) as db:
                self.assertEqual(db.execute("SELECT available FROM inventory").fetchone()[0],0)
                self.assertEqual(db.execute("SELECT count(*) FROM reservations").fetchone()[0],1)
