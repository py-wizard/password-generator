import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

HISTORY_FILE = "password_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

def update_treeview():
    for item in tree.get_children():
        tree.delete(item)
    for row in history_list:
        tree.insert("", "end", values=(row["length"], row["password"]))

def generate_password():
    length = int(length_scale.get())
    
    # Проверка ограничений (на всякий случай)
    if length < 4 or length > 32:
        messagebox.showerror("Ошибка", "Длина пароля должна быть от 4 до 32 символов.")
        return

    chars = ""
    if use_digits.get():
        chars += string.digits
    if use_letters.get():
        chars += string.ascii_letters
    if use_specials.get():
        chars += string.punctuation

    if not chars:
        messagebox.showwarning("Внимание", "Выберите хотя бы один тип символов!")
        return

    password = "".join(random.choice(chars) for _ in range(length))
    result_entry.delete(0, tk.END)
    result_entry.insert(0, password)

    # Сохранение в историю (ограничим 10 последними)
    history_list.insert(0, {"length": length, "password": password})
    if len(history_list) > 10:
        history_list.pop()
    
    save_history(history_list)
    update_treeview()

# Создание главного окна
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x450")

history_list = load_history()

# Настройки длины
tk.Label(root, text="Длина пароля:").pack(pady=5)
length_scale = tk.Scale(root, from_=4, to=32, orient=tk.HORIZONTAL, length=200)
length_scale.set(12)
length_scale.pack()

# Настройки символов
use_digits = tk.BooleanVar(value=True)
use_letters = tk.BooleanVar(value=True)
use_specials = tk.BooleanVar(value=False)

tk.Checkbutton(root, text="Включать цифры (0-9)", variable=use_digits).pack(anchor="w", padx=120)
tk.Checkbutton(root, text="Включать буквы (a-z, A-Z)", variable=use_letters).pack(anchor="w", padx=120)
tk.Checkbutton(root, text="Включать спецсимволы (%@#*)", variable=use_specials).pack(anchor="w", padx=120)

# Кнопка и поле вывода
tk.Button(root, text="Сгенерировать", command=generate_password, bg="#4CAF50", fg="white").pack(pady=10)
result_entry = tk.Entry(root, font=("Helvetica", 12), width=30, justify="center")
result_entry.pack(pady=5)

# Таблица истории
tk.Label(root, text="История генераций (последние 10):").pack(pady=5)
columns = ("length", "password")
tree = ttk.Treeview(root, columns=columns, show="headings", height=5)
tree.heading("length", text="Длина")
tree.heading("password", text="Пароль")
tree.column("length", width=60, anchor="center")
tree.column("password", width=300)
tree.pack(pady=5, fill=tk.X, padx=20)

update_treeview()
root.mainloop()
