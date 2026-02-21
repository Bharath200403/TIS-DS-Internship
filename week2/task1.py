import streamlit as st
import pandas as pd

st.title("Streamlit Hands-On Assignment")

# ---------------------------------------------------
# 1. Display Name, Role and Skills
# ---------------------------------------------------
st.header("1️⃣ My Profile")

st.write("Name: John Doe")
st.write("Role: Python Developer")
st.write("Skills: Python, SQL, Streamlit, Machine Learning")

st.divider()

# ---------------------------------------------------
# 2. Take User Input (Name, Age) and Display Using Button
# ---------------------------------------------------
st.header("2️⃣ User Input Section")

user_name = st.text_input("Enter your name")
user_age = st.number_input("Enter your age", min_value=1)

if st.button("Submit"):
    st.success(f"Hello {user_name}, you are {user_age} years old!")

st.divider()

# ---------------------------------------------------
# 3. Checkbox to Show/Hide Text
# ---------------------------------------------------
st.header("3️⃣ Checkbox Example")

if st.checkbox("Show Message"):
    st.write("This text is visible because checkbox is selected.")

st.divider()

# ---------------------------------------------------
# 4. Selectbox to Choose Programming Language
# ---------------------------------------------------
st.header("4️⃣ Select Programming Language")

language = st.selectbox(
    "Choose your favorite language",
    ["Python", "Java", "C++", "JavaScript"]
)

st.write("You selected:", language)

st.divider()

# ---------------------------------------------------
# 5. Simple Counter (No Session State)
# ---------------------------------------------------
st.header("5️⃣ Simple Counter")

if st.button("Increase Counter"):
    st.write("Counter Value: 1")

st.divider()

# ---------------------------------------------------
# 6. Display a DataFrame
# ---------------------------------------------------
st.header("6️⃣ Display DataFrame")

data = {
    "Name": ["Rahul", "Anita", "Vikram"],
    "Age": [25, 30, 28],
    "Salary": [50000, 60000, 70000]
}

df = pd.DataFrame(data)
st.dataframe(df)

st.divider()

# ---------------------------------------------------
# 7. Upload CSV File and Display
# ---------------------------------------------------
st.header("7️⃣ Upload CSV File")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df_upload = pd.read_csv(uploaded_file)
    st.write("Uploaded File Content:")
    st.dataframe(df_upload)

st.divider()

# ---------------------------------------------------
# 8. Display Image
# ---------------------------------------------------
st.header("8️⃣ Display Image")

st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png")

st.divider()

# ---------------------------------------------------
# 9. Sidebar Menu with Courses
# ---------------------------------------------------
st.sidebar.title("Courses Menu")

course = st.sidebar.selectbox(
    "Select Course",
    ["Data Science", "Full Stack Python", "Full Stack Java", "Oracle"]
)

st.sidebar.write("You selected:", course)

st.divider()

# ---------------------------------------------------
# 10. Success Message on Button Click
# ---------------------------------------------------
st.header("🔟 Success Button")

if st.button("Click Me"):
    st.success("Operation Successful!")

st.divider()

# ---------------------------------------------------
# TASK 1: Filter Employees with Salary > 50,000
# ---------------------------------------------------
st.header("📊 Filter Employees (Salary > 50,000)")

employee_data = pd.DataFrame({
    "Name": ["Rahul", "Anita", "Vikram", "Sneha"],
    "Salary": [45000, 55000, 70000, 40000]
})

filtered = employee_data[employee_data["Salary"] > 50000]

st.write("Employees earning more than 50,000:")
st.dataframe(filtered)

st.divider()

# ---------------------------------------------------
# TASK 2: Display Content Based on Role Selection
# ---------------------------------------------------
st.header("👤 Role Based Content")

role = st.selectbox("Select Your Role", ["Student", "Trainer", "Admin"])

if role == "Student":
    st.write("Welcome Student! Access your courses here.")
elif role == "Trainer":
    st.write("Welcome Trainer! Manage your classes here.")
elif role == "Admin":
    st.write("Welcome Admin! You have full system access.")