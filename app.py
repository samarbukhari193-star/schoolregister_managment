import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# ====================== PAGE CONFIG ======================
st.set_page_config(page_title="SMS - School Management System", layout="wide")

DATA_FILE = "school_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"students": [], "staff": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

if "data" not in st.session_state:
    st.session_state.data = load_data()
    st.session_state.students = st.session_state.data["students"]
    st.session_state.staff = st.session_state.data["staff"]

students = st.session_state.students
staff = st.session_state.staff

# Auto Serial No
next_serial = max([s.get("Serial No", 0) for s in students], default=0) + 1

# ====================== EXACT CSS TO MATCH THE IMAGE ======================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap');
    
    body, .stApp {
        font-family: 'Roboto', sans-serif;
        background-color: #f5f7fa;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Sidebar - Dark like in image */
    .css-1d391kg {
        background-color: #2c3e50;
        padding-top: 2rem;
    }
    .sidebar-logo {
        text-align: center;
        color: white;
        margin-bottom: 30px;
    }
    .sidebar-logo img {
        width: 60px;
        margin-bottom: 10px;
    }
    .sidebar-logo h3 {
        margin: 0;
        font-size: 1.8rem;
        font-weight: 500;
    }
    .sidebar-logo small {
        color: #bdc3c7;
    }
    
    /* Main Header */
    .main-header {
        text-align: center;
        color: #2c3e50;
        font-size: 2.8rem;
        font-weight: 700;
        margin: 20px 0 30px 0;
    }
    
    /* Top Navigation Buttons */
    .top-nav {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin-bottom: 30px;
        flex-wrap: wrap;
    }
    .top-nav-btn {
        padding: 12px 30px;
        border-radius: 30px;
        font-weight: 600;
        font-size: 1.1rem;
        border: none;
        color: white;
        cursor: pointer;
    }
    .search-btn { background-color: #34495e; }
    .staff-records-btn { background-color: #1abc9c; }
    .staff-duties-btn { background-color: #2c3e50; }
    
    /* Breadcrumb */
    .breadcrumb {
        background-color: #16a085;
        color: white;
        padding: 12px 20px;
        font-size: 0.95rem;
        margin-bottom: 20px;
        border-radius: 8px;
    }
    
    /* Sub Navigation Pills */
    .sub-nav {
        display: flex;
        justify-content: center;
        gap: 15px;
        margin-bottom: 40px;
        flex-wrap: wrap;
    }
    .sub-nav-btn {
        background-color: #e8f8f5;
        color: #16a085;
        padding: 12px 25px;
        border-radius: 30px;
        border: 2px solid #16a085;
        font-weight: 600;
    }
    .sub-nav-btn.active {
        background-color: #16a085;
        color: white;
    }
    
    /* Form Card */
    .form-container {
        background: white;
        border-radius: 15px;
        padding: 40px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        max-width: 1000px;
        margin: 0 auto;
    }
    .form-title {
        text-align: center;
        color: #16a085;
        font-size: 1.8rem;
        font-weight: 600;
        margin-bottom: 30px;
    }
    
    /* Form Fields */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 1px solid #bdc3c7;
        padding: 12px;
    }
    .stDateInput > div > div > input {
        border-radius: 8px;
        border: 1px solid #bdc3c7;
    }
    .stSelectbox > div > div > select {
        border-radius: 8px;
        border: 1px solid #bdc3c7;
    }
    
    /* Buttons */
    .submit-btn {
        background: linear-gradient(to right, #16a085, #1abc9c);
        color: white;
        padding: 14px 40px;
        border-radius: 30px;
        font-weight: 600;
        border: none;
    }
    .reset-btn {
        background: #ecf0f1;
        color: #2c3e50;
        padding: 14px 40px;
        border-radius: 30px;
        font-weight: 600;
        border: 2px solid #bdc3c7;
    }
</style>
""", unsafe_allow_html=True)

# ====================== SIDEBAR ======================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <h3>SMS</h3>
        <small>School Management System</small>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("**Menu**")
    st.page_link("app.py", label="🏠 Home", icon="🏠")
    st.markdown("**Admissions / Students**")
    st.markdown("• Student Registration")
    st.markdown("• Student Management")
    st.markdown("• Fee Management")
    st.markdown("• Attendance")
    
    st.markdown("**Sutdee Form**", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center; margin:30px 0;'>"
                "<button style='background:#1abc9c; color:white; padding:15px 40px; border:none; border-radius:50px; font-size:1.1rem; font-weight:600;'>"
                "Sutdee Form</button></div>", unsafe_allow_html=True)

# ====================== MAIN CONTENT ======================
st.markdown("<h1 class='main-header'>School Management System</h1>", unsafe_allow_html=True)

# Top Navigation Buttons
st.markdown("""
<div class="top-nav">
    <button class="top-nav-btn search-btn">🔍 Search Records</button>
    <button class="top-nav-btn staff-records-btn">📋 Staff Records</button>
    <button class="top-nav-btn staff-duties-btn">📅 Staff file Duties</button>
</div>
""", unsafe_allow_html=True)

# Breadcrumb
st.markdown("""
<div class="breadcrumb">
    HOME / ADMISSIONS / STUDENTS / STAFF / REPORTS / REPORTS / REPORTS / SETTINGS / HOME / ADMISSIONS / STUDENTS / SETTINGS
</div>
""", unsafe_allow_html=True)

# Sub Navigation Pills
st.markdown("""
<div class="sub-nav">
    <button class="sub-nav-btn active">📝 Student Registration</button>
    <button class="sub-nav-btn">👩‍🏫 Staff Management</button>
    <button class="sub-nav-btn">📊 View Records</button>
    <button class="sub-nav-btn">🔍 Search</button>
    <button class="sub-nav-btn">🔍 Search</button>
</div>
""", unsafe_allow_html=True)

# ====================== STUDENT REGISTRATION FORM ======================
st.markdown('<div class="form-container">', unsafe_allow_html=True)
st.markdown('<h2 class="form-title">● Student Registration Form</h2>', unsafe_allow_html=True)

with st.form("student_form", clear_on_submit=False):
    col1, col2, col3 = st.columns([2, 1.5, 2])
    
    with col1:
        st.text_input("Full Name *", placeholder="Ananya Sharma")
        st.text_input("Roll No.", value="5-001-2024")
        st.selectbox("Gender", ["Male", "Female", "Other"])
        st.text_area("Address", placeholder="123 Saraswati Lane, Vasant Vihar, UsAnd Delhi - 111757")
    
    with col2:
        st.text_input("Phone Number *", value="+91 987857210")
        st.selectbox("Gender ", ["Male", "Female", "Other"])
        st.date_input("Date of Birth", value=datetime(2008, 9, 15))
        st.text_input("Class", value="Science 10")
    
    with col3:
        st.text_input("Phone Number *", placeholder="Phone Number")
        st.selectbox("Other Gender *", ["Male", "Female", "Other"])
        st.text_input("Course/Stream", value="Science 10")
        st.empty()

    # Submit Buttons
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 3])
    with col_btn1:
        if st.form_submit_button("Submit Registration", use_container_width=True):
            st.success("Student registered successfully!")
            # Add your save logic here
    with col_btn2:
        st.form_submit_button("Reset Form", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Footer decoration (optional)
st.markdown("<div style='text-align:center; margin-top:50px; color:#bdc3c7;'>✦</div>", unsafe_allow_html=True)
