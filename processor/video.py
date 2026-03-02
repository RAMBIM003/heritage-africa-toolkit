from pathlib import Path
import subprocess

def concat_videos(video_paths: list[Path], output_path: Path):
    list_path = output_path.parent / "inputs.txt"
    with open(list_path, "w") as f:
        for path in video_paths:
            f.write(f"file '{path.absolute()}'\n")
    
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_path), "-c", "copy", str(output_path)]
    subprocess.run(cmd, check=True)
    list_path.unlink()

def resize_video(input_path: Path, output_path: Path, width: int, height: int, fps: int):
    cmd = [
        "ffmpeg", "-y", "-i", str(input_path),
        "-vf", f"scale={width}:{height}", "-r", str(fps),
        "-c:v", "libx264", "-b:v", "8M", str(output_path)
    ]
    subprocess.run(cmd, check=True)