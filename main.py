import tkinter as tk
from tkinter import messagebox, filedialog
import matplotlib.pyplot as plt
import logic


class ShakerSortApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Лабораторна робота №2")
        self.root.geometry("450x520")

        tk.Label(root, text="Сортування за Шейкером", font=("Arial", 14, "bold"), fg="darkblue").pack(pady=10)

        tk.Label(root, text="Сизоненко Артем Олександрович", font=("Arial", 11, "bold")).pack()
        tk.Label(root, text="Група: ІО-45", font=("Arial", 11)).pack()
        tk.Label(root, text="Варіант: 15", font=("Arial", 11)).pack(pady=(0, 10))

        tk.Label(root, text="Теоретична складність: O(n²)").pack()

        tk.Label(root, text="\nВведіть масив чисел через пробіл:", font=("Arial", 10, "bold")).pack()
        self.entry_arr = tk.Entry(root, width=50)
        self.entry_arr.pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Сортувати", width=15, command=self.sort_manual).pack(side="left", padx=5)
        tk.Button(btn_frame, text="З файлу", width=15, command=self.load_file).pack(side="left", padx=5)

        self.res_lbl = tk.Label(root, text="Результат: -", wraplength=400, justify="center")
        self.res_lbl.pack(pady=10)

        self.metrics_lbl = tk.Label(root, text="Час: - | Операцій: -", fg="gray")
        self.metrics_lbl.pack()

        tk.Frame(root, height=2, bd=1, relief="sunken").pack(fill="x", pady=15)

        tk.Label(root, text="Дослідження складності алгоритму", font=("Arial", 12, "bold")).pack()
        tk.Label(root, text="Буде згенеровано 10 масивів (від 1000 до 10000 елементів)").pack(pady=5)

        tk.Button(root, text="Провести дослідження та побудувати графіки",
                  width=40, bg="lightblue", font=("Arial", 10, "bold"),
                  command=self.run_research).pack(pady=10)

    def sort_manual(self):
        try:
            raw_data = self.entry_arr.get().split()
            if not raw_data:
                raise ValueError("Масив порожній")
            arr = [int(x) for x in raw_data]

            sorted_arr, exec_time, ops = logic.shaker_sort_with_metrics(arr)

            self.res_lbl.config(text=f"Результат: {sorted_arr}")
            self.metrics_lbl.config(text=f"Час: {exec_time:.6f} с | Операцій: {ops}")
        except Exception as e:
            messagebox.showerror("Помилка", f"Некоректні дані: {e}")

    def load_file(self):
        path = filedialog.askopenfilename(filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
        if path:
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    data = f.read().split()
                    self.entry_arr.delete(0, tk.END)
                    self.entry_arr.insert(0, " ".join(data))
            except Exception as e:
                messagebox.showerror("Помилка файлу", str(e))

    def run_research(self):
        messagebox.showinfo("Дослідження",
                            "Запуск сортування 10 масивів.\nЦе може зайняти до 10-15 секунд. Натисніть OK.")

        sizes, arrays = logic.generate_test_arrays(start_size=1000, step=1000, count=10)
        times = []
        operations = []

        for arr in arrays:
            _, t, ops = logic.shaker_sort_with_metrics(arr)
            times.append(t)
            operations.append(ops)

        self.plot_graphs(sizes, times, operations)

    def plot_graphs(self, sizes, times, operations):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        fig.canvas.manager.set_window_title('Результати дослідження складності')

        theoretical_ops = [n ** 2 for n in sizes]
        scale_ops = operations[-1] / theoretical_ops[-1] if theoretical_ops[-1] > 0 else 1
        scaled_theoretical_ops = [val * scale_ops for val in theoretical_ops]

        scale_time = times[-1] / theoretical_ops[-1] if theoretical_ops[-1] > 0 else 1
        scaled_theoretical_times = [val * scale_time for val in theoretical_ops]

        ax1.plot(sizes, times, marker='o', color='blue', label='Практичний час')
        ax1.plot(sizes, scaled_theoretical_times, linestyle='--', color='red', label='Теоретична крива O(n²)')
        ax1.set_title("Часова складність")
        ax1.set_xlabel("Розмір масиву (n)")
        ax1.set_ylabel("Час виконання (секунди)")
        ax1.legend()
        ax1.grid(True)

        ax2.plot(sizes, operations, marker='o', color='green', label='Практичні операції')
        ax2.plot(sizes, scaled_theoretical_ops, linestyle='--', color='red', label='Теоретична крива O(n²)')
        ax2.set_title("Обчислювальна складність (кількість операцій)")
        ax2.set_xlabel("Розмір масиву (n)")
        ax2.set_ylabel("Кількість порівнянь та обмінів")
        ax2.legend()
        ax2.grid(True)

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = ShakerSortApp(root)
    root.mainloop()