import customtkinter as ctk


app = ctk.CTk()

app.title("File Organizer")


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

browse_button = ctk.CTkButton(folder_frame, text="Browse",)
browse_button.pack(side="right", padx=(5,10), pady=5)

organize_button = ctk.CTkButton(app, text="Organize")
organize_button.pack(pady=20)

status_label = ctk.CTkLabel(app, text="Ready")
status_label.pack()

app.mainloop()