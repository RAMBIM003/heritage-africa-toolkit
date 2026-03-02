from pathlib import Path
from config import BRAND_PRESETS, OUTPUT_FORMATS
from processor.scoring import score_clip
from processor.video import concat_videos, resize_video

BASE_UPLOAD_DIR = Path("local_uploads")
OUTPUT_DIR = Path("assembled")
OUTPUT_DIR.mkdir(exist_ok=True)

def assemble_video_pipeline(brand_key: str, output_format_key: str) -> Path:
    brand = BRAND_PRESETS[brand_key]
    fmt = OUTPUT_FORMATS[output_format_key]
    raw_dir = BASE_UPLOAD_DIR / brand_key / "raw"

    clips = list(raw_dir.glob("*.mp4"))
    if not clips: raise RuntimeError("No clips found")

    scored = sorted([(c, score_clip(c, brand_key)) for c in clips], key=lambda x: x[1], reverse=True)
    selected = [c for c, _ in scored[:15]]

    temp_concat = OUTPUT_DIR / f"{brand_key}_temp.mp4"
    final_output = OUTPUT_DIR / f"{brand_key}{fmt.file_suffix}.mp4"

    concat_videos(selected, temp_concat)
    resize_video(temp_concat, final_output, fmt.width, fmt.height, fmt.fps)
    temp_concat.unlink(missing_ok=True)
    
    return final_output
