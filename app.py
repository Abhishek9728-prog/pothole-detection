import streamlit as st
from ultralytics import YOLO
from PIL import Image, ImageDraw
import numpy as np
import sqlite3
import random


st.set_page_config(page_title="Pothole Detector", layout="centered")

st.title("Road Pothole Detection System")
st.caption("Upload a road image to detect potholes, assess severity and file a complaint")

@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

def init_db():
    conn = sqlite3.connect("potholes.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        ticket_id TEXT PRIMARY KEY,
        location TEXT,
        severity TEXT,
        potholes INTEGER,
        status TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def file_complaint(location, severity, count):
    ticket_id = "CHD-" + str(random.randint(1000,9999))

    conn = sqlite3.connect("potholes.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO complaints (ticket_id, location, severity, potholes, status)
    VALUES (?, ?, ?, ?, ?)
    """, (ticket_id, location, severity, count, "Pending"))

    conn.commit()
    conn.close()

    return ticket_id


init_db()

def get_severity(mask_area, image_area, confidence):

    size_ratio = mask_area / image_area
    score = (confidence * 0.5) + (size_ratio * 0.5)

    if score > 0.6:
        return "HIGH", "#e74c3c"

    elif score > 0.35:
        return "MEDIUM", "#f39c12"

    else:
        return "LOW", "#2ecc71"

uploaded = st.file_uploader(
    "Upload a road image",
    type=["jpg","jpeg","png"]
)

if uploaded:

    image = Image.open(uploaded).convert("RGB")
    img_array = np.array(image)

    image_area = image.width * image.height

    with st.spinner("Detecting potholes..."):
        results = model(img_array)[0]

    if len(results.boxes) == 0:

        st.success("No potholes detected.")
        st.image(image, use_container_width=True)

    else:

        draw = ImageDraw.Draw(image)

        severities = []
        confidences = []

        for i, box in enumerate(results.boxes):

            conf = float(box.conf[0])
            coords = box.xyxy[0].tolist()

            if results.masks is not None:
                mask = results.masks.data[i].cpu().numpy()
                mask_area = float(mask.sum())

            else:
                mask_area = (coords[2]-coords[0]) * (coords[3]-coords[1])

            severity, color = get_severity(
                mask_area,
                image_area,
                conf
            )

            severities.append(severity)
            confidences.append(conf)

            draw.rectangle(coords, outline=color, width=3)

            draw.text(
                (coords[0]+4, coords[1]+4),
                f"{severity} {conf:.0%}",
                fill=color
            )

        st.image(image, use_container_width=True)


        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Potholes found",
            len(results.boxes)
        )

        col2.metric(
            "Worst severity",
            max(severities, key=lambda x: ["LOW","MEDIUM","HIGH"].index(x))
        )

        col3.metric(
            "Avg confidence",
            f"{np.mean(confidences):.0%}"
        )

        st.divider()



        st.subheader("File a Complaint")

        location = st.text_input(
            "Enter road location",
            placeholder="e.g. Sector 17, Chandigarh"
        )

        worst = max(
            severities,
            key=lambda x: ["LOW","MEDIUM","HIGH"].index(x)
        )


        if worst in ["MEDIUM","HIGH"] and location:

            if st.button("Submit Complaint"):

                with st.spinner("Filing complaint..."):

                    ticket_id = file_complaint(
                        location,
                        worst,
                        len(results.boxes)
                    )

                st.success(f"Complaint filed successfully! Ticket ID: {ticket_id}")


        elif worst == "LOW":

            st.info("Severity is LOW — complaint not required.")

        elif not location:

            st.warning("Enter location to enable complaint filing.")