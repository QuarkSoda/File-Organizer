import customtkinter as ctk
from tkinter import filedialog
from organizer import organize_directory
from pathlib import Path
import sys
import os

def resource_path(relative_path):
    """Get correct path whether running as .py or as a bundled .exe"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


app = ctk.CTk()

app = ctk.CTk()

app.title("File Organizer")
app.iconbitmap(resource_path("organizericon.ico"))

#app.iconbitmap("organizericon.ico")


window_width = 600
window_height = 400

screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2

app.geometry(f"{window_width}x{window_height}+{x}+{y}")

title_label = ctk.CTkLabel(
    app, 
    text="File Organizer", 
    font=ctk.CTkFont("Arial", 30)
)
title_label.pack(pady=10)

folder_section = ctk.CTkFrame(app, fg_color="transparent")
folder_section.pack(fill="x", pady=5, padx=10)

folder_label = ctk.CTkLabel(
    folder_section,
    text="Select Folder:",
    font=ctk.CTkFont("Arial", size=16, weight="bold")
)
folder_label.pack(anchor="w", pady=(0, 5))

folder_frame = ctk.CTkFrame(app)
folder_frame.pack(fill="x")

folder_entry = ctk.CTkEntry(folder_frame, placeholder_text= "Choose your Folder:...")
folder_entry.pack(side="left", fill="x", expand=True, padx=(10, 5), pady=5)

def browse_folder():
    folder = filedialog.askdirectory()

    if not folder:
        return
    folder_entry.delete(0, "end")
    folder_entry.insert(0, folder)

browse_button = ctk.CTkButton(
    folder_frame, 
    text="Browse", 
    command=browse_folder
)

browse_button.pack(side="right", padx=(5,10), pady=5)

def organize_files():
    folder = folder_entry.get()

    if not folder:
        status_label.configure(
            text="⚠ Please select a folder.",
            text_color="orange"
        )
        return

    success, message = organize_directory(Path(folder))

    if success:
        status_label.configure(
            text=f"✓ {message}",
            text_color="green"
        )
    else:
        status_label.configure(
            text=f"✗ {message}",
            text_color="red"
        )

organize_button = ctk.CTkButton(
    app, 
    text="Organize",
    command=organize_files
)
organize_button.pack(pady=20)

status_label = ctk.CTkLabel(
    app,
    text="Ready",
    font=ctk.CTkFont(size=16, weight="bold"),
    text_color="lightblue"
)
status_label.pack(pady=10)

app.mainloop()