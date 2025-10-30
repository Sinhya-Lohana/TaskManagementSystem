import tkinter as tk
from tkinter import messagebox
from db_config import connect_to_db
import task_entry as task_entry_screen
            
def get_or_create_user(name):
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT UserID FROM Users WHERE UserName = ?", name)
            row = cursor.fetchone()
            if row:
                return row[0]
            else:
                cursor.execute("INSERT INTO Users (UserName) VALUES (?)", name)
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print("❌ Database error:", e)
        finally:
            conn.close()
    return None

def start_app():
    username = entry.get().strip()
    if username == "":
        messagebox.showwarning("Input Error", "Please enter your name.")
        return

    user_id = get_or_create_user(username)
    if user_id:
        root.destroy()
        task_entry_screen.open_task_entry_screen(user_id)

# GUI Setup
root = tk.Tk()
root.title("Task Management System - Welcome")
root.configure(bg="#e8f0fe")
root.state('zoomed')  # Open in full screen

# Main container frame
main_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="solid")
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# Title
tk.Label(main_frame, text="🌟 Welcome to the Task Management System 🌟",
         font=("Helvetica", 34, "bold"), bg="#ffffff", fg="#1a237e", wraplength=900, justify="center").pack(pady=(40, 30))

# Prompt
tk.Label(main_frame, text="Please enter your name to begin:",
         font=("Helvetica", 20), bg="#ffffff", fg="#333").pack(pady=(0, 20))

# Name Entry
entry = tk.Entry(main_frame, font=("Helvetica", 22), justify="center", width=30, bd=3, relief="groove")
entry.pack(pady=10)

# Continue Button
tk.Button(main_frame, text="🚀 Continue", font=("Helvetica", 20, "bold"),
          bg="#4CAF50", fg="white", width=20, height=2,
          activebackground="#45a049", command=start_app).pack(pady=40)

# Padding & Dimensions
main_frame.configure(padx=100, pady=60)

root.mainloop()
