import pyodbc

def connect_to_db():
    try:
        connection = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=DESKTOP-PISMRDH\\SQLEXPRESS;'  # 👈 DOUBLE BACKSLASH HERE
            'DATABASE=TaskManagementDB;'
            'Trusted_Connection=yes;'
        )
        print("✅ Database connected successfully!")
        return connection
    except Exception as e:
        print("❌ Failed to connect to the database:", e)
        return None
