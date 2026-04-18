import streamlit as st
import pandas as pd
import pickle
import os

# ==============================
# BASE DIRECTORY
# ==============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==============================
# LOAD MODEL, SCALER, FEATURES
# ==============================
with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)
with open(os.path.join(BASE_DIR, "scaler.pkl"), "rb") as f:
    scaler = pickle.load(f)
with open(os.path.join(BASE_DIR, "features.pkl"), "rb") as f:
    features = pickle.load(f)

# ==============================
# CUSTOM STYLING
# ==============================
st.markdown(
    """
    <style>
    /* Centered Title */
    h1 {
        text-align: center;
        color: #2E86C1;
    }

    /* Light background for main content */
    .stApp {
        background-color: #f9f9f9;  /* very light gray */
    }

    /* Optional: style the sidebar */
    .css-1d391kg {
        background-color: #f0f0f0;  /* light gray sidebar */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ==============================
# APP TITLE (Centered)
# ==============================
st.markdown("<h1>AI-Powered Intrusion Detection System</h1>", unsafe_allow_html=True)

# ==============================
# SIDEBAR NAVIGATION
# ==============================
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Manual Prediction", "Batch Prediction"])

# ==============================
# DASHBOARD (Static Look Preserved)
# ==============================
if page == "Dashboard":
    st.header("📊 System Overview")

    st.write("**Model:** Random Forest")
    st.write("**Features Used:** 9")
    st.write("**System Status:** Active")

    st.subheader("Purpose")
    st.write(
        "This system detects malicious network traffic using Machine Learning. "
        "It classifies traffic into Normal or Attack based on CICIDS dataset patterns."
    )

# ==============================
# MANUAL PREDICTION
# ==============================
elif page == "Manual Prediction":
    st.header("🔍 Manual Network Traffic Analysis")
    st.write("Enter network feature values:")

    user_input = {}
    for feat in features:
        user_input[feat] = st.number_input(
            feat,
            min_value=0.0,
            max_value=1e6,
            value=100.0,   # sensible default instead of 0
            step=1.0
        )

    input_df = pd.DataFrame([user_input])
    X_scaled = scaler.transform(input_df)
    prediction = model.predict(X_scaled)[0]

    st.write("### Prediction Result:")
    st.write("🚨 Attack Detected!" if prediction == 1 else "✅ Normal Traffic")

# ==============================
# BATCH PREDICTION
# ==============================
elif page == "Batch Prediction":
    st.header("📂 Batch Network Traffic Analysis")

    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data Preview")
        st.write(df.head())

        # Align columns with training features
        df = df[features]

        # Scale and predict
        X_scaled = scaler.transform(df)
        predictions = model.predict(X_scaled)

        df["Prediction"] = predictions

        st.success("✅ Prediction completed successfully!")
        st.write(df.head(20))

        # Download results
        csv_download = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Results",
            data=csv_download,
            file_name="batch_predictions.csv",
            mime="text/csv"
        )
