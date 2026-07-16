import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load model
model = load_model("plant_model.h5")

# CLASS NAMES (IMPORTANT 🔥)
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

# Read image
img = cv2.imread("test.jpg")
img = cv2.resize(img, (224,224))
img = img / 255.0
img = np.reshape(img, (1,224,224,3))

# Predict
prediction = model.predict(img)

# Get index
index = np.argmax(prediction)

# Final result
print("Predicted Disease:", class_names[index])