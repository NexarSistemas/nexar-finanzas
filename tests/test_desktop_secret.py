import os
import stat
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
from unittest.mock import patch

from desktop_secret import get_desktop_secret_key


class DesktopSecretTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.data_dir = Path(temporary.name) / "NexarFinanzas"
        self.path = self.data_dir / "flask_secret.key"
        data_dir = patch("desktop_secret.get_user_data_dir", return_value=self.data_dir)
        data_dir.start()
        self.addCleanup(data_dir.stop)

    def test_new_installations_get_distinct_persistent_keys(self):
        key = get_desktop_secret_key()
        self.assertRegex(key, r"^[a-f0-9]{64}$")
        self.assertEqual(self.path.read_text(encoding="utf-8"), key)
        self.assertEqual(get_desktop_secret_key(), key)
        if os.name == "posix":
            self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)

        with patch("desktop_secret.get_user_data_dir", return_value=self.data_dir / "other"):
            self.assertNotEqual(get_desktop_secret_key(), key)

    def test_existing_local_key_is_reused_without_rewriting_it(self):
        self.data_dir.mkdir()
        self.path.write_text("existing-local-key\n", encoding="utf-8")
        self.assertEqual(get_desktop_secret_key(), "existing-local-key")
        self.assertEqual(self.path.read_text(encoding="utf-8"), "existing-local-key\n")

    def test_concurrent_first_launches_reuse_the_same_key(self):
        barrier = Barrier(2, timeout=10)
        original_link = os.link

        def link_together(source, destination):
            barrier.wait()
            original_link(source, destination)

        with patch("desktop_secret.os.link", side_effect=link_together):
            with ThreadPoolExecutor(max_workers=2) as executor:
                keys = list(executor.map(lambda _: get_desktop_secret_key(), range(2)))

        self.assertEqual(keys, [self.path.read_text(encoding="utf-8")] * 2)
        self.assertEqual(list(self.data_dir.iterdir()), [self.path])
