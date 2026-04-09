import tkinter as tk
from tkinter import filedialog, messagebox
from rabin_cipher import encrypt, decrypt
from math_functions import is_prime


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rabin cryptosystem")
        self.center_window(450, 550)

        vcmd = (self.register(self.validate_digit), '%S')

        tk.Label(self, text="Параметр P (простое, %4==3):").pack(pady=5)
        self.ent_p = tk.Entry(self, validate='key', validatecommand=vcmd)
        self.ent_p.pack()

        tk.Label(self, text="Параметр Q (простое, %4==3):").pack(pady=5)
        self.ent_q = tk.Entry(self, validate='key', validatecommand=vcmd)
        self.ent_q.pack()

        tk.Label(self, text="Параметр B (должен быть < P*Q):").pack(pady=5)
        self.ent_b = tk.Entry(self, validate='key', validatecommand=vcmd)
        self.ent_b.pack()

        tk.Button(self, text="Зашифровать файл", command=self.encrypt).pack(pady=10)
        tk.Button(self, text="Расшифровать файл", command=self.decrypt).pack(pady=5)

        tk.Label(self, text="Содержимое:").pack(pady=10)
        self.txt_output = tk.Text(self, height=15, width=50)
        self.txt_output.pack(padx=10, pady=5)

    def center_window(self, width, height):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)

        self.geometry(f'{width}x{height}+{x}+{y}')

    def validate_digit(self, char):
        return char.isdigit()

    def get_params(self):
        try:
            p_val = self.ent_p.get()
            q_val = self.ent_q.get()
            b_val = self.ent_b.get()

            if not p_val or not q_val or not b_val:
                raise ValueError("Все поля должны быть заполнены")

            p, q, b = int(p_val), int(q_val), int(b_val)
            n = p * q

            if p == q:
                raise ValueError("P и Q должны быть разными простыми числами")
            if not (is_prime(p) and p % 4 == 3):
                raise ValueError("P должно быть простым и давать остаток 3 при делении на 4")
            if not (is_prime(q) and q % 4 == 3):
                raise ValueError("Q должно быть простым и давать остаток 3 при делении на 4")
            if n < 256:
                raise ValueError(f"N=P*Q={n} должно быть >= 256")
            if b >= n:
                raise ValueError(f"B должно быть меньше чем P*Q ({n})")

            return p, q, b, n
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            return None

    def encrypt(self):
        params = self.get_params()
        if not params: return
        p, q, b, n = params
        path = filedialog.askopenfilename()
        if path:
            with open(path, "rb") as f:
                data = f.read()
            res = encrypt(data, b, n)
            self.display(res, is_encrypted=True)
            save = filedialog.asksaveasfilename()
            if save:
                with open(save, "wb") as f: f.write(res)
                messagebox.showinfo("Готово", "Файл успешно зашифрован")

    def decrypt(self):
        params = self.get_params()
        if not params: return
        p, q, b, n = params
        path = filedialog.askopenfilename()
        if path:
            with open(path, "rb") as f:
                data = f.read()
            res = decrypt(data, b, n, p, q)
            if res is not None:
                self.display(res, is_encrypted=False)
                save = filedialog.asksaveasfilename()
                if save:
                    with open(save, "wb") as f: f.write(res)
                messagebox.showinfo("Готово", "Файл успешно расшифрован")
            else:
                messagebox.showerror("Ошибка", "Не удалось расшифровать. Проверьте правильность P, Q, B")

    def display(self, data, is_encrypted=False):
        self.txt_output.config(state="normal")
        self.txt_output.delete("1.0", tk.END)

        if is_encrypted:
            numbers = []
            for i in range(0, len(data), 4):
                chunk = data[i:i + 4]
                if len(chunk) == 4:
                    num = int.from_bytes(chunk, byteorder='little')
                    numbers.append(str(num))

            if len(numbers) > 200:
                self.txt_output.insert(tk.END, " ".join(numbers[:200]) + f"\n... [далее ещё {len(numbers) - 200} чисел]")
            else:
                self.txt_output.insert(tk.END, " ".join(numbers))
        else:
            if len(data) > 1000:
                preview = list(data[:1000])
                self.txt_output.insert(tk.END, " ".join(map(str, preview)) + f" ... [далее ещё {len(data) - 1000} байт]")
            else:
                self.txt_output.insert(tk.END, " ".join(map(str, list(data))))
        self.txt_output.config(state="disabled")

if __name__ == "__main__":
    App().mainloop()