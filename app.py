import cloudinary
import cloudinary.uploader
from flask import Flask, render_template, request, redirect, flash
from pathlib import Path
import os


from ai_engine import VideoProcessor 

try:
    from config import BRAND_PRESETS, OUTPUT_FORMATS
except ImportError:
    BRAND_PRESETS = {}
    OUTPUT_FORMATS = {}

app = Flask(__name__)
app.secret_key = "heritage_africa_secret_key"


TEMP_DIR = Path("temp_uploads")
TEMP_DIR.mkdir(exist_ok=True)

cloudinary.config(
    cloud_name="dtpu2uiu7",
    api_key="377515995947149",
    api_secret="m79yJMZJY4UKV89zsuGSZA9wyF0",
    secure=True
)

@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        brand = request.form.get("brand") 
        file = request.files.get("video_file")
        
        if not brand or not file:
            flash("Error: Please select a brand and a video file.")
            return redirect("/")

        
        local_path = TEMP_DIR / file.filename
        file.save(local_path)
        
        try:
            
            print(f"🧠 Initializing AI Engine for brand: {brand}...")
            engine = VideoProcessor(brand)
            
           
            processed_path = engine.process(str(local_path))
            
            
            cloudinary_folder = f"{brand}/video/highlights"
            print(f"🚀 Starting upload for {file.filename} to {cloudinary_folder}...")
            
            upload_result = cloudinary.uploader.upload(
                processed_path,
                resource_type="video",
                folder=cloudinary_folder,
                public_id=Path(file.filename).stem,
                overwrite=True
            )
            
            video_url = upload_result.get("secure_url")
            flash(f" Success! AI-Processed video uploaded to {brand}.")
            print(f" Upload Complete: {video_url}")
            
        except Exception as e:
            print(f" Processing/Upload Error: {str(e)}")
            flash(f"Error: {str(e)}")
        
        finally:
           
            if local_path.exists():
                os.remove(local_path)
            
        return redirect("/")
            
    return render_template("upload.html", brands=BRAND_PRESETS, output_formats=OUTPUT_FORMATS)

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  HERITAGE AFRICA TOOLKIT IS RUNNING (AI ENABLED)")
    print("  Click here: http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(host="127.0.0.1", port=5000, debug=True)