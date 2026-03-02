from pathlib import Path
import time, shutil
from processor.assembly import assemble_video_pipeline
from processor.upload import upload_video_to_cloudinary

BASE_UPLOAD_DIR = Path("local_uploads")
BRAND_OUTPUT_FORMAT = {
    "majestic-africa": "youtube",
    "motherland-discovery": "youtube",
    "cape-town-lifestyle": "tiktok",
    "social-media": "tiktok",
}

def process_video_task(video_path: Path):
    try:
        brand_key = video_path.parts[-3]
        fmt_key = BRAND_OUTPUT_FORMAT[brand_key]
        
        # Assemble
        out_file = assemble_video_pipeline(brand_key, fmt_key)
        # Upload
        upload_video_to_cloudinary(out_file, brand_key)
        
        # Cleanup: Move raw to processed folder
        proc_dir = video_path.parent.parent / "processed"
        proc_dir.mkdir(exist_ok=True)
        shutil.move(str(video_path), proc_dir / video_path.name)
        print(f"Success: {video_path.name}")
    except Exception as e:
        print(f"Error: {e}")

def watch_folders():
    print("Watcher Active...")
    while True:
        for raw_dir in BASE_UPLOAD_DIR.glob("*/raw"):
            for file in raw_dir.glob("*.mp4"):
                process_video_task(file)
        time.sleep(5)

if __name__ == "__main__":
    watch_folders()