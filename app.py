import gradio as gr
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load the trained model
model = load_model("disaster_cnn_model.h5")

# Class labels (same order as training)
class_labels = ["cyclone", "earthquake", "flood", "wildfire"]

# Prediction function
def predict_disaster(img):
    # Resize image to match model input
    img = image.smart_resize(img, (224, 224))  # use same size as training
    img_array = np.expand_dims(img, axis=0) / 255.0
    
    # Model prediction
    predictions = model.predict(img_array)
    predicted_class = class_labels[np.argmax(predictions)]
    confidence = float(np.max(predictions))
    
    return {predicted_class: confidence}

# Create Gradio Interface
demo = gr.Interface(
    fn=predict_disaster,
    inputs=gr.Image(type="numpy", label="Upload Disaster Image"),
    outputs=gr.Label(num_top_classes=4, label="Prediction"),
    title="🌍 Disaster Image Classification",
    description="Upload an image of a disaster (cyclone, earthquake, flood, wildfire) and get prediction."
)

if __name__ == "__main__":
    demo.launch(share=True)

