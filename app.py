import streamlit as st
import pandas as pd
import joblib

# -------------------- Page Configuration --------------------

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# -------------------- Load Model --------------------

model = joblib.load("car_price_prediction_model.pkl")

# -------------------- Title --------------------

st.title("🚗 Car Price Prediction")

st.write("""
Predict the estimated selling price of a used car based on its specifications
using a **Random Forest Regression** model.
""")

st.divider()

# -------------------- Input Fields --------------------

col1, col2 = st.columns(2)

with col1:
    year = st.text_input("Manufacturing Year", "2018")

    present_price = st.text_input(
        "Present Price (in Lakhs)",
        "8.5"
    )

    driven_kms = st.text_input(
        "Driven Kilometers",
        "35000"
    )

    owner = st.text_input(
        "Number of Previous Owners",
        "0"
    )

with col2:

    fuel_type = st.selectbox(
        "Fuel Type",
        ["Petrol", "Diesel", "CNG"]
    )

    selling_type = st.selectbox(
        "Seller Type",
        ["Dealer", "Individual"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )

# -------------------- Encoding --------------------

fuel_map = {
    "Petrol": 0,
    "Diesel": 1,
    "CNG": 2
}

seller_map = {
    "Dealer": 0,
    "Individual": 1
}

transmission_map = {
    "Manual": 0,
    "Automatic": 1
}

# -------------------- Prediction --------------------

if st.button("Predict Selling Price"):

    try:

        input_data = pd.DataFrame({
            "Year": [int(year)],
            "Present_Price": [float(present_price)],
            "Driven_kms": [int(driven_kms)],
            "Fuel_Type": [fuel_map[fuel_type]],
            "Selling_type": [seller_map[selling_type]],
            "Transmission": [transmission_map[transmission]],
            "Owner": [int(owner)]
        })

        prediction = model.predict(input_data)

        st.success(
            f"💰 Estimated Selling Price: ₹ {prediction[0]:.2f} Lakhs"
        )

    except ValueError:

        st.error(
            "⚠️ Please enter valid numeric values for Year, Present Price, Driven Kilometers, and Owner."
        )

# -------------------- Footer --------------------

st.divider()

st.caption("Developed using Streamlit, Scikit-learn, and Random Forest Regression")