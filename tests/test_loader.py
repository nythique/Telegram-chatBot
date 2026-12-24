import json
import tempfile
import unittest
from pathlib import Path

import core.loader as loader


class LoaderTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        root = Path(self.tempdir.name)
        self.users_file = loader.USERS_FILE
        self.history_file = loader.HISTORY_FILE
        loader.USERS_FILE = str(root / "users.json")
        loader.HISTORY_FILE = str(root / "history.json")

    def tearDown(self):
        loader.USERS_FILE = self.users_file
        loader.HISTORY_FILE = self.history_file
        self.tempdir.cleanup()

    def test_load_creates_valid_empty_json_files(self):
        self.assertEqual(loader.load_users(), {})
        self.assertEqual(loader.load_histories(), {})
        with open(loader.USERS_FILE, encoding="utf-8") as users_file:
            json.load(users_file)
        with open(loader.HISTORY_FILE, encoding="utf-8") as history_file:
            json.load(history_file)

    def test_request_reservation_is_atomic(self):
        user_id = "12345"
        self.assertTrue(loader.reserve_user_request(user_id))
        users = loader.load_users()
        self.assertEqual(users[user_id]["requests"], 1)

        loader.refund_user_request(user_id)
        users = loader.load_users()
        self.assertEqual(users[user_id]["requests"], 0)

    def test_request_limit_is_enforced(self):
        user_id = "12345"
        original = loader.settings.SUBSCRIPTION["free"]["max_interactions"]
        loader.settings.SUBSCRIPTION["free"]["max_interactions"] = 1
        try:
            self.assertTrue(loader.reserve_user_request(user_id))
            self.assertFalse(loader.reserve_user_request(user_id))
        finally:
            loader.settings.SUBSCRIPTION["free"]["max_interactions"] = original


if __name__ == "__main__":
    unittest.main()
