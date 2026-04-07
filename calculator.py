import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("永川电脑打印机快修制作的简单计算器")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # 输入框
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        
        result_display = tk.Entry(
            self.root,
            textvar=self.result_var,
            font=("Arial", 24),
            justify="right",
            state="readonly",
            bg="#f0f0f0"
        )
        result_display.pack(fill="both", padx=10, pady=20, ipady=15)
        
        # 按钮框架
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 按钮布局
        buttons = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("0", ".", "=", "+"),
            ("清空", "删除", None, None)
        ]
        
        for row in buttons:
            row_frame = tk.Frame(button_frame)
            row_frame.pack(fill="both", expand=True, pady=5)
            
            for btn_text in row:
                if btn_text is None:
                    continue
                    
                if btn_text in ("=", "清空", "删除"):
                    bg_color = "#ff9800"
                    fg_color = "white"
                elif btn_text in ("+", "-", "*", "/"):
                    bg_color = "#2196f3"
                    fg_color = "white"
                else:
                    bg_color = "#e0e0e0"
                    fg_color = "black"
                
                btn = tk.Button(
                    row_frame,
                    text=btn_text,
                    font=("Arial", 18),
                    bg=bg_color,
                    fg=fg_color,
                    command=lambda x=btn_text: self.on_button_click(x)
                )
                btn.pack(side="left", fill="both", expand=True, padx=3)
    
    def on_button_click(self, btn_text):
        current = self.result_var.get()
        
        if btn_text == "清空":
            self.result_var.set("0")
        elif btn_text == "删除":
            if len(current) > 1:
                self.result_var.set(current[:-1])
            else:
                self.result_var.set("0")
        elif btn_text == "=":
            try:
                result = eval(current)
                self.result_var.set(str(result))
            except:
                messagebox.showerror("错误", "计算有误，请检查输入")
                self.result_var.set("0")
        else:
            if current == "0":
                self.result_var.set(btn_text)
            else:
                self.result_var.set(current + btn_text)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
