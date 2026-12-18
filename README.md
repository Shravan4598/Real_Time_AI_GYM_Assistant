<div align="center">

# 🏋️ AI Gym Trainer

**A real-time, webcam-based fitness assistant that tracks your body, counts your reps, corrects your form, and coaches you with voice and LLM-generated feedback.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Pose%20Landmarker-0097A7?logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![WebRTC](https://img.shields.io/badge/Streamlit--WebRTC-Live%20Video-333333)
![gTTS](https://img.shields.io/badge/gTTS-Voice%20Feedback-4285F4?logo=google&logoColor=white)

</div>

---

## 📖 Introduction

Working out without a trainer makes it hard to know whether your form is correct or whether you are really hitting your reps. **AI Gym Trainer** brings that feedback to your browser. It uses your webcam, estimates your body pose in real time, applies rule-based logic to recognise each exercise, counts repetitions, flags form mistakes, and speaks coaching cues back to you.

## 🔎 Project Overview

The application combines three ideas:

| Concept | Role in the project |
|---|---|
| **Computer Vision → Body Tracking** | MediaPipe Pose Landmarker extracts body landmarks from every webcam frame. |
| **Rule-Based AI → Exercise Detection** | Per-exercise detector classes interpret landmark geometry to count reps and judge form. |
| **Real-Time Processing + Voice + LLM Coaching** | Frames are processed live; feedback is shown on screen, spoken with text-to-speech, and enriched by an LLM. |

## ✨ Key Features

- 🎥 Live webcam streaming in the browser via Streamlit WebRTC
- 🦴 Real-time pose estimation and body landmark tracking (MediaPipe)
- 🏃 Exercise detectors for **squats, push-ups, bicep curls, lunges and shoulder press**
- 🔢 Automatic repetition counting
- ✅ Form-correction feedback overlaid on the video
- 🔊 Voice feedback generated with text-to-speech (gTTS)
- 🤖 LLM-generated coaching feedback
- 🔐 Login wall for user accounts
- 🗃️ Workout history, metrics and goal progress stored in SQLite

> **Verification status.** This README was written from the repository's folder structure and architecture diagrams. Items in the table below map each feature to the file that implements it, so you can confirm them quickly.

| Feature | Implemented in |
|---|---|
| Video processing / frame pipeline | `Main_App/services/vision/exercise_video_processor.py` |
| Shared exercise logic | `Main_App/core/base_exercise.py` |
| Squat / Push-up / Bicep curl / Lunge / Shoulder press | `Main_App/detectors/` |
| Pose model | `Main_App/ml_models/pose_landmarker_full.task` |
| Metrics and goal progress | `Main_App/services/tracking/metrics.py` |
| Database operations | `Main_App/services/persistence/exercise_repository.py` |
| Authentication | `Main_App/services/auth/login_wall.py` |
| LLM coaching | `Main_App/services/coaching/llm.py` |
| Text-to-speech | `Main_App/services/coaching/tts.py` |
| Voice orchestration | `Main_App/services/coaching/voice_pipeline.py` |
| Workout configuration | `Main_App/services/config/workout_config.py` |
| Session state defaults | `Main_App/services/state/session_defaults.py` |

---

## 🧩 Two Main Features

The application is built around two distinct pipelines.

### Feature 1: Video Feature

The core real-time pipeline: webcam in, annotated frame out, metrics and database updated.

```mermaid
flowchart LR
    A["Video Input - Streamlit WebRTC"] --> B["Video Processor Class"]
    B --> C["Detector Class - MediaPipe Model"]
    C --> D["Frame Output"]
    D --> E["Frame Update"]
    D --> F["Metrics Update - Goal Progress - DB Operations"]
```

| Stage | What happens |
|---|---|
| **Video Input – Streamlit WebRTC** | Captures live webcam video in the browser and streams frames to the backend. |
| **Video Processor Class** | Receives each incoming frame and manages the frame-processing workflow. |
| **Detector Class / MediaPipe Model** | Runs pose detection, extracts body landmarks and coordinates, and supplies the data needed for exercise tracking. |
| **Frame Output** | Produces the annotated frame with the pose overlay and visual feedback. |
| **Frame Update** | Pushes the processed frame back to the application interface. |
| **Metrics Update / Goal Progress / DB Operations** | Updates rep counts and workout metrics, tracks goal progress, and persists data to the database. |

### Feature 2: Video Feedback Feature

This extends the video pipeline with a **UI reflection** step: the updated frame loops back to the video component, and the metrics are reflected in the interface.

```mermaid
flowchart LR
    A["Video Input - Streamlit WebRTC"] --> B["Video Processor Class"]
    B --> C["Detector Class - MediaPipe Model"]
    C --> D["Frame Output"]
    D --> E["Frame Update"]
    D --> F["Metrics Update - Goal Progress - DB Operations"]
    E --> A
    F --> G["Reflects to UI"]
```

| Stage | What happens |
|---|---|
| **Frame Update → Video Input** | The processed, annotated frame is returned to the live video component, so the user sees themselves with the overlay in real time. |
| **Metrics Update → Reflects to UI** | Rep counts, goal progress and feedback produced by the pipeline are surfaced in the Streamlit interface alongside the video. |

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    CAM["Webcam"] --> RTC["Streamlit WebRTC"]
    RTC --> VP["Exercise Video Processor"]
    VP --> MP["MediaPipe Pose Landmarker"]
    MP --> DET["Exercise Detectors - rule based"]
    BASE["BaseExercise"] --> DET
    DET --> VP
    VP --> UI["Streamlit UI"]
    VP --> MET["Metrics Tracking"]
    MET --> REPO["Exercise Repository"]
    REPO --> DB["SQLite database"]
    MET --> LLM["LLM Coaching"]
    LLM --> TTS["TTS Voice Pipeline"]
    TTS --> UI
    AUTH["Login Wall"] --> UI
```

### How the pieces fit together

1. **Computer vision (body tracking).** MediaPipe's pose landmarker (`pose_landmarker_full.task`) returns body landmarks for each frame.
2. **Rule-based AI (exercise detection).** Each exercise has its own detector in `detectors/`, built on the shared `core/base_exercise.py`. Detectors interpret landmark positions to count reps and evaluate form.
3. **Real-time processing.** The video processor runs this on every incoming WebRTC frame and returns an annotated frame immediately.
4. **Voice + LLM coaching.** Metrics and form feedback feed the coaching services: `llm.py` generates coaching text, `tts.py` converts speech, and `voice_pipeline.py` coordinates the two.
5. **Persistence.** Workout data is saved through `exercise_repository.py` to the SQLite database.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **Streamlit** | Web application UI |
| **Streamlit WebRTC** | Real-time camera streaming |
| **MediaPipe** | Pose detection and body landmark tracking |
| **OpenCV** | Image and video frame processing |
| **SQLite** | User and workout data storage (`data.db`) |
| **gTTS** | Text-to-speech voice feedback |
| **LLM API** | AI-generated coaching feedback |
| **HTML / CSS** | Landing page (`LandingPage/`) and Streamlit styling (`static/style.css`) |

---

## ⚙️ How It Works

1. The user logs in through the login wall.
2. The user picks an exercise and starts the camera stream.
3. Every frame travels through WebRTC to the video processor.
4. The processor passes the frame to MediaPipe, which returns body landmarks.
5. The active exercise detector evaluates the landmarks, updates the rep counter and checks form.
6. The processor draws the overlay and returns the annotated frame to the UI.
7. Metrics and goal progress are updated and stored in the database.
8. Feedback is converted to coaching text (LLM) and speech (TTS).

## 🔄 Project Workflow

```mermaid
flowchart TD
    S["Start"] --> L["Log in"]
    L --> E["Select exercise"]
    E --> C["Start webcam stream"]
    C --> P["Pose tracking on live frames"]
    P --> R["Rep counting and form checks"]
    R --> V["Annotated video and live metrics in UI"]
    R --> A["Voice and LLM coaching feedback"]
    V --> D["Save workout data to SQLite"]
    A --> D
    D --> H["Review history and goal progress"]
    H --> X["End"]
```

---

## 📁 Project Folder Structure

```
AI-Gym-Trainer/
├── LandingPage/                      # Static landing page
│   ├── fonts/Averta.woff2
│   ├── IMGs_add_your_own/
│   ├── videos_add_your_own/
│   ├── index.html
│   └── style.css
├── Main_App/                         # Streamlit application
│   ├── core/
│   │   └── base_exercise.py          # Shared base for exercise detectors
│   ├── detectors/
│   │   ├── biceps_curl.py
│   │   ├── lunges.py
│   │   ├── pushup.py
│   │   ├── shoulder_press.py
│   │   └── squat.py
│   ├── ml_models/
│   │   └── pose_landmarker_full.task # MediaPipe pose model
│   ├── pages/
│   ├── services/
│   │   ├── auth/login_wall.py
│   │   ├── coaching/                 # llm.py, tts.py, voice_pipeline.py
│   │   ├── config/workout_config.py
│   │   ├── persistence/exercise_repository.py
│   │   ├── state/session_defaults.py
│   │   ├── tracking/metrics.py
│   │   ├── ui/style_loader.py
│   │   └── vision/exercise_video_processor.py
│   ├── static/                       # style.css, AdobeClean.otf
│   ├── data.db                       # SQLite database
│   ├── main.py                       # Application entry point
│   ├── packages.txt                  # System-level packages
│   └── requirements.txt              # Python dependencies
├── .gitignore
└── README.md
```

---

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or newer
- A working webcam
- A modern browser (Chrome or Edge recommended for WebRTC)

### 1. Clone the repository

```bash
git clone https://github.com/Shravan4598/AI-Gym-Trainer.git
cd AI-Gym-Trainer/Main_App
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> `packages.txt` lists system-level packages (typically used when deploying to Streamlit Community Cloud). On Linux you may need to install them with `apt`.

## 🔑 Environment Variables and API Configuration

The coaching feature calls an LLM API, so it needs an API key. **Never commit real keys to GitHub.**

Check `Main_App/services/coaching/llm.py` for the exact variable name and provider the app reads, then provide it using one of these methods.

**Option A – environment variable**

```bash
# macOS / Linux
export YOUR_LLM_API_KEY="your-api-key-here"

# Windows (PowerShell)
$env:YOUR_LLM_API_KEY="your-api-key-here"
```

**Option B – Streamlit secrets** (`Main_App/.streamlit/secrets.toml`)

```toml
YOUR_LLM_API_KEY = "your-api-key-here"
```

Replace `YOUR_LLM_API_KEY` with the actual name used in the code. Make sure `.env` and `secrets.toml` are listed in `.gitignore`.

## ▶️ How to Run the Application

From inside `Main_App/`:

```bash
streamlit run main.py
```

Then open the URL shown in the terminal (usually `http://localhost:8501`) and allow camera access.

To preview the landing page, open `LandingPage/index.html` in your browser.

---

## 📘 Application Usage Guide

1. **Log in** with your account.
2. **Choose an exercise** (squat, push-up, bicep curl, and others available in the app).
3. **Start the camera** and allow browser permission.
4. **Position yourself** so your full body (or the relevant limbs) is visible, with good lighting.
5. **Exercise** and watch the overlay, rep counter and feedback.
6. **Listen** to voice cues and read the coaching messages.
7. **Review** your workout history and goal progress afterwards.

## 🖼️ Screenshots / Demo

_Add your own screenshots or a demo GIF here, for example:_

```markdown
![Dashboard](docs/images/dashboard.png)
![Squat tracking](docs/images/squat.png)
```

## 🔮 Future Improvements

- Add more exercises and workout routines
- Improve form-feedback rules per exercise
- Richer progress analytics and charts
- Containerised deployment
- Automated tests for the detector logic

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

## 📄 License

No license file was found in the provided project structure. Add a `LICENSE` file (for example MIT) and update this section if you want to specify one.

---

<div align="center">

Built by [Shravan](https://github.com/Shravan4598) · Computer Vision · Real-Time AI · Fitness

</div>
