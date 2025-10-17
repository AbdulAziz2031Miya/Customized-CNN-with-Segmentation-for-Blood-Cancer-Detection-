import streamlit as st
from PIL import Image
import torch
import torch.nn as nn
import torchvision.models as models
import torchvision.transforms as transforms
import os
import sqlite3
import datetime
from navbar import navbar
from footer import show_footer

# -------------------------------
# 🧭 Page Setup
# -------------------------------
st.set_page_config(page_title="Cancer Detection", page_icon="🧬", layout="centered")
navbar()

UPLOAD_FOLDER = "uploads"
MODEL_FOLDER = "models"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(MODEL_FOLDER, exist_ok=True)


# -------------------------------
# 💾 Helper Functions
# -------------------------------
def save_image_to_folder(file, username):
    """Save uploaded image and record in database"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{username}_{timestamp}_{file.name}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    with open(filepath, "wb") as f:
        f.write(file.getbuffer())

    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS user_images (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                filepath TEXT,
                uploaded_at TEXT
            )''')
    c.execute("INSERT INTO user_images (username, filepath, uploaded_at) VALUES (?, ?, ?)",
              (username, filepath, timestamp))
    conn.commit()
    conn.close()
    return filepath


# -------------------------------
# ⚙️ Model Loader
# -------------------------------
def load_detection_model(model_name):
    import torch.serialization
    from torchvision.models.googlenet import GoogLeNet
    from torchvision.models.resnet import ResNet
    from torchvision.models.alexnet import AlexNet

    torch.serialization.add_safe_globals([GoogLeNet, ResNet, AlexNet])

    model_map = {
        "CNN": "cnn_cancer.pth",
        "ResNet": "ResNet.pth",
        "GoogLeNet": "googlenet_cancer.pth"
    }

    model_path = os.path.join(MODEL_FOLDER, model_map[model_name])
    if not os.path.exists(model_path):
        st.error(f"❌ Model file not found: {model_path}")
        return None

    # load appropriate architecture
    if model_name == "CNN":
        model = models.alexnet(weights=None)
        model.classifier[6] = nn.Linear(model.classifier[6].in_features, 4)
    elif model_name == "ResNet":
        model = models.resnet18(weights=None)
        model.fc = nn.Linear(model.fc.in_features, 4)
    elif model_name == "GoogLeNet":
        model = models.googlenet(weights=None)
        model.fc = nn.Linear(model.fc.in_features, 4)
    else:
        st.error("Unknown model type.")
        return None

    try:
        model.load_state_dict(
            torch.load(model_path, map_location=torch.device("cpu"), weights_only=False)
        )
        model.eval()
        return model
    except Exception as e:
        st.error(f"Error loading model weights: {e}")
        return None


# -------------------------------
# 🧠 Prediction Function
# -------------------------------
def predict_image(model, image):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5, 0.5, 0.5],
                             std=[0.5, 0.5, 0.5])
    ])
    img_tensor = transform(image).unsqueeze(0)
    with torch.no_grad():
        outputs = model(img_tensor)
        _, predicted = torch.max(outputs, 1)

    class_map = {
        0: "Pre",
        1: "Pro",
        2: "Early",
        3: "Benign"
    }

    return class_map.get(predicted.item(), "Unknown")


# -------------------------------
# 🩺 Streamlit UI
# -------------------------------
st.title("🧬 Cancer Detection")

if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first to access this feature.")
else:
    username = st.session_state["username"]

    model_name = st.selectbox("Select Model", ["CNN", "ResNet", "GoogLeNet"])
    uploaded_file = st.file_uploader("📤 Upload an Image", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=False, width=300)

        model = load_detection_model(model_name)
        if model:
            st.subheader("🔍 Prediction Result")
            label = predict_image(model, image)
            st.success(f"Prediction: {label}")

            if st.button("💾 Save Image"):
                filepath = save_image_to_folder(uploaded_file, username)
                st.success(f"Image saved successfully at: `{filepath}`")

show_footer()
