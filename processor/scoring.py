from pathlib import Path
import hashlib

def score_clip(video_path: Path, brand_key: str | None = None) -> float:
    hash_input = f"{video_path.name}-{brand_key}".encode()
    digest = hashlib.sha256(hash_input).hexdigest()
    base_score = int(digest[:8], 16) / 0xFFFFFFFF
    return round(0.4 + (base_score * 0.55), 3)