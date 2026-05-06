from flask import Flask, render_template, Response
import cv2
from ultralytics import YOLO
import time
import os

app = Flask(__name__)

# =========================
# LOAD YOLO MODEL
# =========================

model = YOLO("yolov8n.pt")

# =========================
# START WEBCAM
# =========================

camera = cv2.VideoCapture(0)

# =========================
# PREVIOUS FRAME
# =========================

previous_frame = None

# =========================
# CREATE ALERT FOLDER
# =========================

os.makedirs("static/alerts", exist_ok=True)

# =========================
# FRAME GENERATOR
# =========================

def generate_frames():

    global previous_frame

    while True:

        success, frame = camera.read()

        if not success:
            print("Camera not working")
            break

        # Resize frame
        frame = cv2.resize(frame, (900, 700))

        # =========================
        # YOLO DETECTION
        # =========================

        results = model(frame)

        people_count = 0

        intrusion = False

        for result in results:

            boxes = result.boxes

            for box in boxes:

                cls = int(box.cls[0])

                conf = float(box.conf[0])

                # PERSON CLASS
                if cls == 0 and conf > 0.5:

                    people_count += 1

                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # PERSON BOX
                    cv2.rectangle(frame,
                                  (x1, y1),
                                  (x2, y2),
                                  (0,255,0),
                                  2)

                    cv2.putText(frame,
                                "Person",
                                (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.7,
                                (0,255,0),
                                2)

                    # =========================
                    # INTRUSION DETECTION
                    # =========================

                    # Restricted zone example
                    if x1 < 250:

                        intrusion = True

                        cv2.putText(frame,
                                    "INTRUSION ALERT!",
                                    (20,120),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    1,
                                    (0,0,255),
                                    3)

        # =========================
        # PEOPLE COUNT
        # =========================

        cv2.putText(frame,
                    f"People Count: {people_count}",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,255),
                    2)

        # =========================
        # CROWD DETECTION
        # =========================

        if people_count >= 4:

            cv2.putText(frame,
                        "Crowd Detected!",
                        (20,80),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0,0,255),
                        3)

        # =========================
        # HUMAN PRESENCE ALERT
        # =========================

        if people_count > 0:

            cv2.putText(frame,
                        "Human Presence Detected",
                        (20,160),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255,255,0),
                        3)

        # =========================
        # ANOMALY DETECTION
        # =========================

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        gray = cv2.GaussianBlur(gray, (21,21), 0)

        if previous_frame is None:

            previous_frame = gray
            continue

        # Frame difference
        frame_diff = cv2.absdiff(previous_frame, gray)

        thresh = cv2.threshold(
            frame_diff,
            25,
            255,
            cv2.THRESH_BINARY
        )[1]

        thresh = cv2.dilate(thresh, None, iterations=2)

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        anomaly_detected = False

        for contour in contours:

            # Ignore small movements
            if cv2.contourArea(contour) < 5000:
                continue

            anomaly_detected = True

            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(frame,
                          (x,y),
                          (x+w,y+h),
                          (0,0,255),
                          2)

            cv2.putText(frame,
                        "Suspicious Activity",
                        (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0,0,255),
                        2)

        # =========================
        # SAVE ALERT IMAGE
        # =========================

        if anomaly_detected or intrusion:

            filename = f"static/alerts/alert_{time.time()}.jpg"

            cv2.imwrite(filename, frame)

        # Update previous frame
        previous_frame = gray

        # =========================
        # STREAM FRAME
        # =========================

        ret, buffer = cv2.imencode('.jpg', frame)

        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               frame +
               b'\r\n')

# =========================
# HOME ROUTE
# =========================

@app.route('/')
def index():

    return render_template('index.html')

# =========================
# VIDEO FEED ROUTE
# =========================

@app.route('/video_feed')
def video_feed():

    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=False)