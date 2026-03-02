import cv2
import numpy as np
import torch
import clip
import subprocess
import os
from PIL import Image
from pathlib import Path
from config import BRAND_PRESETS

class VideoProcessor:
    def __init__(self, brand_key):
        self.brand_key = brand_key
        self.config = BRAND_PRESETS[brand_key]
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)

    def process(self, video_path):
        print(f"🎬 AI Analysis Started: Scanning for '{self.config.name}' DNA...")
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS) or 24
        
        scores = []
        frame_count = 0
        search_terms = self.config.search_bias_terms 
        text_inputs = clip.tokenize(search_terms).to(self.device)

        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break
            
            if frame_count % int(fps) == 0:
                img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                img_input = self.preprocess(img).unsqueeze(0).to(self.device)
                with torch.no_grad():
                    logits, _ = self.model(img_input, text_inputs)
                    score = np.max(logits.softmax(dim=-1).cpu().numpy())
                    scores.append((frame_count / fps, score))
            frame_count += 1
        cap.release()

        scores.sort(key=lambda x: x[1], reverse=True)
        top_moments = []
        for time, score in scores:
            if not any(abs(time - existing) < 5 for existing in top_moments):
                top_moments.append(time)
            if len(top_moments) >= 3: break

        
        if top_moments:
            return self.create_master_highlight(video_path, top_moments)
        
        return video_path

    def create_master_highlight(self, input_path, moments):
        output_path = input_path.replace(".mp4", "_MASTER.mp4")
        print(f" FFmpeg: Stitching {len(moments)} highlights into a Master Reel...")
        
        filter_complex = "".join([f"[0:v]trim=start={m}:duration=3,setpts=PTS-STARTPTS[v{i}];" for i, m in enumerate(moments)])
        filter_complex += "".join([f"[v{i}]" for i in range(len(moments))]) + f"concat=n={len(moments)}:v=1:a=0[outv]"
        
        command = [
            'ffmpeg', '-y', '-i', input_path,
            '-filter_complex', filter_complex,
            '-map', '[outv]', '-c:v', 'libx264', '-preset', 'veryfast', output_path
        ]
        
        subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return output_path