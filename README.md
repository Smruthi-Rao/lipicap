## Real-time Multilingual Closed Captioning (Accessible, Deaf-friendly)

### Overview
An end-to-end system that converts live speech into real-time captions, simplifies them for Deaf/low-literacy comprehension, and outputs in multiple Indian languages. The default setup runs fully locally using the browser’s speech recognition for low-latency capture and a FastAPI server for simplification, translation, and multi-client caption distribution.

### Features
- Real-time captions with interim and final updates
- Deaf-friendly simplification (shorter sentences, simpler vocabulary)
- Multilingual output (major Indian languages selectable)
- Browser-based STT by default for low-latency prototyping
- Backend-ready pipeline with pluggable STT providers (mock, Whisper local, Azure) to support offline/enterprise setups
- Accessibility options (text size, high contrast, language selection)

### Architecture
- Frontend (static): Microphone capture via Web Speech API, sends interim/final transcripts to backend over WebSocket; renders simplified/translated captions.
- Backend (FastAPI): Receives transcripts, applies simplification and translation, returns formatted caption messages to clients in real-time.
- Providers (pluggable): STT and translation layers designed for swapping implementations.

### Tech Stack
- Backend: FastAPI, Uvicorn, Pydantic
- NLP: Basic rules-based simplifier, optional external translation (graceful fallback)
- Frontend: Plain HTML/CSS/JS, Web Speech API, WebSocket

### Quick Start
Prerequisites: Python 3.10+, Node not required.

1) Create and activate a virtual environment
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: . .venv/Scripts/Activate.ps1
```

2) Install backend requirements
```bash
pip install -r backend/requirements.txt
```

3) Configure environment
```bash
copy backend/.env.example backend/.env  # Windows
# Update values if you plan to use Azure/Whisper providers later
```

4) Run backend
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

5) Serve frontend (simple static server)
```bash
cd frontend
python -m http.server 5173
```

6) Open the app
Visit `http://localhost:5173` in a Chromium-based browser (for Web Speech API support). Click “Start Captions”, grant mic permission, choose target language and simplification settings.

### Notes on STT Providers
- Default: Browser-based Web Speech API (very low-latency, no server load). Not all browsers support it; Chrome recommended.
- Server STT (optional): Implementations stubbed for Whisper local and Azure. Enable later by switching the mode and providing keys/models.

### Directory Structure
```
backend/
  main.py
  captions_pipeline.py
  requirements.txt
  .env.example
  nlp/
    simplifier.py
    translator.py
  stt/
    base.py
    mock.py
    whisper_local.py
    azure.py
  utils/
    language_codes.py
frontend/
  index.html
  app.js
  styles.css
```

### Accessibility Considerations
- High-contrast theme toggle
- Adjustable caption font size
- Simple language mode to reduce cognitive load

### Roadmap
- Add diarization/speaker labels
- Add on-device/offline STT with Whisper small/int8
- Add robust translation backends with fallback chain
- Add session/room broadcasting for classrooms and live events

### License
MIT


