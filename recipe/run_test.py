from pathlib import Path
from tempfile import TemporaryDirectory

from LockFileSemaphore import FileLock


with TemporaryDirectory() as directory:
    first = Path(directory) / "locks" / "first.lock"
    second = first.with_name("second.lock")

    with FileLock(first, timeout=0):
        with FileLock(second, timeout=0):
            assert first.is_file() and second.is_file()

        assert not second.exists()
        try:
            with FileLock(first, timeout=0, retry_interval=0):
                raise AssertionError("Releasing the second lock also released the first")
        except TimeoutError:
            pass

    with FileLock(first, timeout=0):
        assert first.is_file()
    assert not first.exists()
