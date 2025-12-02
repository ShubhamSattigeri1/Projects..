import streamlit as st
import pandas as pd
import random
import smtplib
from email.message import EmailMessage
import keyring
import os
import time

# Page configuration
st.set_page_config(
    page_title="Sattigeri Multispecialty Hospital",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning styling with animations
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        animation: fadeIn 1s ease-in;
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        animation: slideDown 0.8s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        font-weight: 300;
        opacity: 0.95;
        animation: slideUp 0.8s ease-out;
    }
    
    /* Card Styling */
    .feature-card {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.2);
    }
    
    .service-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        animation: bounce 2s infinite;
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        border: none;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Input Styling */
    .stTextInput>div>div>input, .stNumberInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus, .stNumberInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Success Message */
    .success-msg {
        padding: 1.5rem;
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        border-left: 5px solid #28a745;
        border-radius: 15px;
        margin: 1rem 0;
        animation: slideInRight 0.5s ease-out;
        color: #155724;
        font-weight: 500;
    }
    
    /* Error Message */
    .error-msg {
        padding: 1.5rem;
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        border-left: 5px solid #dc3545;
        border-radius: 15px;
        margin: 1rem 0;
        animation: shake 0.5s ease-out;
        color: #721c24;
        font-weight: 500;
    }
    
    /* Info Box */
    .info-box {
        padding: 1.5rem;
        background: linear-gradient(135deg, #a1c4fd 0%, #c2e9fb 100%);
        border-left: 5px solid #2196F3;
        border-radius: 15px;
        margin: 1rem 0;
        animation: fadeIn 0.5s ease-out;
        color: #004085;
    }
    
    /* Sidebar Styling */
    .css-1d391kg, [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    .css-1d391kg .sidebar-content, [data-testid="stSidebar"] > div {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-10px); }
        75% { transform: translateX(10px); }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    /* DataTable Styling */
    .stDataFrame {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        background-color: white;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Loading Animation */
    .loading-spinner {
        text-align: center;
        padding: 2rem;
        animation: pulse 1.5s infinite;
    }
    
    /* Hospital Stats Card */
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #667eea;
        margin: 0.5rem 0;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #666;
        font-weight: 500;
    }
    
    /* Form Container */
    .form-container {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        animation: fadeInUp 0.6s ease-out;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize CSV files if they don't exist
def initialize_csv_files():
    files = {
        'patient_data.csv': ['Name', 'Surname', 'MAIL ID', 'Cause', 'Bed No.'],
        'allocat.csv': ['Name', 'Surname', 'Bed No.', 'Patient Name', 'Patient Surname', 'Phone'],
        'doc_info.csv': ['Doctor Name', 'Specialty'],
        'delete_patient.csv': ['Name', 'Surname', 'Email']
    }
    
    for filename, columns in files.items():
        if not os.path.exists(filename):
            pd.DataFrame(columns=columns).to_csv(filename, index=False)

initialize_csv_files()

# Function to send OTP
def send_otp(to_mail):
    try:
        otp = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        service_name = "PythonEmailSenderOTP"
        from_mail = 'sattigeriandsonspvtltd@gmail.com'
        
        app_password = keyring.get_password(service_name, from_mail)
        
        if not app_password:
            st.error("Email configuration error. Please contact administrator.")
            return None
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_mail, app_password)
        
        msg = EmailMessage()
        msg['Subject'] = 'OTP Verification - Sattigeri Hospital'
        msg['From'] = from_mail
        msg['To'] = to_mail
        msg.set_content(f"Your One-Time Password (OTP) is: {otp}\n\nThis OTP is valid for a single use.\n\nThank you for choosing Sattigeri Multispecialty Hospital.")
        
        server.send_message(msg)
        server.quit()
        
        return otp
    except Exception as e:
        st.error(f"Error sending OTP: {str(e)}")
        return None

# Get statistics
def get_statistics():
    try:
        patients_df = pd.read_csv('patient_data.csv')
        appointments_df = pd.read_csv('allocat.csv')
        doctors_df = pd.read_csv('doc_info.csv')
        discharged_df = pd.read_csv('delete_patient.csv')
        
        return {
            'patients': len(patients_df),
            'appointments': len(appointments_df),
            'doctors': len(doctors_df),
            'discharged': len(discharged_df)
        }
    except:
        return {'patients': 0, 'appointments': 0, 'doctors': 0, 'discharged': 0}

# New Patient Registration
def new_patient_registration():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 🆕 New Patient Registration")
    st.markdown("Please fill in the details below to register a new patient")
    st.markdown("---")
    
    with st.form("patient_form"):
        col1, col2 = st.columns(2)
        with col1:
            name_patient = st.text_input("👤 Patient First Name*", placeholder="Enter first name").strip().lower()
            email = st.text_input("📧 Email Address*", placeholder="patient@example.com")
            cause = st.text_area("🏥 Reason for Admission*", placeholder="Describe the reason for admission", height=100)
        
        with col2:
            surname_patient = st.text_input("👥 Patient Surname*", placeholder="Enter surname").strip().lower()
            bed_no = st.number_input("🛏️ Bed Number*", min_value=1, step=1)
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button("📝 Register Patient")
        
        if submit_button:
            if not all([name_patient, surname_patient, email, cause, bed_no]):
                st.markdown('<div class="error-msg">❌ Please fill in all required fields marked with *</div>', unsafe_allow_html=True)
            else:
                with st.spinner("✉️ Sending OTP to email..."):
                    progress_bar = st.progress(0)
                    for i in range(100):
                        time.sleep(0.01)
                        progress_bar.progress(i + 1)
                    
                    otp = send_otp(email)
                
                if otp:
                    st.session_state['otp'] = otp
                    st.session_state['patient_data'] = {
                        'name': name_patient,
                        'surname': surname_patient,
                        'email': email,
                        'cause': cause,
                        'bed_no': bed_no
                    }
                    st.markdown('<div class="success-msg">✅ OTP sent successfully! Check your email inbox.</div>', unsafe_allow_html=True)
                    st.balloons()
    
    # OTP Verification Section
    if 'otp' in st.session_state:
        st.markdown("---")
        st.markdown("### 🔐 OTP Verification")
        st.markdown("Enter the 6-digit OTP sent to your email")
        
        otp_input = st.text_input("Enter OTP", max_chars=6, placeholder="••••••", type="password")
        
        col1, col2, col3 = st.columns([1, 1, 3])
        with col1:
            verify_button = st.button("✓ Verify OTP")
        with col2:
            if st.button("🔄 Resend OTP"):
                otp = send_otp(st.session_state['patient_data']['email'])
                if otp:
                    st.session_state['otp'] = otp
                    st.markdown('<div class="info-box">📧 New OTP sent!</div>', unsafe_allow_html=True)
        
        if verify_button:
            if otp_input == st.session_state['otp']:
                data = st.session_state['patient_data']
                
                with st.spinner("Processing registration..."):
                    progress_bar = st.progress(0)
                    for i in range(100):
                        time.sleep(0.01)
                        progress_bar.progress(i + 1)
                
                df = pd.read_csv('patient_data.csv')
                new_data = pd.DataFrame([{
                    'Name': data['name'],
                    'Surname': data['surname'],
                    'MAIL ID': data['email'],
                    'Cause': data['cause'],
                    'Bed No.': data['bed_no']
                }])
                df = pd.concat([df, new_data], ignore_index=True)
                df.to_csv('patient_data.csv', index=False)
                
                st.balloons()
                st.markdown('<div class="success-msg">🎉 Patient Successfully Registered!</div>', unsafe_allow_html=True)
                
                # Display patient details
                st.markdown("### 📋 Patient Details")
                st.markdown(f"""
                <div class="info-box">
                <strong>👤 Name:</strong> {data['name'].title()} {data['surname'].title()}<br>
                <strong>📧 Email:</strong> {data['email']}<br>
                <strong>🛏️ Bed Number:</strong> {data['bed_no']}<br>
                <strong>🏥 Reason:</strong> {data['cause'].title()}
                </div>
                """, unsafe_allow_html=True)
                
                # Clear session state
                del st.session_state['otp']
                del st.session_state['patient_data']
            else:
                st.markdown('<div class="error-msg">❌ Incorrect OTP. Please try again.</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Book Appointment to Meet Patient
def book_visitor_appointment():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 👥 Book Appointment to Meet Patient")
    st.markdown("Schedule a visit to meet an admitted patient")
    st.markdown("---")
    
    with st.form("visitor_form"):
        st.markdown("### 👤 Visitor Information")
        col1, col2 = st.columns(2)
        
        with col1:
            visitor_name = st.text_input("First Name*", placeholder="Your first name").strip().lower()
            visitor_phone = st.text_input("📱 Phone Number*", max_chars=10, placeholder="10-digit number")
        
        with col2:
            visitor_surname = st.text_input("Surname*", placeholder="Your surname").strip().lower()
        
        st.markdown("### 🏥 Patient Information")
        col3, col4 = st.columns(2)
        
        with col3:
            patient_name = st.text_input("Patient First Name*", placeholder="Patient's first name").strip().lower()
            bed_num = st.number_input("🛏️ Patient Bed Number*", min_value=1, step=1)
        
        with col4:
            patient_surname = st.text_input("Patient Surname*", placeholder="Patient's surname").strip().lower()
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button("📅 Book Appointment")
        
        if submit_button:
            if not all([visitor_name, visitor_surname, visitor_phone, patient_name, patient_surname, bed_num]):
                st.markdown('<div class="error-msg">❌ Please fill in all required fields marked with *</div>', unsafe_allow_html=True)
            elif len(visitor_phone) != 10 or not visitor_phone.isdigit():
                st.markdown('<div class="error-msg">❌ Please enter a valid 10-digit phone number</div>', unsafe_allow_html=True)
            else:
                with st.spinner("🔍 Verifying patient details..."):
                    time.sleep(1)
                    df = pd.read_csv('patient_data.csv')
                    patient_exists = df[
                        (df['Bed No.'] == bed_num) & 
                        (df['Name'] == patient_name) & 
                        (df['Surname'] == patient_surname)
                    ]
                
                if patient_exists.empty:
                    st.markdown('<div class="error-msg">❌ No patient found with the given details. Please verify the information.</div>', unsafe_allow_html=True)
                else:
                    df1 = pd.read_csv('allocat.csv')
                    new_appointment = pd.DataFrame([{
                        'Name': visitor_name,
                        'Surname': visitor_surname,
                        'Bed No.': bed_num,
                        'Patient Name': patient_name,
                        'Patient Surname': patient_surname,
                        'Phone': visitor_phone
                    }])
                    df1 = pd.concat([df1, new_appointment], ignore_index=True)
                    df1.to_csv('allocat.csv', index=False)
                    
                    st.balloons()
                    st.markdown('<div class="success-msg">✅ Appointment Successfully Booked!</div>', unsafe_allow_html=True)
                    st.markdown(f"""
                    <div class="info-box">
                    <strong>👤 Visitor:</strong> {visitor_name.title()} {visitor_surname.title()}<br>
                    <strong>🏥 Patient:</strong> {patient_name.title()} {patient_surname.title()}<br>
                    <strong>🛏️ Bed Number:</strong> {bed_num}<br>
                    <strong>📱 Contact:</strong> {visitor_phone}
                    </div>
                    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Book Appointment with Specialist
def book_specialist_appointment():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 👨‍⚕️ Book Appointment with Specialist")
    st.markdown("Schedule a consultation with our specialist doctors")
    st.markdown("---")
    
    with st.form("specialist_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("👤 Your First Name*", placeholder="Enter your first name").strip().lower()
            phone = st.text_input("📱 Phone Number*", max_chars=10, placeholder="10-digit number")
        
        with col2:
            surname = st.text_input("👥 Your Surname*", placeholder="Enter your surname").strip().lower()
        
        specialty = st.text_input("🏥 Specialty Required*", placeholder="e.g., Cardiology, Neurology, Orthopedics").strip().lower()
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button("🔍 Find Specialist")
        
        if submit_button:
            if not all([name, surname, phone, specialty]):
                st.markdown('<div class="error-msg">❌ Please fill in all required fields marked with *</div>', unsafe_allow_html=True)
            elif len(phone) != 10 or not phone.isdigit():
                st.markdown('<div class="error-msg">❌ Please enter a valid 10-digit phone number</div>', unsafe_allow_html=True)
            else:
                with st.spinner("🔍 Searching for available specialists..."):
                    time.sleep(1)
                    df = pd.read_csv('doc_info.csv')
                    output_df = df[df['Specialty'].str.lower() == specialty]
                
                if not output_df.empty:
                    st.balloons()
                    st.markdown('<div class="success-msg">✅ Appointment Finalized!</div>', unsafe_allow_html=True)
                    st.markdown("### 👨‍⚕️ Available Doctors")
                    st.dataframe(
                        output_df[['Doctor Name', 'Specialty']],
                        use_container_width=True,
                        hide_index=True
                    )
                    st.markdown(f"""
                    <div class="info-box">
                    <strong>👤 Patient:</strong> {name.title()} {surname.title()}<br>
                    <strong>📱 Contact:</strong> {phone}<br>
                    <strong>🏥 Specialty:</strong> {specialty.title()}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-msg">❌ No doctor found for specialty: {specialty.title()}. Please check the spelling and try again.</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Patient Discharge
def patient_discharge():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 👋 Patient Discharge")
    st.markdown("Process patient discharge and maintain records")
    st.markdown("---")
    
    with st.form("discharge_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("👤 Patient First Name*", placeholder="Enter first name").strip().lower()
            email = st.text_input("📧 Email Address*", placeholder="patient@example.com")
        
        with col2:
            surname = st.text_input("👥 Patient Surname*", placeholder="Enter surname").strip().lower()
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button("✓ Discharge Patient")
        
        if submit_button:
            if not all([name, surname, email]):
                st.markdown('<div class="error-msg">❌ Please fill in all required fields marked with *</div>', unsafe_allow_html=True)
            else:
                with st.spinner("🔍 Verifying patient in hospital records..."):
                    time.sleep(1)
                    # Check if patient exists in patient_data.csv (currently in hospital)
                    patients_df = pd.read_csv('patient_data.csv')
                    patient_exists = patients_df[
                        (patients_df['Name'].str.lower() == name) & 
                        (patients_df['Surname'].str.lower() == surname) &
                        (patients_df['MAIL ID'].str.lower() == email.lower())
                    ]
                
                if patient_exists.empty:
                    st.markdown('<div class="error-msg">❌ Patient not found in hospital records. Only patients currently admitted can be discharged.</div>', unsafe_allow_html=True)
                else:
                    # Remove patient from patient_data.csv
                    patients_df = patients_df[
                        ~((patients_df['Name'].str.lower() == name) & 
                          (patients_df['Surname'].str.lower() == surname) &
                          (patients_df['MAIL ID'].str.lower() == email.lower()))
                    ]
                    patients_df.to_csv('patient_data.csv', index=False)
                    
                    # Add to discharged patients
                    discharged_df = pd.read_csv('delete_patient.csv')
                    new_data = pd.DataFrame([{
                        'Name': name,
                        'Surname': surname,
                        'Email': email
                    }])
                    discharged_df = pd.concat([discharged_df, new_data], ignore_index=True)
                    discharged_df.to_csv('delete_patient.csv', index=False)
                    
                    st.balloons()
                    st.markdown('<div class="success-msg">✅ Patient discharge recorded successfully!</div>', unsafe_allow_html=True)
                    st.markdown(f"""
                    <div class="info-box">
                    <strong>👤 Patient:</strong> {name.title()} {surname.title()}<br>
                    <strong>📧 Email:</strong> {email}<br>
                    <strong>🛏️ Bed Number:</strong> {patient_exists.iloc[0]['Bed No.']}<br>
                    <strong>🏥 Reason:</strong> {patient_exists.iloc[0]['Cause']}
                    </div>
                    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# View Patient Records
def view_patient_records():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 📋 Patient Records & Database")
    st.markdown("View all hospital records and patient information")
    st.markdown("---")
    
    tab1, tab2, tab3, tab4 = st.tabs([
    "🏥 Current Patients",
    "👥 Visitor Appointments",
    "👨‍⚕️ Doctor Appointments",
    "👋 Discharged Patients"
])

# Apply CSS to make tab text black
    st.markdown("""
    <style>
        /* Change tab label text color */
        .stTabs [data-baseweb="tab"] p {
            color: black;
            font-weight: 600;
        }

        /* Optional: change selected tab appearance */
        .stTabs [aria-selected="true"] p {
            color: black;
        }
    </style>
""", unsafe_allow_html=True)
    
    with tab1:
        st.markdown("### Current Patients")
        df = pd.read_csv('patient_data.csv')
        if df.empty:
            st.info("ℹ️ No patients currently registered.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button(
                label="📥 Download Patient Data",
                data=df.to_csv(index=False),
                file_name="current_patients.csv",
                mime="text/csv"
            )
    
    with tab2:
        st.markdown("### Visitor Appointments")
        df = pd.read_csv('allocat.csv')
        if df.empty:
            st.info("ℹ️ No visitor appointments scheduled.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button(
                label="📥 Download Appointments",
                data=df.to_csv(index=False),
                file_name="visitor_appointments.csv",
                mime="text/csv"
            )
    
    with tab3:
        st.markdown("### Available Doctors")
        df = pd.read_csv('doc_info.csv')
        if df.empty:
            st.info("ℹ️ No doctor information available.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button(
                label="📥 Download Doctor List",
                data=df.to_csv(index=False),
                file_name="doctors_list.csv",
                mime="text/csv"
            )
    
    with tab4:
        st.markdown("### Discharged Patients")
        df = pd.read_csv('delete_patient.csv')
        if df.empty:
            st.info("ℹ️ No discharged patient records.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button(
                label="📥 Download Discharge Records",
                data=df.to_csv(index=False),
                file_name="discharged_patients.csv",
                mime="text/csv"
            )
    
    st.markdown('</div>', unsafe_allow_html=True)

# Filter Allocation by Specialty (from allocation.csv)
def filter_allocation_by_specialty():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("## 🔎 Filter Allocation by Specialty")
    st.markdown("View all entries in allocation.csv filtered by a selected specialty")
    st.markdown("---")

    try:
        df = pd.read_csv('allocation.csv')
    except FileNotFoundError:
        st.markdown('<div class="error-msg">❌ File allocation.csv not found.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        return
    except Exception as e:
        st.markdown(f'<div class="error-msg">❌ Error reading allocation.csv: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        return

    if df.empty:
        st.info("ℹ️ allocation.csv is currently empty.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    if 'speciality' not in df.columns:
        st.markdown('<div class="error-msg">❌ Column "speciality" not found in allocation.csv.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        return

    speciality_input = st.text_input("🏥 Enter specialty to filter by", placeholder="e.g., cardiology").strip().lower()

    if speciality_input:
        with st.spinner("Filtering..."):
            filtered = df[df['speciality'].astype(str).str.lower() == speciality_input]
        if filtered.empty:
            st.markdown(f'<div class="error-msg">❌ No rows found for specialty: {speciality_input.title()}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="success-msg">✅ Matches found</div>', unsafe_allow_html=True)
            st.dataframe(filtered, use_container_width=True, hide_index=True)
            st.download_button(
                label="📥 Download Filtered Results",
                data=filtered.to_csv(index=False),
                file_name=f"allocation_{speciality_input}.csv",
                mime="text/csv"
            )
    else:
        st.markdown(
    """
    <div style="
        background-color:#f2f2f2;
        color:black;
        padding:10px 15px;
        border-radius:8px;
    ">
        ℹ️ Enter a specialty above to view matching rows.
    </div>
    """,
    unsafe_allow_html=True
)

    st.markdown('</div>', unsafe_allow_html=True)

# Home Page with animated cards
def home_page():
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">🏥 Sattigeri Multispecialty Hospital</div>
        <div class="hero-subtitle">Advanced Healthcare Management System</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistics Cards
    stats = get_statistics()
    st.markdown("### 📊 Hospital Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 3rem;">🏥</div>
            <div class="stat-number">{stats['patients']}</div>
            <div class="stat-label">Current Patients</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 3rem;">📅</div>
            <div class="stat-number">{stats['appointments']}</div>
            <div class="stat-label">Appointments</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 3rem;">👨‍⚕️</div>
            <div class="stat-number">{stats['doctors']}</div>
            <div class="stat-label">Specialist Doctors</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div style="font-size: 3rem;">✅</div>
            <div class="stat-number">{stats['discharged']}</div>
            <div class="stat-label">Discharged</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Services Section
    st.markdown("### 🌟 Our Services")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="service-icon">🆕</div>
            <h3 style="color:black">New Patient Registration</h3>
            <p style="color:black">Quick and secure patient registration with OTP verification. Get admitted in minutes with our streamlined process.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <div class="service-icon">👨‍⚕️</div>
            <h3 style="color:black">Specialist Consultations</h3>
            <p style="color:black">Book appointments with our team of experienced specialists across various medical fields.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="service-icon">👥</div>
            <h3 style="color:black">Visitor Management</h3>
            <p style="color:black">Schedule visits to meet admitted patients with proper verification and time slots.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <div class="service-icon">📋</div>
            <h3 style="color:black">Records Management</h3>
            <p style="color:black">Comprehensive patient records system with easy access to medical history and documents.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # How to Use Section
    st.markdown("### 📌 How to Use the System")
    st.markdown("""
    <div class="info-box">
        <strong>Step 1:</strong> Select a service from the sidebar navigation menu<br><br>
        <strong>Step 2:</strong> Fill in the required information in the forms<br><br>
        <strong>Step 3:</strong> Follow the on-screen instructions for verification<br><br>
        <strong>Step 4:</strong> Receive confirmation and details of your request
    </div>
    """, unsafe_allow_html=True)
    
    # Features Grid
    st.markdown("### ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 1rem;">🔒</div>
            <h4 style="color:black">Secure & Private</h4>
            <p style="color:black">Your data is protected with encryption and OTP verification</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 1rem;">⚡</div>
            <h4 style="color:black">Fast & Efficient</h4>
            <p style="color:black">Quick processing and real-time updates for all services</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 1rem;">📱</div>
            <h4 style="color:black">Easy to Use</h4>
            <p style="color:black">Intuitive interface designed for everyone</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Contact Section
    st.markdown("### 📞 Contact & Support")
    st.markdown("""
    <div class="info-box">
        <strong>📧 Email:</strong> sattigeriandsonspvtltd@gmail.com<br>
        <strong>🚨 Emergency:</strong> 108<br>
        <strong>⏰ Operating Hours:</strong> 24/7 Emergency Services<br>
        <strong>📍 Address:</strong> Sattigeri Multispecialty Hospital, Healthcare District
    </div>
    """, unsafe_allow_html=True)

# Main App
def main():
    # Sidebar with enhanced styling
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem; color: white;">
            <div style="font-size: 4rem; margin-bottom: 0.5rem;">🏥</div>
            <h2 style="color: white; margin: 0;">Sattigeri Hospital</h2>
            <p style="opacity: 0.9; margin-top: 0.5rem;">Patient Management System</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("<h3 style='color: white; text-align: center;'>📋 Navigation</h3>", unsafe_allow_html=True)
        
        menu_options = [
            "🏠 Home",
            "🆕 New Patient Registration",
            "👥 Book Visitor Appointment",
            "👨‍⚕️ Book Specialist Appointment",
            "👋 Patient Discharge",
            "📋 View Records",
            "🔎 Filter Allocation by Specialty"
        ]
        
        choice = st.radio("", menu_options, label_visibility="collapsed")
        
        st.markdown("---")
        st.markdown("""
        <div style="color: white; padding: 1rem; background: rgba(255,255,255,0.1); border-radius: 10px;">
            <h4 style="color: white; margin-top: 0;">🆘 Emergency Contact</h4>
            <p style="margin: 0.5rem 0;"><strong>📞 Dial:</strong> 108</p>
            <p style="margin: 0.5rem 0;"><strong>📧 Email:</strong> sattigeriandsonspvtltd@gmail.com</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center; color: white; opacity: 0.8; font-size: 0.9rem;">
            <p>© 2025 Sattigeri Hospital<br>All Rights Reserved</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main Content Area
    if choice == "🏠 Home":
        home_page()
        
    elif choice == "🆕 New Patient Registration":
        new_patient_registration()
        
    elif choice == "👥 Book Visitor Appointment":
        book_visitor_appointment()
        
    elif choice == "👨‍⚕️ Book Specialist Appointment":
        book_specialist_appointment()
        
    elif choice == "👋 Patient Discharge":
        patient_discharge()
        
    elif choice == "📋 View Records":
        view_patient_records()

    elif choice == "🔎 Filter Allocation by Specialty":
        filter_allocation_by_specialty()

if __name__ == "__main__":
    main()