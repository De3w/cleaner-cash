import os
import shutil
import customtkinter as ctk
from tkinter import messagebox
from pathlib import Path

# ==============================
# Config
# ==============================
FIVEM_PATH = Path(os.getenv("LOCALAPPDATA")) / "FiveM" / "FiveM.app"

FOLDERS_DEFAULT = [
    "cache",
    "logs",
    "crashes",
]

FOLDERS_DATA = [
    "data",
]

TEMP_PATH = Path(os.getenv("LOCALAPPDATA")) / "Temp"

# ==============================
# Function
# ==============================
def get_folder_size(path):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            if os.path.exists(fp):
                total_size += os.path.getsize(fp)
    return total_size

def clean_folders(include_data=False):
    total_deleted = 0
    target_folders = FOLDERS_DEFAULT.copy()
    if include_data:
        target_folders += FOLDERS_DATA

    for folder in target_folders:
        folder_path = FIVEM_PATH / folder
        if folder_path.exists():
            total_deleted += get_folder_size(folder_path)
            shutil.rmtree(folder_path, ignore_errors=True)

    # เคลียร์ Temp เพิ่ม
    if TEMP_PATH.exists():
        total_deleted += get_folder_size(TEMP_PATH)
        shutil.rmtree(TEMP_PATH, ignore_errors=True)

    return total_deleted

# ==============================
# GUI
# ==============================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("FiveM Anti-Lag Cleaner")
root.geometry("400x280")

include_data = ctk.BooleanVar(value=False)

title_label = ctk.CTkLabel(root, text="🧹 FiveM Anti-Lag Cleaner", font=("Segoe UI", 18, "bold"))
title_label.pack(pady=15)

checkbox = ctk.CTkCheckBox(root, text="Include 'data' folder", variable=include_data)
checkbox.pack(pady=10)

status_label = ctk.CTkLabel(root, text="Status: Ready", font=("Segoe UI", 13))
status_label.pack(pady=10)

size_label = ctk.CTkLabel(root, text="Cleaned: 0 MB", font=("Segoe UI", 13))
size_label.pack(pady=5)

def open_folder():
    os.startfile(FIVEM_PATH)

def start_clean():
    status_label.configure(text="Cleaning...", text_color="#FFD700")
    root.update_idletasks()

    try:
        deleted_bytes = clean_folders(include_data.get())
        deleted_mb = round(deleted_bytes / (1024 ** 2), 2)
        size_label.configure(text=f"Cleaned: {deleted_mb} MB")
        status_label.configure(text="✅ Cleaning complete!", text_color="#00FF7F")
        messagebox.showinfo("Complete", f"Deleted {deleted_mb} MB of files.")
    except Exception as e:
        status_label.configure(text="❌ Error", text_color="red")
        messagebox.showerror("Error", str(e))

clean_btn = ctk.CTkButton(root, text="Clean Now", command=start_clean)
clean_btn.pack(pady=15)

open_btn = ctk.CTkButton(root, text="Open Folder", command=open_folder)
open_btn.pack(pady=5)

root.mainloop()
