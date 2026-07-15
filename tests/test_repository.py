import sqlite3
import unittest

from app.db import SCHEMA
from app.models import Sample
from app.repository import SampleRepository


class SampleRepositoryTest(unittest.TestCase):
    def setUp(self):
        conn = sqlite3.connect(":memory:")
        conn.row_factory = sqlite3.Row
        conn.executescript(SCHEMA)
        self.repo = SampleRepository(conn)
        self.repo.create(Sample("S-001", "실리콘 웨이퍼-8인치", 0.5, 0.92, 480))

    def test_create_duplicate_raises(self):
        with self.assertRaises(ValueError):
            self.repo.create(Sample("S-001", "dup", 0.1, 0.9, 0))

    def test_get(self):
        sample = self.repo.get("S-001")
        self.assertEqual(sample.name, "실리콘 웨이퍼-8인치")

    def test_get_missing_raises(self):
        with self.assertRaises(KeyError):
            self.repo.get("S-999")

    def test_list_all(self):
        self.assertEqual(len(self.repo.list_all()), 1)

    def test_update_stock(self):
        self.repo.update_stock("S-001", 100)
        self.assertEqual(self.repo.get("S-001").stock, 100)

    def test_update_missing_raises(self):
        with self.assertRaises(KeyError):
            self.repo.update_stock("S-999", 1)

    def test_delete(self):
        self.repo.delete("S-001")
        self.assertEqual(self.repo.list_all(), [])

    def test_delete_missing_raises(self):
        with self.assertRaises(KeyError):
            self.repo.delete("S-999")


if __name__ == "__main__":
    unittest.main()
