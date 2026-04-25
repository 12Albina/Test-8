import tkinter as tk
from tkinter import messagebox


def generate_table():
    # Очищаем предыдущую таблицу, если она была
    for widget in table_frame.winfo_children():
        widget.destroy()

    try:
        n = int(entry.get())
        if n <= 0:
            raise ValueError

        # Создаем таблицу с помощью Grid
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                value = i * j
                # Создаем ячейку
                label = tk.Label(
                    table_frame,
                    text=str(value),
                    borderwidth=1,
                    relief="solid",
                    width=5,
                    height=2
                )
                label.grid(row=i, column=j, sticky="nsew")

    except ValueError:
        messagebox.showerror("Ошибка", "Введите целое положительное число")


# Настройка главного окна
root = tk.Tk()
root.title("Таблица умножения")

# Интерфейс ввода
input_frame = tk.Frame(root, pady=10)
input_frame.pack()

tk.Label(input_frame, text="Введите N:").pack(side=tk.LEFT)
entry = tk.Entry(input_frame, width=10)
entry.pack(side=tk.LEFT, padx=5)
btn = tk.Button(input_frame, text="Построить", command=generate_table)
btn.pack(side=tk.LEFT)

# Фрейм для самой таблицы
table_frame = tk.Frame(root, padx=10, pady=10)
table_frame.pack()

root.mainloop()
