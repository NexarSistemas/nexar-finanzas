import os
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from models import get_db, init_db
from services import realizar_backup
from tempdir_compat import make_temp_dir


class SQLiteBackupTests(unittest.TestCase):
    def test_backup_includes_recent_commits_from_wal(self):
        temp_dir = make_temp_dir()
        self.addCleanup(temp_dir.cleanup)
        db_path = str(Path(temp_dir.name) / "database.db")
        with patch.dict(os.environ, {"NEXAR_TESTING": "1"}):
            init_db(db_path)

        movimientos = [("income", 1500.0), ("expense", 250.0)]
        with closing(get_db(db_path)) as writer:
            writer.execute("PRAGMA wal_autocheckpoint = 0")
            writer.executemany(
                "INSERT INTO transactions (type, amount, date) VALUES (?, ?, '2026-12-05')",
                movimientos,
            )
            writer.commit()
            self.assertGreater(Path(f"{db_path}-wal").stat().st_size, 0)

            resultado = realizar_backup(db_path, temp_dir.name)
            self.assertTrue(resultado["ok"], resultado["mensaje"])
            copia = Path(temp_dir.name) / "backups" / resultado["archivo"]
            with closing(sqlite3.connect(f"{copia.as_uri()}?mode=ro", uri=True)) as conn:
                self.assertEqual(conn.execute("PRAGMA integrity_check").fetchall(), [("ok",)])
                self.assertEqual(
                    conn.execute("SELECT type, amount FROM transactions ORDER BY id").fetchall(),
                    movimientos,
                )

    def test_backup_error_does_not_publish_invalid_database(self):
        temp_dir = make_temp_dir()
        self.addCleanup(temp_dir.cleanup)
        db_path = Path(temp_dir.name) / "database.db"
        db_path.write_bytes(b"invalid SQLite database")

        resultado = realizar_backup(str(db_path), temp_dir.name)

        self.assertFalse(resultado["ok"])
        self.assertEqual(resultado["archivo"], "")
        self.assertTrue(resultado["mensaje"].startswith("Error al copiar:"))
        self.assertEqual(list((Path(temp_dir.name) / "backups").iterdir()), [])
