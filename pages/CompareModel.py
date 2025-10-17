import streamlit as st
import torch
import torch.nn as nn
from torchvision import transforms
from torchvision.models import (
    googlenet, GoogLeNet_Weights,
    resnet50, ResNet50_Weights,
    efficientnet_b0, EfficientNet_B0_Weights
)
from PIL import Image
import os

# ── CONFIG ─────────────────────────────────────────────────────────
DEVICE     = torch.device("cuda" if torch.cuda.is_available() else "cpu")
IMG_SIZE   = (224, 224)

CLASS_MAP  = {0: "Benign", 1: "Early", 2: "Pre", 3: "Pro"}
CANCEROUS  = {"Early", "Pre", "Pro"}

# paths to your saved state_dicts (one for each model)
MODEL_PATHS = {
    "GoogLeNet":       "models/blood_cancer_model_ful_70_15_15f.pth",
    "ResNet50":        "models/blood_cancer_model5_70_15_150w.pth",
    "EfficientNet_B0": "models/efficientnet_b0_cells.pth",
}

# ── PREPROCESS ──────────────────────────────────────────────────────
preprocess = transforms.Compose([
    transforms.Resize(IMG_SIZE),
    transforms.ToTensor(),
])

# ── MODEL BUILDERS ──────────────────────────────────────────────────
def build_googlenet(nc=4):
    m = googlenet(weights=GoogLeNet_Weights.DEFAULT)
    m.fc = nn.Sequential(
        nn.Linear(1024, 512), nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(512, 128),  nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(128, 64),   nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(64, nc)
    )
    return m

def build_resnet50(nc=4):
    m = resnet50(weights=ResNet50_Weights.DEFAULT)
    m.fc = nn.Sequential(
        nn.Linear(2048, 512), nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(512, 128),  nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(128, 64),   nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(64, nc)
    )
    return m

def build_efficientnet(nc=4):
    m = efficientnet_b0(weights=EfficientNet_B0_Weights.DEFAULT)
    in_f = m.classifier[1].in_features
    m.classifier = nn.Sequential(
        nn.Dropout(0.2),
        nn.Linear(in_f, 512), nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(512, 128),  nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(128, 64),   nn.ReLU(), nn.Dropout(0.2),
        nn.Linear(64, nc)
    )
    return m

# ── CACHED MODEL LOADERS ───────────────────────────────────────────
@st.cache_resource
def load_model(model_name: str) -> nn.Module:
    builder_map = {
        "GoogLeNet":       build_googlenet,
        "ResNet50":        build_resnet50,
        "EfficientNet_B0": build_efficientnet,
    }
    path = MODEL_PATHS[model_name]
    # build architecture
    model = builder_map[model_name](len(CLASS_MAP))
    # load state_dict
    state = torch.load(path, map_location=DEVICE, weights_only=True)
    model.load_state_dict(state)
    model.to(DEVICE).eval()
    return model

# ── INFERENCE ───────────────────────────────────────────────────────
def predict(img: Image.Image, model: nn.Module) -> tuple[str, float]:
    tensor = preprocess(img).unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        logits = model(tensor)
        probs  = torch.softmax(logits, dim=1)
        conf, idx = probs.max(dim=1)
    return CLASS_MAP[int(idx)], float(conf)

# ── STREAMLIT APP ──────────────────────────────────────────────────
st.title("🔬 Blood-Cell Cancer Detection")

# 1) Image upload
uploaded = st.file_uploader("Upload a microscopy image", type=["jpg","jpeg","png"])
if not uploaded:
    st.info("Please upload an image to get started.")
    st.stop()

img = Image.open(uploaded).convert("RGB")
st.image(img, caption="Uploaded Image (thumbnail)", width=200)

# 2) Predict button
if st.button("Predict"):
    # 3) Three columns for three models
    cols = st.columns(3)
    for col, model_name in zip(cols, MODEL_PATHS.keys()):
        model = load_model(model_name)
        label, conf = predict(img, model)
        
        with col:
            st.subheader(model_name)
            st.write(f"**Predicted:** {label}")
            st.write(f"**Confidence:** {conf*100:.1f}%")
            if label in CANCEROUS:
                st.error("⚠️ Cancerous")
            else:
                st.success("✅ Benign")
