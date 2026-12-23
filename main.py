import os
import tempfile
from pathlib import Path

CONTENT = "Paleolithic."


def write_entry(payload: bytes) -> Path:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    fd, tmp = tempfile.mkstemp(dir=out, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    os.chmod(target, 0o644)
    if target.read_bytes() != payload:
        raise RuntimeError("entry.txt read-back mismatch")
    return target


def main() -> int:
    payload = (CONTENT + "\n").encode("utf-8")
    write_entry(payload)
    print(CONTENT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
