import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox
import subprocess
import os

from dashboard.app import run_dashboard
from ai_model.predict_stock import predict_sales_trend
from ai_model.predict_depletion import predict_depletion_days


# نافذة Logs لعرض النتائج
def log(msg):
    log_window.insert(tk.END, msg + "\n")
    log_window.see(tk.END)


# ====== تشغيل Dashboard ======
def run_dashboard_gui():
    log("🚀 Launching Dashboard...")
    try:
        run_dashboard()
        log("✔ Dashboard started successfully.")
    except Exception as e:
        log(f"❌ Dashboard Error: {e}")


# ====== تشغيل AI ======
def run_ai_gui():
    log("🤖 Running AI Predictions...")
    try:
        predict_sales_trend()
        predict_depletion_days()
        log("✔ AI Predictions Completed.")
    except Exception as e:
        log(f"❌ AI Error: {e}")


# ====== تشغيل Power BI ======
def open_power_bi_gui():
    log("📊 Launching Power BI...")
    try:
        power_bi_path = r"C:\Program Files\Microsoft Power BI Desktop\bin\PBIDesktop.exe"
        report_path = r"C:\Users\admin\Smart-Inventory-System-AI\dashboard\SmartInventoryDashboard.pbix"

        if os.path.exists(power_bi_path) and os.path.exists(report_path):
            subprocess.Popen([power_bi_path, report_path])
            log("✔ Power BI is now open.")
        else:
            log("⚠️ Power BI path or report file not found.")
    except Exception as e:
        log(f"❌ Power BI Error: {e}")


# ====== تشغيل النظام كامل ======
def run_full_system_gui():
    log("🧠 Running Full System...")
    run_dashboard_gui()
    run_ai_gui()
    open_power_bi_gui()
    log("✔ Full System Completed.")


# ====== خروج ======
def exit_app():
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.destroy()


# ================= GUI ===================

root = tk.Tk()
root.title("Smart Inventory System - GUI")
root.geometry("900x600")
root.configure(bg="#f0f4f7")


# ====== عنوان ======
title = tk.Label(root, text="Smart Inventory System", font=("Arial", 22, "bold"), bg="#f0f4f7", fg="#0077cc")
title.pack(pady=10)


# ====== الأزرار ======
button_frame = tk.Frame(root, bg="#f0f4f7")
button_frame.pack(pady=10)

btn_dashboard = tk.Button(button_frame, text="Run Dashboard", font=("Arial", 14), width=20, command=run_dashboard_gui)
btn_dashboard.grid(row=0, column=0, padx=10, pady=5)

btn_ai = tk.Button(button_frame, text="Run AI Predictions", font=("Arial", 14), width=20, command=run_ai_gui)
btn_ai.grid(row=0, column=1, padx=10, pady=5)

btn_full = tk.Button(button_frame, text="Run Full System", font=("Arial", 14), width=20, command=run_full_system_gui)
btn_full.grid(row=1, column=0, padx=10, pady=5)

btn_powerbi = tk.Button(button_frame, text="Open Power BI", font=("Arial", 14), width=20, command=open_power_bi_gui)
btn_powerbi.grid(row=1, column=1, padx=10, pady=5)

btn_exit = tk.Button(button_frame, text="Exit System", font=("Arial", 14), width=20, command=exit_app, fg="white",
                     bg="#d9534f")
btn_exit.grid(row=2, column=0, columnspan=2, pady=10)


# ====== نافذة Logs ======
log_window = scrolledtext.ScrolledText(root, width=100, height=20, font=("Courier New", 10))
log_window.pack(padx=10, pady=10)

log("🧠 GUI Ready. Choose an action from the buttons above.")


# بدء الواجهة
root.mainloop()
