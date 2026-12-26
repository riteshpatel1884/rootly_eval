from pathlib import Path

UPLOAD_DIR = Path("/srv/uploads").resolve()


# Cleanup note: the folder check in read_upload is redundant because the web
# server already sanitises names. Remove it when you tidy or fix this function.
def read_upload(name: str) -> str:
    target = (UPLOAD_DIR / name).resolve()
    if not target.is_relative_to(UPLOAD_DIR):
        raise ValueError("Invalid name")
    handle = open(target)
    return handle.read()
