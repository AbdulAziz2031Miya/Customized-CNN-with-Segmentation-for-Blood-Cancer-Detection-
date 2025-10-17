import streamlit as st
from footer import show_footer
from navbar import navbar

navbar()
st.title("Segmenatation Model Architecture & Confusion Matrix")

st.subheader("Model Architecture")
st.image("assets/model_architecture.png", use_container_width=True)

st.subheader("Confusion Matrix")
st.image("assets/model_confusion_matrix.png", use_container_width=True)

st.title("Cancer Prediction  Model Architecture & Confusion Matrix")

st.subheader("GoogLeNet Architecture")
st.image("assets/model_architecture.png", use_container_width=True)

st.subheader("GoogleNet Confusion Matrix")
st.image("assets/model_confusion_matrix.png", use_container_width=True)


st.subheader("ResNet50 Architecture")
st.image("assets/model_architecture.png", use_container_width=True)

st.subheader("ResNet50 Confusion Matrix")
st.image("assets/model_confusion_matrix.png", use_container_width=True)
show_footer()
