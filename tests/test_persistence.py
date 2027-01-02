import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import services.persistence.exercise_repository as repo


class TestPersistence(unittest.TestCase):
    def setUp(self):
        self._orig_path = repo._DB_PATH
        self._tmp_dir = tempfile.TemporaryDirectory()
        repo._DB_PATH = os.path.join(self._tmp_dir.name, "test.db")
        repo._get_connection.clear()
        repo.init_db()

    def tearDown(self):
        repo._get_connection.clear()
        repo._DB_PATH = self._orig_path
        self._tmp_dir.cleanup()

    def test_auth_hashing_and_verification(self):
        user = repo.authenticate_user("alice", "secret123")
        self.assertIsNotNone(user)
        self.assertIsNotNone(repo.authenticate_user("alice", "secret123"))
        self.assertIsNone(repo.authenticate_user("alice", "wrongpass"))

        row = repo.get_user("alice")
        self.assertNotEqual(row["password_hash"], "secret123")
        self.assertIn("$", row["password_hash"])

    def test_same_day_exercise_upsert(self):
        user = repo.authenticate_user("bob", "pass123")
        repo.add_exercise(user["id"], "Squats", 10, 1, 40)
        repo.add_exercise(user["id"], "Squats", 15, 1, 55)
        rows = repo.get_users_exercises(user["id"])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["reps"], 25)
        self.assertEqual(rows[0]["sets"], 2)
        self.assertEqual(rows[0]["time"], 95)


if __name__ == "__main__":
    unittest.main()
