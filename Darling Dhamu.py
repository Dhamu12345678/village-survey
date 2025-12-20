
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🏡 Village Survey Report")

if "data" not in st.session_state:
    st.session_state.data = []

with st.form("survey_form"):
    st.subheader("Enter Survey Details")
    # Use explicit inputs (number_input for numeric fields) to avoid conversion errors
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, max_value=120, value=0, step=1, format="%d")
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    education = st.selectbox("Education", ["None", "Primary", "High School", "College"])
    occupation = st.text_input("Occupation")
    income = st.number_input("Income", min_value=0, value=0, step=1, format="%d")
    health = st.selectbox("Health", ["Good", "Average", "Poor"])
    water = st.selectbox("Water Access", ["Yes", "No"])
    electricity = st.selectbox("Electricity Access", ["Yes", "No"])

    person = {
        "Name": name,
        "Age": int(age),
        "Gender": gender,
        "Education": education,
        "Occupation": occupation,
        "Income": int(income),
        "Health": health,
        "Water": water,
        "Electricity": electricity,
    }

    submitted = st.form_submit_button("Add Entry")
    if submitted:
        st.session_state.data.append(person)
        st.success("Entry added!")

if st.session_state.data:
    try:
        df = pd.DataFrame(st.session_state.data)

        # Safely coerce numeric columns and fill missing values
        df["Income"] = pd.to_numeric(df["Income"], errors="coerce").fillna(0).astype(int)
        df["Age"] = pd.to_numeric(df["Age"], errors="coerce").fillna(0).astype(int)

        st.subheader("📊 Survey Summary")
        st.write("Total People:", len(df))
        st.write("Average Income:", df["Income"].mean())
        st.write("Education Levels:")
        st.write(df["Education"].value_counts())
        st.write("Health Status:")
        st.write(df["Health"].value_counts())

        st.subheader("📈 Education Level Chart")
        fig, ax = plt.subplots()
        df["Education"].value_counts().plot(kind="bar", ax=ax)
        st.pyplot(fig)

        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, file_name="village_survey.csv", mime="text/csv")
    except Exception as e:
        st.error(f"Error processing data: {e}")
