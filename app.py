import joblib

pipeline = joblib.load('laptop_price_pipeline.joblib')

print("Model pipeline loaded successfully into app.py")
import pandas as pd

def predict_price(Company, TypeName, Inches, Ram, OpSys, Weight, SSD_GB, HDD_GB, Flash_Storage_GB, Hybrid_Storage_GB, X_res, Y_res, Touchscreen, IPS_Panel, Cpu_Brand, Cpu_Name, Gpu_Brand, Gpu_Name):
    # Create a DataFrame from the input parameters
    input_data = pd.DataFrame([[Company, TypeName, Inches, Ram, OpSys, Weight, SSD_GB, HDD_GB, Flash_Storage_GB, Hybrid_Storage_GB, X_res, Y_res, Touchscreen, IPS_Panel, Cpu_Brand, Cpu_Name, Gpu_Brand, Gpu_Name]],
                                columns=['Company', 'TypeName', 'Inches', 'Ram', 'OpSys', 'Weight', 'SSD_GB', 'HDD_GB', 'Flash_Storage_GB', 'Hybrid_Storage_GB', 'X_res', 'Y_res', 'Touchscreen', 'IPS_Panel', 'Cpu_Brand', 'Cpu_Name', 'Gpu_Brand', 'Gpu_Name'])

    # Predict the price using the loaded pipeline
    predicted_price = pipeline.predict(input_data)[0]

    return predicted_price

print("Prediction function added to app.py")
import streamlit as st

st.title('Laptop Price Predictor')

# Input widgets for features
# Categorical features
company = st.selectbox('Company', sorted(df['Company'].unique()))
type_name = st.selectbox('Type Name', sorted(df['TypeName'].unique()))
opsys = st.selectbox('Operating System', sorted(df['OpSys'].unique()))
cpu_brand = st.selectbox('CPU Brand', sorted(df['Cpu_Brand'].unique()))
cpu_name = st.selectbox('CPU Name', sorted(df['Cpu_Name'].unique()))
gpu_brand = st.selectbox('GPU Brand', sorted(df['Gpu_Brand'].unique()))
gpu_name = st.selectbox('GPU Name', sorted(df['Gpu_Name'].unique()))

# Numerical features
inches = st.number_input('Inches', min_value=float(df['Inches'].min()), max_value=float(df['Inches'].max()), value=float(df['Inches'].mean()))
ram = st.selectbox('RAM (GB)', sorted(df['Ram'].unique()))
weight = st.number_input('Weight (kg)', min_value=float(df['Weight'].min()), max_value=float(df['Weight'].max()), value=float(df['Weight'].mean()))

ssd_gb = st.number_input('SSD (GB)', min_value=0, max_value=int(df['SSD_GB'].max()), value=int(df['SSD_GB'].mean()))
hdd_gb = st.number_input('HDD (GB)', min_value=0, max_value=int(df['HDD_GB'].max()), value=int(df['HDD_GB'].mean()))
flash_storage_gb = st.number_input('Flash Storage (GB)', min_value=0, max_value=int(df['Flash_Storage_GB'].max()), value=int(df['Flash_Storage_GB'].mean()))
hybrid_storage_gb = st.number_input('Hybrid Storage (GB)', min_value=0, max_value=int(df['Hybrid_Storage_GB'].max()), value=int(df['Hybrid_Storage_GB'].mean()))

x_res = st.number_input('X Resolution', min_value=int(df['X_res'].min()), max_value=int(df['X_res'].max()), value=int(df['X_res'].mean()))
y_res = st.number_input('Y Resolution', min_value=int(df['Y_res'].min()), max_value=int(df['Y_res'].max()), value=int(df['Y_res'].mean()))

# Binary features
touchscreen_input = st.selectbox('Touchscreen', ['No', 'Yes'])
touchscreen = 1 if touchscreen_input == 'Yes' else 0

ips_panel_input = st.selectbox('IPS Panel', ['No', 'Yes'])
ips_panel = 1 if ips_panel_input == 'Yes' else 0

# Predict button
if st.button('Predict Price'):
    predicted_price = predict_price(
        Company=company, TypeName=type_name, Inches=inches, Ram=ram, OpSys=opsys,
        Weight=weight, SSD_GB=ssd_gb, HDD_GB=hdd_gb, Flash_Storage_GB=flash_storage_gb,
        Hybrid_Storage_GB=hybrid_storage_gb, X_res=x_res, Y_res=y_res,
        Touchscreen=touchscreen, IPS_Panel=ips_panel, Cpu_Brand=cpu_brand,
        Cpu_Name=cpu_name, Gpu_Brand=gpu_brand, Gpu_Name=gpu_name
    )
    st.success(f'The predicted laptop price is: \u20B9{predicted_price:,.2f}')
