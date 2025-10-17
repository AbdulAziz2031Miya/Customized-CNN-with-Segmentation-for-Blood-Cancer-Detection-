import streamlit as st
import torch
import torch.nn as nn
from torchvision import transforms
from torchvision.models import googlenet, GoogLeNet_Weights
from PIL import Image

# --- Config ---
MODEL_PATH = "Segf_blood_cancer_model5_70-800.pth"
DEVICE     = torch.device("cuda" if torch.cuda.is_available() else "cpu")
IMG_SIZE   = (224, 224)
CLASS_MAP  = {0: "Benign", 1: "Early", 2: "Pre", 3: "Pro"}
CANCEROUS  = {"Early", "Pre", "Pro"}

# --- Model builder ---
def build_model(num_classes=4):
    model = googlenet(weights=GoogLeNet_Weights.DEFAULT)
    model.fc = nn.Sequential(
        nn.Linear(1024, 512), nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(512, 128),  nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(128, 64),   nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(64, num_classes)
    )
    return model

# --- Cache model load ---
@st.cache(allow_output_mutation=True)
def load_model():
    m = build_model(len(CLASS_MAP))
    state = torch.load(MODEL_PATH, map_location=DEVICE)
    m.load_state_dict(state)
    m.to(DEVICE)
    m.eval()
    return m

# --- Preprocessing ---
preprocess = transforms.Compose([
    transforms.Resize(IMG_SIZE),
    transforms.ToTensor()
])

# --- Inference ---
def predict(img: Image.Image, model):
    tensor = preprocess(img).unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        logits = model(tensor)
        probs  = torch.softmax(logits, dim=1)
        conf, idx = probs.max(dim=1)
    return CLASS_MAP[int(idx)], float(conf)

# --- Streamlit App ---
st.title("🔬 Blood Cell Cancer Classifier")

uploaded = st.file_uploader("Upload microscopy image", type=["jpg","jpeg","png"])
if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Uploaded Image (thumbnail)", width=200)

    if st.button("Predict"):
        model = load_model()
        label, confidence = predict(image, model)

        st.markdown(f"**Predicted Class:** {label}")
        st.markdown(f"**Confidence:** {confidence*100:.1f}%")

        if label in CANCEROUS:
            st.error(" Detected: **Cancerous cell**")
        else:
            st.success("Detected: **Non-cancerous (Benign) cell**")
