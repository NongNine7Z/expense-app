import sqlite3

def create_table():
    db = sqlite3.connect("expenses.db")
    db.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        amount INTEGER NOT NULL)""")
    db.close()

create_table()

def add_expense(name, amount):
    db = sqlite3.connect("expenses.db")
    db.execute("INSERT INTO expenses (name, amount) VALUES (?, ?)", (name, amount))
    db.commit()
    db.close()

def list_expenses():
    db = sqlite3.connect("expenses.db")
    rows = db.execute("SELECT id, name, amount FROM expenses").fetchall()
    db.close()
    return rows

def delete_expense(id):
    db = sqlite3.connect("expenses.db")
    db.execute("DELETE FROM expenses WHERE id = ?", (id,))
    db.commit()
    db.close()

def update_expense(id, name, amount):
    db = sqlite3.connect("expenses.db")
    db.execute("UPDATE expenses SET name = ?, amount = ? WHERE id = ?", (name, amount, id))
    db.commit()
    db.close()