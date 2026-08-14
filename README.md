
# 🏏 Cricket AI Detector

An AI-powered cricket video object detection application that uses a custom-trained **YOLOv5 model** to detect important objects and player roles in cricket match footage.

The application is built using **Python, Ultralytics YOLO, OpenCV, and Streamlit**. Users can upload a cricket video, run the trained YOLO model, visualize detected objects with bounding boxes and confidence scores, view prediction statistics, and download the processed video.

---

## 📌 Project Overview

This project was developed as an **AI Application-Side project** with the objective of applying a custom-trained computer vision model to real-world cricket video footage.

The system processes cricket videos frame by frame and detects six predefined cricket-related classes:

1. 🏏 **Batsman**
2. 🎯 **Bowler**
3. 🧤 **Wicket Keeper**
4. 👨‍⚖️ **Umpire**
5. 🏃 **Fielder**
6. 🏐 **Ball**

The detected objects are displayed using bounding boxes, class labels, and confidence scores.

---

## 🎯 Objectives

The main objectives of this project are:

- Apply object detection to real-world cricket footage.
- Detect cricket players and the cricket ball.
- Identify different cricket player roles.
- Process video frames using computer vision.
- Create and prepare a custom object detection dataset.
- Train a custom YOLO object detection model.
- Test the trained model on unseen cricket footage.
- Build a user-facing AI application using Streamlit.
- Display detected objects with bounding boxes and labels.
- Display prediction statistics.
- Generate an annotated output video.
- Allow users to download the processed video.

---

## 🔄 Project Pipeline

The complete project follows this end-to-end computer vision pipeline:

```text
Cricket Videos from YouTube
           ↓
    Video Collection
           ↓
    Frame Extraction
           ↓
     Frame Selection
           ↓
    Manual Annotation
           ↓
  YOLO Dataset Creation
           ↓
    YOLOv5 Training
           ↓
   Trained YOLO Model
           ↓
 Streamlit Application
           ↓
      Test Video
           ↓
    YOLO Inference
           ↓
Bounding Boxes + Predictions
           ↓
  Prediction Statistics
           ↓
    Annotated Video

```

---

## 🖥️ Streamlit Application

The trained YOLO model is integrated into a Streamlit application to provide a simple, clean user interface for testing the model.

### Key Application Features

* 🎥 **Upload Videos:** Support for uploading local cricket match video clips.
* 🤖 **YOLO Inference:** Run custom-trained object detection models seamless across video frames.
* 🎯 **Adjustable Thresholds:** Interactive UI slider to modify confidence detection levels in real-time.
* 📦 **Visual Bounding Boxes:** Dynamic rendering of bounding boxes, class labels, and certainty scores.
* 📊 **Prediction Panel:** A dashboard alongside the output video displaying real-time aggregated detection counts.
* 🎬 **Annotated Video Output:** Generate and render fully annotated video clips directly in browser.
* ⬇️ **Export & Download:** Option to save and download the processed output video locally.

> **Note on Prediction Panel:** The panel displays detected classes and their corresponding frame counts. Exact numbers vary based on player visibility, camera angles, and ball movements per frame.

---

## 🛠️ Technologies Used

| Category | Technology / Framework |
| --- | --- |
| **Programming Language** | Python |
| **Object Detection** | Ultralytics YOLO / Custom YOLOv5 |
| **Computer Vision** | OpenCV |
| **Application Development** | Streamlit |
| **Development Environment** | Visual Studio Code |
| **Version Control** | Git & GitHub |

---

## 📂 Project Structure

```text
Cricket_AI_Project_YOLO/
│
├── app.py
│
├── src/
│   ├── __init__.py
│   ├── model.py
│   └── video_processor.py
│
├── scripts/
│   ├── extract_frames.py
│   └── select_frames.py
│
├── models/
│   └── README.md
│
├── screenshots/
│   ├── streamlit_home.png
│   ├── detection_result.png
│   └── prediction_panel.png
│
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE

```

---

## 🎮 How to Use

1. Launch the Streamlit application.
2. Upload a cricket video (`.mp4`, `.avi`, or `.mov`).
3. Select the desired confidence threshold using the sidebar slider.
4. Click **Analyze Video** to begin processing.
5. Wait while the model processes frames and applies bounding boxes.
6. View the annotated output video and examine the prediction statistics panel.
7. Click **Download Video** to save the annotated output locally.

---

## 🧩 Challenges

Some key computer vision challenges addressed in this project include:

* **Data Sourcing:** Filtering and harvesting high-quality cricket footage under varying conditions.
* **Frame Selection:** Isolating key active frames from long broadcast videos.
* **Role Similarity:** Disambiguating visually similar player roles (e.g., distinguishing fielders from bowlers/batsmen).
* **Small Object Detection:** Consistently detecting the small, fast-moving cricket ball across dynamic scenes.
* **Camera Dynamics:** Handling broad shifts in broadcast camera angles, zoom levels, and frame rates.
* **Occlusion Management:** Maintaining bounding box precision when players partially overlap.
* **Processing Efficiency:** Processing frame-by-frame inference while maintaining low latency.

---

## 🔮 Future Improvements

Future extensions planned for this system include:

* 👤 **Multi-Object Tracking:** Assigning persistent IDs to players across frames (e.g., DeepSORT / ByteTrack).
* 🏐 **Ball Trajectory Tracking:** Mapping and visualizing 3D flight trajectories of ball movement.
* 🏏 **Automated Action Recognition:** Detecting shots (e.g., cover drive, pull shot) and delivery types automatically.
* 📊 **Advanced Analytics:** Heatmaps for fielders, running speed estimations, and automated highlights generation.
* ⚡ **Real-Time Pipeline Optimization:** Quantizing model weights for live stream real-time execution.
* ☁️ **Cloud Deployment:** Packaging and hosting the app via cloud instances (e.g., Streamlit Community Cloud, AWS).

---

## 🎓 Learning Outcomes

Through building this end-to-end pipeline, key experience was gained in:

* Designing custom object detection workflows with **YOLO & OpenCV**.
* Formatting datasets, annotating custom bounding boxes, and managing data distributions.
* Training, validating, and fine-tuning neural networks for computer vision.
* Developing interactive, production-ready web interfaces with **Streamlit**.
* Structuring clean Python codebases and utilizing **Git/GitHub** for version management.

---

## ⚠️ Dataset and Media Disclaimer

The cricket videos used to construct the dataset were sourced from publicly available content on YouTube.

* The original source videos and extracted raw datasets are **not included** in this public repository.
* This project was created strictly for **educational and research purposes**.
* Users must ensure they have appropriate rights, permissions, and fair-use justifications when acquiring or distributing third-party video content.

---

## 👨‍💻 Author

**Azam Fida**

*AI / Computer Vision Learner*

---

## ⭐ Acknowledgements

* [OpenCV](https://opencv.org/)
* [Streamlit](https://streamlit.io/)
* [YouTube](https://www.youtube.com/) — *Source material for video-based dataset research*

```

```
