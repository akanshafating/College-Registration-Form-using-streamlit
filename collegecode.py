
import streamlit as st
import mysql.connector
import datetime


# --- DATABASE CONNECTION ---
def create_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",      # Change if using remote server
            user="root",           # Your MySQL username
            password="anand",  # Your MySQL password
            database="college"     # Database name
        )
        return conn
    except mysql.connector.Error as e:
        st.error(f"Database connection failed: {e}")
        return None

# --- CREATE TABLE IF NOT EXISTS ---
def create_table():
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255),
                email VARCHAR(255),
                phone VARCHAR(20),
                dob DATE,
                gender VARCHAR(10),
                course VARCHAR(50),
                year VARCHAR(20),
                skills VARCHAR(500),
                address TEXT
            )
        """)
        conn.commit() #connection establish
        cursor.close()
        conn.close()

# --- INSERT DATA ---
def insert_data(name, email, phone, dob, gender, course, year, skills, address):
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO students (name, email, phone, dob, gender, course, year, skills, address)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (name, email, phone, dob, gender, course, year, ",".join(skills), address))
        conn.commit()
        cursor.close()
        conn.close()


# --- STREAMLIT FORM ---
st.title("🎓 College Registration Form")

# Student Information
st.header("Personal Information")
name = st.text_input("Full Name")
email = st.text_input("Email Address")
phone = st.text_input("Phone Number")
dob = st.date_input(
    "Date of Birth",
    min_value=datetime.date(1950, 1, 1),
    max_value=datetime.date.today()
)


# Gender
gender = st.radio("Gender", ["Male", "Female", "Other"])

# Academic Details
st.header(" Academic Information")
course = st.selectbox("Select Course", ["B.Tech", "B.Sc", "B.Com", "BA", "MBA", "M.Tech", "M.Sc"])
year = st.selectbox("Select Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])

skills = st.multiselect("Select Skills", ["Python", "C", "C++", "Java", "SQL", "Machine Learning", "AI"])

# Address
st.header(" Address Information")
address = st.text_area("Enter your address")

# File Upload
marksheet = st.file_uploader("Upload Last Semester Marksheet (PDF/Image)", type=["pdf", "png", "jpg", "jpeg"])

# Create table first
create_table()

# Submit Button
if st.button("Submit Registration"):
    if name and email and phone:
        insert_data(name, email, phone, dob, gender, course, year, skills, address)
        st.success(f"✅ Registration Successful!\nWelcome {name}, you have registered for {course} ({year}).")
    else:
        st.error("⚠️ Please fill in all required fields (Name, Email, Phone).")
        