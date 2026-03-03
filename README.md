Heritage Africa Toolkit 🌍
Overview

The Heritage Africa Toolkit is a Python-based, AI-driven video content pipeline that transforms raw cinematic footage into brand-consistent highlight reels. It leverages OpenAI’s CLIP (ViT-B/32) and FFmpeg 8.0.1 to autonomously identify and compile the top “Golden Moments” based on brand DNA.

The system consists of multiple independent modules that handle:

AI Analysis – Frame-by-frame semantic scoring against brand keywords.

Video Processing – Automatic trimming and stitching of top moments.

Cloud Upload – Uploads final highlights to Cloudinary.

Objectives

Automatically detect cinematic highlights from raw video footage.

Score each segment based on brand-specific semantic and visual criteria.

Generate a 15-second Master Highlight Reel for social media distribution.

Maintain modular, extensible architecture for multiple brand profiles.

Securely manage API keys and temporary files.

Architecture
Heritage-Africa-Toolkit/
├── app.py                 # Core Flask application and orchestration
├── ai_engine.py           # AI analysis and scoring module
├── config.py              # Brand DNA and configuration hub
├── init_cloudinary.py     # Cloudinary initialization and credential verification
├── tasks.py               # Background task management
├── test_upload.py         # Upload pipeline testing
├── processor/             # Modular processing sub-system
│   ├── scoring.py         # Confidence score normalization
│   ├── assembly.py        # FFmpeg segment stitching and editing
│   ├── video.py           # Metadata extraction utilities
│   └── upload.py          # Cloudinary SDK wrapper
├── requirements.txt
├── .gitignore
└── README.md

Module Responsibilities:

app.py – Handles Flask server, file ingestion, and module orchestration.

ai_engine.py – Performs semantic scoring of each video frame using CLIP.

config.py – Stores brand-specific search biases, color profiles, and output formats.

init_cloudinary.py – Ensures Cloudinary credentials are valid before uploads.

tasks.py / test_upload.py – Background task management and upload testing.

processor/ – Modular tools for scoring, FFmpeg assembly, metadata extraction, and uploads.

Environment Configuration

Create a .env file in the project root:

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret

Important: Do not commit .env to source control.

System Requirements:

Python 3.14+

FFmpeg 8.0.1 in system PATH

PyTorch (CUDA recommended for faster AI inference)

Installation & Setup
git clone https://github.com/RAMBIM003/heritage-africa-toolkit.git
cd heritage-africa-toolkit
python -m venv venv
source venv/Scripts/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
Running the Modules

Each script runs independently:

Module	File	Command	Notes
Core App	app.py	python app.py	Runs Flask server, web dashboard
AI Engine	ai_engine.py	Imported by app	Performs scoring; not standalone
Cloud Init	init_cloudinary.py	python init_cloudinary.py	Validates Cloudinary credentials
Background Tasks	tasks.py	python tasks.py	Optional automation
Upload Testing	test_upload.py	python test_upload.py	Test Cloudinary upload pipeline
Pipeline Endpoints

The toolkit exposes internal Flask routes for automated processing:

Pipeline Step	Endpoint	Description
Upload & Ingest	POST /upload	Upload raw footage via dashboard
AI Scoring	POST /ai/score	Assign brand-match scores per frame
Segment Trimming	Internal (FFmpeg via assembly.py)	Cuts top cinematic segments
Master Highlight Stitch	Internal (assembly.py)	Concatenates top segments into 15s reel
Cloud Upload	POST /cloud/upload	Pushes final reel to brand-specific Cloudinary folder
Security Considerations

All credentials are stored in environment variables.

Temporary upload directories (temp_uploads/) are excluded via .gitignore.

AI logic, file I/O, and web routing are separated to ensure modularity and maintainability.




