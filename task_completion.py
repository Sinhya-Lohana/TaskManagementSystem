import tkinter as tk
from tkinter import messagebox
from db_config import connect_to_db
import task_entry as task_entry_screen  # Restart task entry if user wants to continue

def open_task_completion_screen(user_id):
    window = tk.Tk()
    window.title("🎯 Task Completion")
    window.geometry("900x550")
    window.configure(bg="#f0f8ff")

    # Center Frame
    frame = tk.Frame(window, bg="#f0f8ff")
    frame.place(relx=0.5, rely=0.5, anchor="center")

    # Labels
    tk.Label(frame, text="✅ All Tasks Completed!", font=("Helvetica", 30, "bold"),
             bg="#f0f8ff", fg="#1a237e").pack(pady=(0, 30))

    tk.Label(frame, text="🎉 Great job! You've successfully completed all your tasks.",
             font=("Helvetica", 18), bg="#f0f8ff", fg="#333").pack(pady=10)

    # View completed tasks history
    def view_completed_tasks():
        conn = connect_to_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("""
                    SELECT TaskDescription, CompletedOn
                    FROM TaskHistory
                    WHERE UserID = ?
                    ORDER BY CompletedOn DESC
                """, (user_id,))
                rows = cursor.fetchall()
                if rows:
                    history_window = tk.Toplevel(window)
                    history_window.title("📜 Completed Tasks History")
                    history_window.geometry("700x450")
                    history_window.configure(bg="#ffffff")

                    tk.Label(history_window, text="🗂️ Your Completed Task History",
                             font=("Helvetica", 16, "bold"), bg="white").pack(pady=15)

                    history_listbox = tk.Listbox(history_window, width=85, height=15, font=("Helvetica", 11))
                    history_listbox.pack(padx=20, pady=10)

                    for row in rows:
                        task_desc, completed_on = row
                        history_listbox.insert(tk.END, f"• {task_desc}  →  Completed on: {completed_on}")

                    tk.Button(history_window, text="Close", font=("Helvetica", 12),
                              bg="#4CAF50", fg="white", command=history_window.destroy).pack(pady=10)
                else:
                    messagebox.showinfo("No Completed Tasks", "You don't have any completed tasks yet.")
            except Exception as e:
                print("❌ Failed to load completed tasks:", e)
                messagebox.showerror("Database Error", "Could not retrieve completed tasks.")
            finally:
                conn.close()

    # Restart tasks
    def start_new_tasks():
        window.destroy()
        task_entry_screen.open_task_entry_screen(user_id)

    # Exit app
    def exit_program():
        window.destroy()

    # Buttons Section
    btn_style = {"font": ("Helvetica", 14, "bold"), "width": 30, "height": 2}

    tk.Button(frame, text="📋 View Completed Task History", bg="#4CAF50", fg="white",
              command=view_completed_tasks, **btn_style).pack(pady=15)

    tk.Button(frame, text="🔁 Start New Day's Tasks", bg="#2196F3", fg="white",
              command=start_new_tasks, **btn_style).pack(pady=10)

    tk.Button(frame, text="❌ Exit", bg="#f44336", fg="white",
              command=exit_program, **btn_style).pack(pady=10)

    window.mainloop()
