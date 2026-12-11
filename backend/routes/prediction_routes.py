from flask import Blueprint, request, jsonify
from backend.services.prediction_service import predict_stroke

prediction_bp = Blueprint("prediction", __name__)

@prediction_bp.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data:
         return jsonify({"error": "No input data"}), 400

    result = predict_stroke(data)

    return jsonify(result)