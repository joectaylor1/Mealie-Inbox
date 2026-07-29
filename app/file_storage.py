"""
Handles saving uploaded files.

"""

from datetime import datetime
from app.config import settings

UPLOAD_FOLDER = settings.UPLOAD_FOLDER

def save_photo(file_bytes: bytes, extension: str = ".jpg") -> str:

    # Make sure the directory exists.
    UPLOAD_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Create a unique filename based on time.
    filename = (
        datetime.now()
        .strftime("%Y%m%d_%H%M%S_%f")
        + extension
    )

    filepath = UPLOAD_FOLDER / filename

    # Write the image data.
    filepath.write_bytes(file_bytes)

    return filename