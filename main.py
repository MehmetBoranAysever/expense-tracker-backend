import sqlite3

def get_connection():
    return sqlite3.connect("expenses.db")


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def add_expense(title, amount, category):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)",
        (title, amount, category)
    )
    conn.commit()
    conn.close()
    print(f"Veritabanına eklendi: {title} - {amount} TL ({category})")


def get_all_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, amount, category FROM expenses")
    rows = cursor.fetchall()
    conn.close()

    print("Veritabanındaki kayıtlar: ")
    for row in rows:
        print(row)


def calculate_total():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()
    conn.close()
    total = result[0] or 0
    print(f"Toplam harcama: {total} TL")


def filter_by_category(category):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, amount, category FROM expenses WHERE category = ?",
        (category,)
    )
    rows = cursor.fetchall()
    conn.close()
    print(f"'{category}' kategorisindeki harcamalar:")
    for row in rows:
        print(row)


def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )
    conn.commit()
    deleted_count = cursor.rowcount
    conn.close()

    if deleted_count > 0:
        print(f"ID {expense_id} olan harcama silindi. ")
    else:
        print(f"ID {expense_id} bulunamadı.")

def update_expense(expense_id, title, amount, category):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE expenses SET title = ?, amount = ?, category = ? WHERE id = ?",
        (title, amount, category, expense_id)
    )
    conn.commit()
    update_count = cursor.rowcount
    conn.close()

    if update_count >0:
        print(f"ID {expense_id} olan harcama güncellendi.")
    else:
        print(f"ID {expense_id} bulunamadı.")



init_db()
# add_expense("Öğle Yemeği", 120, "Yemek")
# add_expense("Kahve", 65, "İçecek")
#delete_expense(99)
#update_expense(2, "Kahve", 70, "İçecek")
#add_expense("Su", 10, "İçecek")
#delete_expense(3)
get_all_expenses() 
calculate_total()
filter_by_category("İçecek")

