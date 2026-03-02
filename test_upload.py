from pathlib import Path
from processor.upload import upload_video_to_cloudinary

test_video = Path("local_uploads/majestic-africa/raw/test.mp4")

result = upload_video_to_cloudinary(
    file_path=test_video,
    brand_key="majestic-africa"
)

print(result)