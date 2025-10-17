import streamlit as st

def navbar():
    st.markdown("""
        <style>
        .navbar {
            background-color: transparent; /* no background */
            overflow: hidden;
            padding: 10px 20px;
            margin-bottom: 20px;
        }

        .navbar a {
            float: right;  /* right aligned */
            display: block;
            color: white; /* black text by default */
            text-align: center;
            padding: 10px 18px;
            text-decoration: none;
            font-size: 18px;
            font-weight: 500;
            transition: 0.3s;
            border-radius: 6px;
        }

        .navbar a:hover {
            background-color: #38bdf8; /* sky blue */
            color: white; /* text turns white */
        }

        .navbar a.active {
            background-color: #38bdf8; /* sky blue for active page */
            color: white;
        }
        </style>

        <div class="navbar">
             <a href="/Login">Home </a>
            <a href="/Login">Login</a>
        </div>
    """, unsafe_allow_html=True)
