# YOLO-Based Pothole Detection System

This project implements an AI-based pothole detection system using YOLOv8 and computer vision techniques. The system detects potholes in road images and stores detection results in a database for monitoring and future reporting.

## Features
- Detect potholes from road images using a trained YOLOv8 model
- Streamlit interface for uploading and analyzing images
- Stores detected pothole data in a SQLite database
- Includes training notebook for model development
- Lightweight and easy to run locally

## Tech Stack
- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Streamlit
- SQLite
- Jupyter Notebook

## Project Structure

```
pothole-detection
│
├── app.py
├── database.py
├── test.py
├── requirements.txt
├── training_notebook.ipynb
├── best.pt
├── yolov8n.pt
└── .gitignore
```

## Installation

Clone the repository

```
git clone https://github.com/Abhishek9728-prog/pothole-detection.git
cd pothole-detection
```

Create and activate virtual environment

```
python -m venv venv
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

## Run the Application

```
streamlit run app.py
```

After running the command, open the browser link shown in the terminal.

## How It Works

1. User uploads a road image.
2. The YOLOv8 model processes the image.
3. Detected potholes are highlighted with bounding boxes.
4. Detection results are stored in a SQLite database.

## Future Improvements

- Real-time pothole detection using video streams
- GPS integration for pothole location mapping
- Web platform for automated municipal complaint reporting
- Mobile application for crowdsourced road monitoring

## Author

Abhishek Goyal  
GitHub: https://github.com/Abhishek9728-prog
