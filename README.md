# 🧠 Smart Inventory System for Supermarkets using AI

### 🎓 Graduation Project – University of Jordan  
**Department:** Computer Engineering  
**Supervisors:** DR. Fahed Jubair 
**Team Members:**  
- Riyad Sa'ed Abdullah  
- Almotasem Billah AlDaajeh  
- Mahmoud Rafat Nassar  

---

A full intelligent inventory management system built using:

- **Python (Streamlit GUI)**
- **AI Forecasting Model**
- **MySQL Database**
- **Electron Desktop App**
- **Power BI Integration**
- **Auto Logout + User Roles + Login Logs**

---

## 📁 Project Structure

Smart-Inventory-System-AI/
│
├── ai_model/ # AI forecasting engine (MovingAverage, LinearRegression etc.)
├── dashboard/ # Power BI files, analytics
├── data/ # Sample data (non-sensitive)
├── database/ # EMPTY (schema only)
│ └── database_schema.sql
├── gui_app/ # Streamlit GUI
├── electron_app/ # Desktop application using Electron
├── requirements.txt # Python dependencies
├── main.py # Launcher for the Streamlit app
└── README.md

---

## 🛠 Installation Guide (Windows)

### 1️⃣ Install Python 3.10  
https://www.python.org/downloads/

### 2️⃣ Install Node.js  
https://nodejs.org/

### 3️⃣ Create Virtual Environment
python -m venv venv310
venv310\Scripts\activate
pip install -r requirements.txt

### 4️⃣ Setup MySQL Database
Import the schema:
database/database_schema.sql
Run in MySQL Workbench or command line:
SOURCE database_schema.sql;

### 5️⃣ Run Streamlit App
streamlit run gui_app/Login.py

### 6️⃣ Run Desktop Version
cd electron_app
npm install
npm start

---

## 🔐 User Management  
- Admin can create/edit/delete users  
- Reset passwords (auto-generated strong passwords)  
- Login logs stored in MySQL  
- Auto Logout after inactivity  

---

## 📊 Power BI Integration  
Power BI reports load inside Streamlit (or via standalone viewer).

---

## ⚠ Security  
The real database, credentials, and sensitive files are **NOT uploaded**.  
Only schema is provided.

---

## 📄 License  
Private – Graduation Project (University of Jordan)




