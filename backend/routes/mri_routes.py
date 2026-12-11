import os
import uuid
from flask import Blueprint, request, jsonify
from backend.services.mri_prediction_service import predict_mri

mri_bp = Blueprint('mri_bp', __name__)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}


@mri_bp.route('/predict-mri', methods=['POST'])
def predict_mri_api():

    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    ext = os.path.splitext(file.filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Invalid file type"}), 400

    filename = str(uuid.uuid4()) + ext
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    try:
        result = predict_mri(filepath)

        # optional cleanup
        os.remove(filepath)

        return jsonify(result)

    except Exception as e:
        print("MRI ERROR:", str(e))
        return jsonify({"error": str(e)}), 500