from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

# Load model
model = load_model("plant_model.h5")

# Class names
class_names = [
    "Pepper__bell___Bacterial_spot",
    "Pepper__bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato_Bacterial_spot",
    "Tomato_Early_blight",
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites",
    "Tomato_Target_Spot",
    "Tomato_Tomato_YellowLeafCurlVirus",
    "Tomato_Tomato_mosaic_virus",
    "Tomato_healthy"
]

# ✅ Home route
@app.route('/')
def home():
    return "Backend Working ✅"

# ✅ Predict route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Check file
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({"error": "Empty file"}), 400

        # 🔥 Read image using PIL
        img = Image.open(io.BytesIO(file.read()))
        img = img.resize((224,224))
        img = np.array(img) / 255.0

        # Ensure RGB
        if len(img.shape) == 2:
            img = np.stack((img,)*3, axis=-1)
        if img.shape[-1] == 4:
            img = img[:,:,:3]

        img = np.expand_dims(img, axis=0)

        # Prediction
        prediction = model.predict(img)
        index = int(np.argmax(prediction))
        confidence = float(np.max(prediction) * 100)

        # 🔥 Confidence filter
        if confidence < 70:
            return jsonify({
                "disease": "Not a plant / Unclear image ❌",
                "confidence": round(confidence, 2)
            })
            
            

        return jsonify({
            "disease": class_names[index],
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)