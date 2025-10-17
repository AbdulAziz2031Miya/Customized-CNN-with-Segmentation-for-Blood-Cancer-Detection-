import streamlit as st

def show_footer():
    st.markdown(
        """
        <style>
        .footer {
            width: 100%;
            background: #111;
            color: #fff;
            text-align: center;
            padding: 15px 0;
            font-size: 14px;
            font-family: Arial, sans-serif;
            margin-top: 40px; /* pushes footer down */
            border-top: 1px solid #444;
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

        <div class="footer">
            <p>© 2025 Cancer Detection System | All Rights Reserved</p>
            <p>Contact: <a href="mailto:info@cancerdetect.com">info@cancerdetect.com</a></p>
            <div class="social-icons">
                <a href="https://facebook.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733547.png"></a>
                <a href="https://twitter.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733579.png"></a>
                <a href="https://linkedin.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/145/145807.png"></a>
                <a href="https://github.com" target="_blank"><img src="https://cdn-icons-png.flaticon.com/512/733/733553.png"></a>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
