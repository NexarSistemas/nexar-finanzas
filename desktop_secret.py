import os
import secrets
import tempfile
from pathlib import Path

from licensing.license_cache import get_user_data_dir


def get_desktop_secret_key() -> str:
    path = get_user_data_dir() / "flask_secret.key"
    try:
        return _read_key(path)
    except FileNotFoundError:
        pass

    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    key = secrets.token_hex(32)
    temporary = tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, prefix=".flask_secret-",
        delete=False,
    )
    try:
        with temporary:
            temporary.write(key)
            temporary.flush()
            os.fsync(temporary.fileno())

        # Publish the complete key without replacing one created by another launch.
        os.link(temporary.name, path)
    except FileExistsError:
        return _read_key(path)
    finally:
        os.unlink(temporary.name)
    return key


def _read_key(path: Path) -> str:
    key = path.read_text(encoding="utf-8").strip()
    if not key:
        raise RuntimeError("El archivo local de SECRET_KEY está vacío.")
    return key
