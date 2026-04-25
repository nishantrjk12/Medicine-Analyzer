from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename

from services.ocr_service import extract_text
from services.text_cleaner import clean_text
from services.detector import extract_words
from services.rxnorm_api import get_rxnorm_data
from services.aggregator import get_complete_info

# Flask app config
app = Flask(__name__, template_folder="templates", static_folder="static")

# Upload folder setup
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        file = request.files.get("image")

        if not file or file.filename == "":
            return jsonify({"error": "No file uploaded"}), 400

        # ✅ Secure filename (important for deployment safety)
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)

        # ================= OCR =================
        text = extract_text(file_path)
        if not text:
            return jsonify({"error": "OCR failed"}), 500

        # ================= CLEAN =================
        cleaned = clean_text(text)

        # ================= DETECTION =================
        words = extract_words(cleaned)

        detected = []
        for word in words:
            rx = get_rxnorm_data(word)
            if rx and "name" in rx:
                detected.append(rx["name"])

        detected = list(set(detected))

        if not detected:
            return jsonify({"error": "Medicine not detected"}), 404

        # ================= DATA FETCH =================
        results = []
        for med in detected:
            data = get_complete_info(med)

            if data:
                results.append({
                    "name": med,
                    "uses": data.get("uses", "Not available"),
                    "side_effects": data.get("side_effects", "Not available"),
                    "warnings": data.get("warnings", "Not available")
                })

        if not results:
            return jsonify({"error": "No data found"}), 404

        # ================= RESPONSE =================
        return jsonify({
            "ocr_text": text,
            "medicines": results
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "error": "Server error",
            "details": str(e)   # helpful for debugging on Render
        }), 500


# ✅ Render-compatible run
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)