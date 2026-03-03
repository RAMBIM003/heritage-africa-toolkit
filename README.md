Heritage Africa Toolkit 🌍

Autonomous AI-Driven Video Content Pipeline

Overview

The Heritage Africa Toolkit is an enterprise-grade, AI-driven media processing solution designed to bridge the gap between raw cinematic footage and brand-consistent social media assets. By leveraging OpenAI’s CLIP (ViT-B/32) and FFmpeg 8.0.1, the system autonomously identifies and extracts "Golden Moments" from raw video files based on Brand DNA, producing concise highlight reels optimized for distribution.

Key highlights:

AI-powered semantic analysis of video frames.

Brand-specific moment extraction and scoring.

Automated trimming, stitching, and cloud distribution.

Modular, extensible, and production-ready architecture.

Objectives

Autonomously identify cinematic moments aligned with brand identity.

Score video segments based on semantic and visual relevance.

Produce a 15-second Master Highlight Reel for social media.

Enable rapid reconfiguration for different brands without altering core code.

Ensure secure and efficient cloud-based distribution via Cloudinary.

Project Architecture
Heritage-Africa-Toolkit/
├── app.py                 # Core Flask application and orchestration
├── ai_engine.py           # Neural network analysis and scoring
├── config.py              # Brand DNA and configuration hub
├── init_cloudinary.py     # Cloudinary initialization and credential verification
├── tasks.py               # Background task management
├── test_upload.py         # Upload pipeline testing utilities
├── processor/             # Modular processing sub-system
│   ├── scoring.py         # Confidence score normalization
│   ├── assembly.py        # FFmpeg segment stitching and editing
│   ├── video.py           # Video metadata extraction utilities
│   └── upload.py          # Cloudinary SDK wrapper and chunked uploads
├── requirements.txt
├── .gitignore
└── README.md

Module Responsibilities:

Module	Role
app.py	Central Flask server; routes uploads; coordinates AI Engine & Cloudinary interaction.
ai_engine.py	Loads CLIP model; performs frame-by-frame semantic scoring; selects top moments.
config.py	Defines Brand DNA, search biases, color profiles, and output formats.
init_cloudinary.py	Verifies API credentials; ensures cloud environment readiness.
tasks.py	Manages background processing tasks.
test_upload.py	Automates testing of the upload pipeline.
processor/	Modular “Surgical Tools” for trimming, stitching, scoring, and uploading.
The AI & Auto-Trim Pipeline

Ingestion: Raw footage is uploaded via the Flask dashboard (app.py).

Inference: ai_engine.py analyzes every frame, assigning a Brand Match Score based on semantic alignment with brand keywords (e.g., "Safari," "Golden Hour").

Surgical Trimming: Top 3 cinematic segments are identified, ensuring a 5-second buffer between clips.

Master Stitching: assembly.py uses FFmpeg to cut and join segments into a 15-second Master Highlight Reel.

Cloud Distribution: upload.py pushes the final highlight to a brand-specific Cloudinary folder.

Environment Configuration

Dependencies:

Python 3.14+

PyTorch (CUDA recommended for faster inference)

FFmpeg 8.0.1 (must be in system PATH)

Environment Variables:

Rename .env.example to .env and include your Cloudinary credentials:

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret

Security:

.gitignore excludes .env, __pycache__/, and temp_uploads/.

.

Installation & Setup
git clone https://github.com/RAMBIM003/heritage-africa-toolkit.git
cd heritage-africa-toolkit
python -m venv venv
source venv/Scripts/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

Run the Toolkit:

python app.py

Upload videos via the Flask web dashboard and watch the AI pipeline generate highlight reels.

Testing

Use test_upload.py for automated upload pipeline tests.

Monitor logs for AI scoring, trimming, and Cloudinary uploads.

Verify output in the brand-specific Cloudinary folder.

Optional: Use Postman or curl to verify endpoint functionality.



Separation of AI inference, file I/O, and web routing ensures modular, maintainable code.

Designed for enterprise-grade media processing while minimizing local storage overhead.
