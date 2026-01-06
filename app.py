from flask import Flask, Response, render_template, jsonify
import cv2
import time
from datetime import datetime
from threading import Thread, Lock
from vision.human_detector import HumanDetector

app = Flask(__name__)

# ---------------- WINDOWS TEST MODE ----------------
detector = HumanDetector(confidence=0.65)  # Lower confidence for webcam

# ---------------- GLOBAL STATE ----------------
state_lock = Lock()
STATE = {
    "temperature": "--",
    "humidity": "--",
    "gas_level": "SIM",
    "motion": "SIM",
    "human_detected": False,
    "alert_active": False
}

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 15)

def gen_frames():
    while True:
        ok, frame = cap.read()
        if not ok:
            time.sleep(0.1)
            continue

        human, annotated, best = detector.detect(frame)

        with state_lock:
            STATE["human_detected"] = human
            alert = STATE["alert_active"]

        status = "ALERT" if alert else "SAFE"
        color = (0,0,255) if alert else (0,255,0)
        cv2.putText(annotated, f"STATUS: {status} (Windows Test)", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        cv2.putText(annotated, f"HUMAN: {human} CONF: {best:.2f}", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

        ret, buffer = cv2.imencode(".jpg", annotated)
        frame_bytes = buffer.tobytes()

        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/video_feed")
def video_feed():
    return Response(gen_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")

@app.route("/status")
def status():
    with state_lock:
        return jsonify(STATE)

if __name__ == "__main__":
    print("🚗 Vehicle Safety - Windows Camera Test")
    print("Open: http://localhost:5000")
    print("Stand in front of camera to test human detection")
    app.run(host="0.0.0.0", port=5000, debug=True)
