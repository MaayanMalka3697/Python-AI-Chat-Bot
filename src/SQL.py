
#pyodbc==4.0.30



import pyodbc


# חיבור למסד הנתונים ב-SQL Server
def connect_to_db():
    conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                          'SERVER=your_server_name;'
                          'DATABASE=your_db_name;'
                          'UID=your_username;'
                          'PWD=your_password')
    return conn


# הוספה למסד נתונים
def add_item(name, age):
    conn = connect_to_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", (name, age))
    conn.commit()  # מחייב את השינויים במסד הנתונים

    conn.close()


# קבלה של נתונים
def get_items():
    conn = connect_to_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()  # מחזיר את כל השורות
    for row in rows:
        print(row)

    conn.close()


# עדכון פריט
def update_item(user_id, name, age):
    conn = connect_to_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE users SET name = ?, age = ? WHERE id = ?", (name, age, user_id))
    conn.commit()

    conn.close()


# מחיקת פריט
def delete_item(user_id):
    conn = connect_to_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()

    conn.close()


# דוגמת יצירת טבלה אם אין
def create_table():
    conn = connect_to_db()
    cursor = conn.cursor()

    cursor.execute('''IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='users' AND xtype='U')
                        CREATE TABLE users (
                            id INT PRIMARY KEY IDENTITY(1,1),
                            name NVARCHAR(100),
                            age INT)''')

    conn.commit()
    conn.close()


# שימוש בדוגמה:
create_table()  # יצירת הטבלה אם היא לא קיימת

# הוספת פריטים לדוגמה
add_item("Alice", 30)
add_item("Bob", 25)

# הצגת כל הנתונים
print("All items:")
get_items()

# עדכון פריט
update_item(1, "Alicia", 31)

# מחיקת פריט
delete_item(2)

# הצגת הנתונים לאחר העדכון והמחיקה
print("Updated items:")
get_items()
