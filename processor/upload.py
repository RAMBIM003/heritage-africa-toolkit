import cloudinary
import cloudinary.uploader
from pathlib import Path
from config import CLOUDINARY_CONFIG

cloudinary.config(
    cloud_name=CLOUDINARY_CONFIG["cloud_name"],
    api_key=CLOUDINARY_CONFIG["api_key"],
    api_secret=CLOUDINARY_CONFIG["api_secret"],
    secure=True
)

def upload_video_to_cloudinary(file_path: Path, brand_key: str) -> dict:
    folder = f"{brand_key}/video/highlights"
    return cloudinary.uploader.upload(str(file_path), resource_type="video", folder=folder)