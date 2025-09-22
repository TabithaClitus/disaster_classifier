🌍 Disaster Image Classification using CNN

This project is a Deep Learning-based image classifier that detects disasters from images. It classifies images into Cyclone, Earthquake, Flood, and Wildfire using a Convolutional Neural Network (CNN).

The model is deployed with Gradio for an easy-to-use web interface.

🖥️ Demo


👉 Disaster Classifier App - https://huggingface.co/spaces/tabithaclitus/disaster_classifier

📌 Features

🔥 Classifies images into 4 disaster categories:

Cyclone 🌪️

Earthquake 🌎

Flood 🌊

Wildfire 🔥

✅ Trained on a balanced dataset of disaster images.

🎨 Interactive Gradio UI for image upload and prediction.

🌐 Easy deployment on Hugging Face Spaces.

📂 Dataset

Source: Disaster Images Dataset - Kaggle

Dataset split:

Train: 1600 images (400 per class)

Validation: 400 images (100 per class)

Test: 400 images (100 per class)

🏗️ Model

Architecture: Custom CNN with Conv2D, MaxPooling, Dense layers.

Activation: ReLU (hidden layers), Softmax (output layer).

Optimizer: Adam.

Loss Function: Categorical Crossentropy.

Accuracy Achieved: ~84% on test set.

🚀 Installation & Usage

1️⃣ Clone this repository

git clone https://github.com/your-username/disaster-classifier.git

cd disaster-classifier

2️⃣ Install dependencies

pip install -r requirements.txt

3️⃣ Run the Gradio app

python app.py

📊 Example Predictions

Image	Predicted Class	Confidence

🌪️ Cyclone.jpg	Cyclone	92%

🌊 Flood.jpg	Flood	85%

🌎 Earthquake.jpg	Earthquake	88%

🔥 Wildfire.jpg	Wildfire	90%

<img width="1653" height="887" alt="Screenshot 2025-09-22 063043" src="https://github.com/user-attachments/assets/05ecd8b0-ce0d-4383-8d06-db9a47cbefdf" />


📌 Tech Stack

Python 🐍

TensorFlow / Keras

NumPy

Gradio

Hugging Face Spaces (for deployment)
