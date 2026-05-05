from flask import Flask, request, jsonify
from flask_cors import CORS
from database.models import init_db, add_log, get_logs
from yolov8.detect import detect_objects
from ocr.plate_reader import read_plate
from caption.caption_generator import generate_caption
import datetime

app = Flask(__name__)
CORS(app)
init_db()

@app.route("/api/upload", methods=["POST"])
def upload_video():
    file = request.files['video']
    filepath = f"uploads/{file.filename}"
    file.save(filepath)
    return jsonify({"message": "Video received", "path": filepath})

@app.route("/api/detect", methods=["POST"])
def run_detection():
    filepath = request.json["path"]
    results = detect_objects(filepath)
    output = []
    for r in results:
        plate = read_plate(r['plate_region'])
        caption = generate_caption(r, plate)
        log = {
            "vehicle_type": r["type"],
            "helmet": r["helmet"],
            "plate": plate,
            "caption": caption,
            "timestamp": str(datetime.datetime.now())
        }
        add_log(log)
        output.append(log)
    return jsonify(output)

@app.route("/api/logs", methods=["GET"])
def fetch_logs():
    data = get_logs()
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
