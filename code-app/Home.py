import streamlit as st
import os
import time
import base64
from PIL import Image

def show_home_page():
    # ---------------------------------------------------------------------
    # 🏠 PAGE CONFIGURATION
    # ---------------------------------------------------------------------
    st.set_page_config(page_title="Home", layout="wide")

    # ---------------------------------------------------------------------
    # 🧭 NAVBAR (Optional placeholder if you have one)
    # ---------------------------------------------------------------------
    try:
        from navbar import navbar
        navbar()
    except ImportError:
        st.markdown("<h4 style='text-align:center;'>Home</h4>", unsafe_allow_html=True)

    # ---------------------------------------------------------------------
    # 💅 CUSTOM CSS STYLES
    # ---------------------------------------------------------------------
    st.markdown("""
    <style>
    .hero-text {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: white;
        font-size: 48px;
        font-weight: bold;
        text-align: center;
        background: rgba(0, 0, 0, 0.5);
        padding: 20px 40px;
        border-radius: 15px;
    }
    .image-container {
        position: relative;
        width: 100%;
    }
    [data-testid="stImage"] img {
        width: 60% !important;
        display: block;
        margin-left: auto;
        margin-right: auto;
        border-radius: 12px;
        box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.3);
    }
    @keyframes fadeIn {
        from {opacity: 0;}
        to {opacity: 1;}
    }
    [data-testid="stImage"] {
        animation: fadeIn 1s ease-in-out;
    }
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background: #111;
        color: #fff;
        text-align: center;
        padding: 15px 0;
        font-size: 14px;
        font-family: Arial, sans-serif;
        z-index: 100;
    }
    .footer a {
        color: #1DA1F2;
        text-decoration: none;
        margin: 0 10px;
    }
    .footer a:hover {
        text-decoration: underline;
    }
    .social-icons img {
        width: 22px;
        height: 22px;
        margin: 0 6px;
        vertical-align: middle;
    }
    </style>
    """, unsafe_allow_html=True)

    # ---------------------------------------------------------------------
    # 🖼️ HERO SECTION WITH BANNER
    # ---------------------------------------------------------------------
    def encode_image_to_base64(img_path):
        with open(img_path, "rb") as f:
            return base64.b64encode(f.read()).decode()

    banner_path = os.path.join("assets", "banner.jpg")

    if os.path.exists(banner_path):
        encoded = encode_image_to_base64(banner_path)
        st.markdown(f"""
        <div class="image-container">
            <img src="data:image/jpg;base64,{encoded}" style="width:100%; border-radius:15px; filter: brightness(70%);">
            <div class="hero-text">Cancer Detection System</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please add a banner image inside 'assets/banner.jpg'")

    # ---------------------------------------------------------------------
    # 📖 ABOUT SECTION
    # ---------------------------------------------------------------------
    st.markdown("""
    <div style="text-align:center; margin-top: 50px;">
        <h2>About This Project</h2>
        <p>
        Early detection saves lives. This application demonstrates how deep learning models 
        can be applied in medical imaging.
        </p>
    </div><div style="text-align:center; margin-top: 50px;">
        <p>Upload images, view predictions, 
        explore datasets, and understand model architectures.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------------------------------------------------
    # 🖼️ ABOUT IMAGES (Show 4 local images except banner.jpg)
    # ---------------------------------------------------------------------
    img_folder = "assets/banner"
    if not os.path.exists(img_folder):
        os.makedirs(img_folder)

    img_files = [f for f in os.listdir(img_folder)
                 if f.lower().endswith((".png", ".jpg", ".jpeg")) and f != "banner.jpg"]

    if img_files:
        cols = st.columns(4)
        for idx, file in enumerate(img_files[:4]):  # show up to 4 images
            img_path = os.path.join(img_folder, file)
            img = Image.open(img_path).resize((500, 500))
            with cols[idx]:
                st.image(img, use_container_width=True, caption=file)
    else:
        st.info("Please place at least 4 images inside the 'assets/' folder.")

    # ---------------------------------------------------------------------
    # 🎞️ IMAGE CAROUSEL SECTION
    # ---------------------------------------------------------------------
    st.title("Stastics:")

    images = [
        "assets/nepal 0-24.png",
        "assets/cancerStastics.png",
        "assets/healthyandCanc.png",
        "assets/cancerStastics.png"
    ]
    images = [img for img in images if os.path.exists(img)]

    if not images:
        st.warning(" No carousel images found in the assets folder.")
    else:
        if "index" not in st.session_state:
            st.session_state.index = 0
        if "auto" not in st.session_state:
            st.session_state.auto = False

        col1, col2, col3 = st.columns([1, 6, 1], gap="medium")

        with col1:
            if st.button("Previous", use_container_width=True):
                st.session_state.index = (st.session_state.index - 1) % len(images)
                st.session_state.auto = False

        with col3:
            if st.button("Next", use_container_width=True):
                st.session_state.index = (st.session_state.index + 1) % len(images)
                st.session_state.auto = False

        with st.sidebar:
            st.subheader("Settings")
            speed = st.slider("Auto-slide speed (seconds)", 1, 5, 2)
            toggle = st.checkbox("Enable Auto-Play", value=st.session_state.auto)
            st.session_state.auto = toggle

        placeholder = col2.empty()
        placeholder.image(
            images[st.session_state.index],
            caption=f"Image {st.session_state.index+1} of {len(images)}",
            use_container_width=True,
            clamp=True
        )

        if st.session_state.auto:
            time.sleep(speed)
            st.session_state.index = (st.session_state.index + 1) % len(images)
            st.rerun()
            st.title(" Blood Cancer: Types and Features")
        st.markdown("""
        Blood cancer, also known as hematologic cancer, affects the production and function of blood cells. It typically begins in the bone marrow, where blood is produced, and disrupts the normal development of blood cells.
        """)

        # Section: Types of Blood Cancer
        st.header("Types of Blood Cancer")
        types = {
            "Leukemia": "Cancer of the blood and bone marrow. It leads to the overproduction of abnormal white blood cells.",
            "Lymphoma": "Cancer of the lymphatic system. It affects lymph nodes and lymphocytes, disrupting immune function.",
            "Myeloma": "Cancer of plasma cells in the bone marrow. It interferes with antibody production and weakens immunity."
        }

        for name, desc in types.items():
            with st.expander(f" {name}"):
                st.write(desc)

        st.subheader("Blood and its types: ")
        st.image("assets/blood  types.png", use_container_width=True)
                    # Section: Common Features
        st.header("Common Features of Blood Cancer")
        features = [
            "Fatigue and weakness due to anemia",
            "Frequent infections from immune suppression",
            "Unexplained weight loss",
            "Swollen lymph nodes, liver, or spleen",
            "Easy bruising or bleeding",
            "Bone pain or tenderness"
        ]

        st.markdown("Here are some hallmark symptoms and clinical features:")
        for feature in features:
            st.markdown(f"- {feature}")

        # Section: Educational Sidebar
        with st.sidebar:
            st.subheader(" Did You Know?")
            st.info("Leukemia is the most common type of blood cancer in children, while lymphoma and myeloma are more prevalent in adults.")

            st.subheader(" Learn More")
            st.markdown("[WHO: Blood Cancers](https://www.who.int/news-room/fact-sheets/detail/cancer)")
            st.markdown("[Leukemia & Lymphoma Society](https://www.lls.org/)")
            st.title("Blood Cancer: Types and Features")
        st.header(" Stages and Classifications of Blood Cell Abnormalities")

        st.markdown("""
        Understanding the progression from healthy cells to malignancy is crucial in early detection and treatment planning. Below are key classifications often used in hematologic evaluation:
        """)

        # Create expandable sections for each classification
        with st.expander(" Pre-cancerous"):
            st.write("""
            Pre-cancerous conditions involve abnormal cells that are not yet cancerous but have the potential to become malignant. Examples include:
            - Myelodysplastic Syndromes (MDS)
            - Monoclonal Gammopathy of Undetermined Significance (MGUS)
            
            These require regular monitoring and may progress to leukemia or myeloma.
            """)

        with st.expander("Pro-cancerous"):
            st.write("""
            Pro-cancerous states are proliferative disorders with higher risk of transformation into full-blown cancer. Examples include:
            - Chronic Myeloproliferative Disorders (e.g., Polycythemia Vera)
            
            These show clonal expansion and may present with mild symptoms.
            """)

        with st.expander(" Early-stage Cancer"):
            st.write("""
            Early-stage blood cancers are localized and often asymptomatic. Examples include:
            - Stage I Lymphoma
            - Early Chronic Lymphocytic Leukemia (CLL)
            
            Early detection improves prognosis and treatment outcomes.
            """)

        with st.expander(" Benign Conditions"):
            st.write("""
            Benign hematologic conditions are non-cancerous and do not invade tissues. Examples include:
            - Iron-deficiency anemia
            - Reactive lymphocytosis
            
            These are often reversible and managed without aggressive therapy.
            """)

        # Optional: Sidebar tip
        with st.sidebar:
            st.subheader("Tip")
            st.info("Precancerous and pro-cancerous states are key targets for AI-based early detection models.")

        st.markdown("---")




    # ---------------------------------------------------------------------
    # ⚙️ FOOTER SECTION
    # ---------------------------------------------------------------------
    st.markdown("""
    <div class="footer">
        <p>© 2025 Cancer Detection System | All Rights Reserved</p>
        <p>📧 Contact: <a href="mailto:info@cancerdetect.com">info@cancerdetect.com</a></p>
        <div class="social-icons">
            <a href="https://facebook.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733547.png"></a>
            <a href="https://twitter.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733579.png"></a>
            <a href="https://linkedin.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/145/145807.png"></a>
            <a href="https://github.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733553.png"></a>
        </div>
    </div>
    """, unsafe_allow_html=True)


# To run the homepage, call:
show_home_page()
