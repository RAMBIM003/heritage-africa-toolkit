import cloudinary
import cloudinary.uploader


cloudinary.config(
    cloud_name="dtpu2uiu7",
    api_key="377515995947149",
    api_secret="m79yJMZJY4UKV89zsuGSZA9wyF0",
    secure=True
)


brands = [
    "majestic-africa", 
    "motherland-discovery", 
    "cape-town-lifestyle", 
    "social-media"
]

print(" Starting Heritage Africa Folder Initialization...")

for brand in brands:
   
    folder_path = f"{brand}/video/highlights"
    
   
    try:
        cloudinary.uploader.upload(
            "https://upload.wikimedia.org/wikipedia/commons/c/ca/1x1.png",
            public_id="folder_init_marker",
            folder=folder_path,
            overwrite=True
        )
        print(f" Created: {folder_path}")
    except Exception as e:
        print(f" Failed for {brand}: {e}")

print("\n All set! Refresh your Cloudinary Assets tab now.")