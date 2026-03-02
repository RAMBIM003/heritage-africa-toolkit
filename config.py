from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class BrandPreset:
    name: str
    tagline: str
    min_clip_seconds: float
    max_clip_seconds: float
    preferred_clip_seconds: float
    transition_type: str
    transition_duration: float
    weight_motion: float
    weight_stability: float
    weight_color_richness: float
    weight_brightness: float
    weight_faces: float
    music_style: str
    color_grade: str
    search_bias_terms: List[str] = field(default_factory=list)

BRAND_PRESETS: Dict[str, BrandPreset] = {
    "majestic-africa": BrandPreset(
        name="Majestic Africa",
        tagline="Experience the wild in extraordinary comfort",
        min_clip_seconds=3.0, max_clip_seconds=8.0, preferred_clip_seconds=5.0,
        transition_type="crossfade", transition_duration=1.0,
        weight_motion=0.3, weight_stability=0.8, weight_color_richness=0.7,
        weight_brightness=0.6, weight_faces=0.2,
        music_style="ambient, cinematic, orchestral", color_grade="warm",
        search_bias_terms=["luxury", "safari", "golden hour"],
    ),
    "motherland-discovery": BrandPreset(
        name="Motherland Discovery",
        tagline="Welcome home. Your ancestors are waiting.",
        min_clip_seconds=2.5, max_clip_seconds=6.0, preferred_clip_seconds=4.0,
        transition_type="crossfade", transition_duration=0.8,
        weight_motion=0.5, weight_stability=0.5, weight_color_richness=0.8,
        weight_brightness=0.5, weight_faces=0.7,
        music_style="afrobeat, cultural", color_grade="vibrant",
        search_bias_terms=["heritage", "community", "vibrant"],
    ),
    "cape-town-lifestyle": BrandPreset(
        name="Cape Town Lifestyle",
        tagline="Where Africa meets the Atlantic",
        min_clip_seconds=2.5, max_clip_seconds=7.0, preferred_clip_seconds=4.5,
        transition_type="crossfade", transition_duration=0.8,
        weight_motion=0.4, weight_stability=0.7, weight_color_richness=0.9,
        weight_brightness=0.8, weight_faces=0.5,
        music_style="afro-house, deep house, chill coastal", color_grade="vibrant",
        search_bias_terms=["coastal", "urban", "modern"],
    ),
    "social-media": BrandPreset(
        name="Social Media (TikTok/Reels)",
        tagline="Short, punchy, scroll-stopping",
        min_clip_seconds=1.5, max_clip_seconds=4.0, preferred_clip_seconds=2.5,
        transition_type="cut", transition_duration=0.0,
        weight_motion=0.8, weight_stability=0.3, weight_color_richness=0.9,
        weight_brightness=0.7, weight_faces=0.5,
        music_style="trending, energetic", color_grade="vibrant",
        search_bias_terms=["action", "stunning"],
    ),
}

@dataclass
class OutputFormat:
    name: str
    width: int
    height: int
    fps: int
    max_duration_seconds: int
    codec: str
    bitrate: str
    file_suffix: str

OUTPUT_FORMATS: Dict[str, OutputFormat] = {
    "tiktok": OutputFormat("TikTok / Instagram Reels (9:16)", 1080, 1920, 30, 60, "libx264", "8M", "_tiktok.mp4"),
    "youtube": OutputFormat("YouTube / Website (16:9)", 1920, 1080, 30, 300, "libx264", "10M", "_youtube.mp4"),
    "instagram-square": OutputFormat("Instagram Feed (1:1 Square)", 1080, 1080, 30, 60, "libx264", "8M", "_square.mp4"),
    "web-hero": OutputFormat("Website Hero Loop", 1920, 1080, 24, 15, "libx264", "6M", "_hero.mp4"),
    "email-gif": OutputFormat("Email GIF Header", 600, 338, 12, 4, "gif", "", "_email.gif"),
}


CLOUDINARY_CONFIG = {
    "cloud_name": "dtpu2uiu7",
    "api_key": "377515995947149",
    "api_secret": "m79yJMZJY4UKV89zsuGSZA9wyF0"
}