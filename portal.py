import streamlit as st
import pandas as pd
import datetime

# ------------------------------
# Dummy database (in memory)
# ------------------------------
if "amu_data" not in st.session_state:
    st.session_state.amu_data = pd.DataFrame(columns=["Date", "AnimalID", "Medicine", "Dosage", "WithdrawalPeriod", "Farmer"])

# ------------------------------
# Sidebar Navigation
# ------------------------------
st.sidebar.title("🐄 Digital Farm Management Portal")
page = st.sidebar.radio("Navigate", ["Login", "Farmer Dashboard", "Authority Dashboard"])

# ------------------------------
# Login Page
# ------------------------------
if page == "Login":
    st.title("🔐 Login")
    role = st.selectbox("Select Role", ["Farmer", "Veterinarian", "Authority"])
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        st.success(f"Welcome {role}: {username} ✅ (Prototype Login)")

# ------------------------------
# Farmer Dashboard
# ------------------------------
elif page == "Farmer Dashboard":
    st.title("👨‍🌾 Farmer Dashboard – Log Antimicrobial Usage")

    with st.form("amu_form"):
        animal_id = st.text_input("Animal ID")
        medicine = st.text_input("Medicine Used")
        dosage = st.text_input("Dosage (mg/ml)")
        withdrawal = st.number_input("Withdrawal Period (days)", min_value=0.0, step=0.5, format="%.1f")
        submit = st.form_submit_button("Submit Record")

    if submit:
        new_entry = {
            "Date": datetime.date.today(),
            "AnimalID": animal_id,
            "Medicine": medicine,
            "Dosage": dosage,
            "WithdrawalPeriod": withdrawal,
            "Farmer": "DemoFarmer"
        }
        st.session_state.amu_data = pd.concat([st.session_state.amu_data, pd.DataFrame([new_entry])], ignore_index=True)
        st.success("✅ Record added successfully!")

    st.subheader("📋 Your AMU Records")
    st.dataframe(st.session_state.amu_data)

# ------------------------------
# Authority Dashboard
# ------------------------------
elif page == "Authority Dashboard":
    st.title("📊 Authority Dashboard – AMU Monitoring")
    if not st.session_state.amu_data.empty:
        st.dataframe(st.session_state.amu_data)

        st.subheader("📈 Usage Statistics")
        st.bar_chart(st.session_state.amu_data["WithdrawalPeriod"])
    else:
        st.warning("No records available yet.")
