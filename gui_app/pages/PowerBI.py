import streamlit as st
import os
import subprocess
from utils.auth import auto_logout

# Auto Logout
auto_logout(max_minutes=10)

# Page protection
if "logged_in" not in st.session_state:
    st.switch_page("Login")

st.title("📊 Power BI Desktop Launcher")

# Full path to the Power BI report
PBIX_PATH = r"C:\Users\admin\Smart-Inventory-System-AI\dashboard\SmartInventoryDashboard.pbix"

st.write("Click the button below to open your Power BI report using Power BI Desktop.")

if st.button("🚀 Open Power BI Report"):
    if os.path.exists(PBIX_PATH):
        try:
            # Launch Power BI Desktop with the PBIX file
            subprocess.Popen([PBIX_PATH], shell=True)
            st.success("Power BI Desktop is opening your dashboard...")
        except Exception as e:
            st.error(f"Error launching Power BI: {str(e)}")
    else:
        st.error("❌ PBIX file not found. Please check the file path.")
