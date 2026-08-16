
import streamlit as st
import requests
import pandas as pd


BACKEND_URL = "http://backend:7860"

st.title("SuperKart - Sales Prediction") #Complete the code to define the title of the app.

# Input fields for product and store data
Product_Weight = st.number_input("Product Weight", min_value=0.0, value=12.66)
Product_Sugar_Content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
Product_Allocated_Area = st.number("Product Allocated Area", min_value=0.0, value=0.5) #Complete the code to define the UI element for Product_Allocated_Area
Product_MRP = st.number_input("Product MRP", min_value=0.1, value=999.99) #Complete the code to define the UI element for Product_MRP
Store_Size = st.selectbox("Store Size",["Low", "Medium", "High"]) #Complete the code to define the UI element for Store_Size
Store_Location_City_Type = st.selectbox("Store Location City Type",["Tier 1", "Tier 2", "Tier 3"]) #Complete the code to define the UI element for Store_Location_City_Type
Store_Type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Departmental Store", "Food Mart"]) #Complete the code to define the UI element for Store_Type
Product_Id_char = st.selectbox("Product ID", ["DR", "FD", "NC"]) #Complete the code to define the UI element for Product_Id_char
Store_Age_Years = st.number_input("Store Age", min_value=0, value=2026) #Complete the code to define the UI element for Store_Age_Years
Product_Type_Category = st.selectbox("Product Type Category",["Perishables", "Non Persishables"]) #Complete the code to define the UI element for Product_Type_Category

#Create JSON payload
product_data = {
    "Product_Weight": Product_Weight,
    "Product_Sugar_Content": Product_Sugar_Content,
    "Product_Allocated_Area": Product_Allocated_Area,
    "Product_MRP": Product_MRP,
    "Store_Size": Store_Size,
    "Store_Location_City_Type": Store_Location_City_Type,
    "Store_Type": Store_Type,
    "Product_Id_char": Product_Id_char,
    "Store_Age_Years": Store_Age_Years,
    "Product_Type_Category": Product_Type_Category
}

#Single Prediction of Sales
if st.button("Predict", type='primary'):
    response = requests.post(f"{BACKEND_URL}/v1/predict",json=product_data)

    if response.status_code == 200:
        result = response.json()
        predicted_sales = result["Sales"]
        st.write(f"Predicted Product Store Sales Total: ₹{predicted_sales:.2f}")
    else:
        st.error("Error in API request")
