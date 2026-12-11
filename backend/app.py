import os
from flask import Flask
from flask_cors import CORS

from backend.routes.mri_routes import mri_bp
from backend.routes.prediction_routes import prediction_bp  # FIXED NAME

os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})

# Register both routes
app.register_blueprint(prediction_bp)   # FIXED
app.register_blueprint(mri_bp)

@app.route("/")
def home():
    return {"message": "Stroke AI Backend Running"}

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)