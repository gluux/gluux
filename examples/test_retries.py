"""Run from the repository root with python3 examples/test_retries.py -v."""
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier

from retries import create_schema, open_ticket


class RetryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "tickets.db"
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        create_schema(self.db)

    def test_same_key_is_scoped_to_caller(self):
        a = open_ticket(self.db, "alice", "r7", "Missing parcel")
        b = open_ticket(self.db, "bob", "r7", "Missing parcel")
        self.assertNotEqual(a, b)

    def test_changed_payload_preserves_original(self):
        first = open_ticket(self.db, "alice", "r7", "Missing parcel")
        with self.assertRaises(ValueError):
            open_ticket(self.db, "alice", "r7", "Wrong address")
        self.assertEqual(open_ticket(self.db, "alice", "r7", "Missing parcel"), first)

    def test_simultaneous_deliveries(self):
        workers = 8
        gate = Barrier(workers, timeout=10)

        def deliver(_):
            with closing(sqlite3.connect(self.path, timeout=10)) as db:
                gate.wait()
                return open_ticket(db, "alice", "r7", "Missing parcel")

        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(deliver, range(workers)))
        rows = self.db.execute("SELECT id FROM tickets").fetchall()
        self.assertEqual(len(rows), 1)
        self.assertEqual(results, [rows[0][0]] * workers)


if __name__ == "__main__":
    unittest.main()
