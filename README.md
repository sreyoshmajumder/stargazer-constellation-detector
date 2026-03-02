# StarGazer: Constellation Detector

A full‑stack web app that lets users upload a night‑sky image, detects the constellation pattern from the stars, and displays:
- The detected constellation name
- A short description
- A diagrammatic SVG stick‑figure representation

## Tech Stack
- **Frontend:** React + Vite + Tailwind CSS
- **Backend:** Flask + OpenCV + NumPy
- **Detection idea:** Detect bright star blobs → select brightest stars → match geometric signature (triangle angles) against templates → return best match + SVG diagram.

> Note: This project is a learning/demo implementation. Real sky recognition at scale typically needs a star catalog + astrometric solving or ML models.

---

## Project Structure

constellation-detector/
├─ backend/
│ ├─ app.py
│ ├─ utils.py
│ ├─ constellation_data.py
│ └─ requirements.txt
└─ frontend/
├─ index.html
├─ package.json
├─ vite.config.js
├─ tailwind.config.js
├─ postcss.config.js
└─ src/
├─ main.jsx
├─ App.jsx
├─ index.css
└─ components/
├─ Upload.jsx
└─ Result.jsx


---

## Setup & Run (Local)

### 1) Backend (Flask)
Open a terminal:

```bash
cd backend
python -m venv venv
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt
python app.py

Backend runs at:

    http://127.0.0.1:5000

API endpoint:

    POST /detect (multipart/form-data with image)

2) Frontend (React + Vite)

Open another terminal:
cd frontend
npm install
npm run dev

Frontend runs at:

    http://127.0.0.1:5173

How to Use

    Start backend + frontend.

    Open the frontend URL.

    Upload a starry night image.

    Click Detect.

    View the constellation name, description, and diagram.

Tips for better detection

    Use a high‑contrast image (dark sky, bright stars).

    Avoid heavy clouds, strong motion blur, or city light pollution.

    If detection fails, tweak thresholds in backend/utils.py (blob/threshold settings).

Add More Constellations

Constellation descriptions, templates, and diagrams live in:

    backend/constellation_data.py

You can extend:

    templates (triangle-angle signatures)

    descriptions

    diagrams (SVG)

Future Improvements

    Use a real star catalog + astrometric solving for robust recognition

    Use more than 3 stars (graph matching / hashing)

    Add constellation boundary overlays and star-name labels

    Deploy (Render/Fly.io for backend, Vercel/Netlify for frontend)


***

## Push to GitHub (quick commands)
From the project root (where `frontend/` and `backend/` folders exist):

```bash
git init
git add .
git commit -m "Initial commit: StarGazer constellation detector"
git branch -M main
git remote add origin https://github.com/<your-username>/stargazer-constellation-detector.git
git push -u origin main
