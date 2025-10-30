import tkinter as tk
from PIL import Image, ImageTk
import task_manual as manual_screen
import task_auto as auto_screen

def open_task_entry_screen(user_id):
    window = tk.Tk()
    window.title("Task Entry Options")
    window.state('zoomed')  # Full screen

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    # Load and resize background image to screen size
    try:
        bg_image = Image.open("assets/background_entry.jpg")
        bg_image = bg_image.resize((screen_width, screen_height), Image.LANCZOS)
        bg_photo = ImageTk.PhotoImage(bg_image)

        background_label = tk.Label(window, image=bg_photo)
        background_label.image = bg_photo  # Prevent GC
        background_label.place(relx=0, rely=0, relwidth=1, relheight=1)
    except Exception as e:
        print("❌ Background image error:", e)

    # Transparent-style main frame
    frame = tk.Frame(window, bg="#ffffff", bd=2, relief="groove")
    frame.place(relx=0.5, rely=0.5, anchor="center")

    # Title Label
    label = tk.Label(
        frame,
        text="📝 How would you like to add your tasks?",
        font=("Helvetica", 28, "bold"),
        bg="#ffffff",
        fg="#1a237e",
        wraplength=800,
        justify="center"
    )
    label.pack(pady=(40, 30))

    # Manual Task Entry Button
    manual_btn = tk.Button(
        frame,
        text="✍️ Manual Task Entry",
        font=("Helvetica", 20, "bold"),
        width=30,
        height=2,
        bg="#1976D2",
        fg="white",
        activebackground="#1565C0",
        relief="raised",
        bd=3,
        command=lambda: [window.destroy(), manual_screen.open_manual_entry(user_id)]
    )
    manual_btn.pack(pady=20)

    # Auto-generate Tasks Button
    auto_btn = tk.Button(
        frame,
        text="⚙️ Auto-generate Tasks",
        font=("Helvetica", 20, "bold"),
        width=30,
        height=2,
        bg="#E64A19",
        fg="white",
        activebackground="#D84315",
        relief="raised",
        bd=3,
        command=lambda: [window.destroy(), auto_screen.generate_tasks(user_id)]
    )
    auto_btn.pack(pady=20)

    # Adjust padding and size of central frame
    frame.configure(padx=80, pady=60)

    window.mainloop()
