# type: ignore
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

MODEL_PATH = "ai_models/mri_analysis/saved_model/mri_stroke_model.h5"

# load model once
model = tf.keras.models.load_model(MODEL_PATH, compile=False)


def predict_mri(img_path):

    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0][0]

    if prediction > 0.5:
        result = "Stroke Detected"
    else:
        result = "No Stroke Detected"

    probability = float(prediction)

    # severity logic
    if probability > 0.75:
        severity = "High"
    elif probability > 0.50:
        severity = "Moderate"
    else:
        severity = "Low"

    return {
        "prediction": result,
        "probability": probability,
        "severity": severity
    }