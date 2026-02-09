import customtkinter as ctk
from arabic_reshaper import reshape
from bidi.algorithm import get_display
from time import sleep

ctk.set_appearance_mode('system')
ctk.set_default_color_theme('blue')

class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title('py-Calculator')
        self.geometry("400x800")
        self.main_label = ctk.CTkLabel(master=self, text=(self.f("خوش آمدید!!")))
        self.main_label.pack(pady=20)
        
        self.button = ctk.CTkButton(master=self, text=self.f('دکمه'), command=self.button_handler)
        self.button.pack(pady=10)
        
    def f(self, text):
        return get_display(reshape(text))

    def button_handler(self):
        self.main_label.configure(text=self.f('دکمه فشار داده شد!!'))
        print("clicked!")
        
        
        
        
        
if __name__ == '__main__':
    app = Calculator()
    app.mainloop()