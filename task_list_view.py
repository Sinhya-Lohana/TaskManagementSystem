import tkinter as tk
from tkinter import ttk, messagebox
from db_config import connect_to_db
from task_completion import open_task_completion_screen

def open_task_list(user_id):
    window = tk.Tk()
    window.title("📋 Your Task List")
    window.state('zoomed')
    window.configure(bg="#e3f2fd")

    # Header
    header = tk.Label(window, text="📝 Your Task List", font=("Helvetica", 34, "bold"),
                      bg="#e3f2fd", fg="#0d47a1")
    header.pack(pady=(30, 10))

    # === Content Frame ===
    main_frame = tk.Frame(window, bg="#e3f2fd")
    main_frame.pack(fill="both", expand=True, padx=40)

    # Treeview frame (CENTER part)
    tree_frame = tk.Frame(main_frame, bg="#ffffff", bd=4, relief="ridge")
    tree_frame.pack(fill="both", expand=True)

    # Treeview styles
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview.Heading", font=("Helvetica", 15, "bold"),
                    background="#bbdefb", foreground="#0d47a1")
    style.configure("Treeview", font=("Helvetica", 13), rowheight=28,
                    background="white", fieldbackground="white")

    tree = ttk.Treeview(tree_frame, columns=("Task", "Priority", "Completed"), show="headings", height=16)
    tree.heading("Task", text="🗒 Task Description")
    tree.heading("Priority", text="⭐ Priority")
    tree.heading("Completed", text="✔️ Ticked")

    tree.column("Task", width=600)
    tree.column("Priority", width=140, anchor="center")
    tree.column("Completed", width=120, anchor="center")

    vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=vsb.set)
    vsb.pack(side="right", fill="y")
    tree.pack(fill="both", expand=True)

    task_check_status = {}

    # Load tasks
    conn = connect_to_db()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT TaskID, TaskDescription, PriorityLevel
                FROM Tasks
                WHERE UserID = ? AND IsCompleted = 0
                ORDER BY 
                    CASE PriorityLevel
                        WHEN 'High' THEN 1
                        WHEN 'Medium' THEN 2
                        WHEN 'Low' THEN 3
                        ELSE 4
                    END
            """, (user_id,))
            rows = cursor.fetchall()
            for row in rows:
                task_id, desc, priority = row
                task_check_status[task_id] = False
                tree.insert("", "end", iid=task_id, values=(desc, priority, "❌"))
        except Exception as e:
            print("❌ Failed to load tasks:", e)
        finally:
            conn.close()

    def on_tree_click(event):
        item = tree.identify_row(event.y)
        if item:
            task_id = int(item)
            task_check_status[task_id] = not task_check_status[task_id]
            status = "✅" if task_check_status[task_id] else "❌"
            values = tree.item(item, "values")
            tree.item(item, values=(values[0], values[1], status))

    tree.bind("<ButtonRelease-1>", on_tree_click)

    def mark_all_completed():
        if not task_check_status:
            messagebox.showinfo("Info", "No tasks to complete.")
            return
        if not all(task_check_status.values()):
            messagebox.showwarning("Incomplete", "Please tick all tasks before marking them completed.")
            return

        conn = connect_to_db()
        if not conn:
            messagebox.showerror("DB Error", "Could not connect to the database.")
            return

        try:
            cursor = conn.cursor()
            for task_id, ticked in task_check_status.items():
                if ticked:
                    values = tree.item(task_id, "values")
                    desc, priority = values[0], values[1]

                    cursor.execute("UPDATE Tasks SET IsCompleted = 1 WHERE TaskID = ?", (task_id,))
                    cursor.execute("""
                        INSERT INTO TaskHistory (UserID, TaskDescription, CompletedOn, PriorityLevel)
                        VALUES (?, ?, GETDATE(), ?)
                    """, (user_id, desc, priority))
            conn.commit()
            window.destroy()
            open_task_completion_screen(user_id)

        except Exception as e:
            print("❌ Error updating tasks:", e)
            messagebox.showerror("Database Error", "Could not complete all tasks.")
        finally:
            conn.close()

    # === Footer Button Frame ===
    footer_frame = tk.Frame(window, bg="#e3f2fd")
    footer_frame.pack(pady=(10, 30))

    complete_btn = tk.Button(footer_frame, text="✅ Mark All as Completed",
                             font=("Helvetica", 17, "bold"),
                             bg="#43a047", fg="white",
                             padx=30, pady=12,
                             activebackground="#2e7d32", activeforeground="white",
                             cursor="hand2", command=mark_all_completed)
    complete_btn.pack()

    window.mainloop()
