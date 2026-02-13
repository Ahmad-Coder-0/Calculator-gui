import customtkinter as ctk
from arabic_reshaper import reshape
from bidi.algorithm import get_display

ctk.set_appearance_mode('system')
ctk.set_default_color_theme('blue')

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Calculator')
        self.geometry('400x400')
        
        self.num1 = ''
        self.op = ''
        self.num2 = ''
        self.result = ''
        
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        
        
        self.entry = ctk.CTkEntry(self, state='readonly', height=40)
        self.entry.grid(row=0, column=0, padx=10, pady=(10, 5),columnspan=4, sticky='ew')
        self.Clear = ctk.CTkButton(self, height=50, text='C', command=self.clear_entry)
        self.Clear.grid(row=1, column=0, padx=(10, 5), pady=5, sticky='ew', columnspan=2)
        self.backspace = ctk.CTkButton(self, height=50, text='⟵', command=self.back_space)
        self.backspace.grid(row=1, column=3, padx=(5, 10), pady=5, sticky='ew')
        self.equal = ctk.CTkButton(self, height=50, text='=', command=self.calculate)
        self.equal.grid(row=1, column=2, padx=(5, 10), pady=5, sticky='ew')
        self.NUM_0 = ctk.CTkButton(self, height=50, text=0, command=lambda: self.insert_entry('0'))
        self.NUM_0.grid(row=5, column=0, padx=(10, 5), pady=(5, 20), sticky='ew', columnspan=2)
        self.NUM_1 = ctk.CTkButton(self, height=50, text='1', command=lambda: self.insert_entry('1'))
        self.NUM_1.grid(row=4, column=0, padx=(10, 5), pady=5, sticky='ew')
        self.NUM_2 = ctk.CTkButton(self, height=50, text='2', command=lambda: self.insert_entry('2'))
        self.NUM_2.grid(row=4, column=1, padx=5, pady=5, sticky='ew')
        self.NUM_3 = ctk.CTkButton(self, height=50, text='3', command=lambda: self.insert_entry('3'))
        self.NUM_3.grid(row=4, column=2, padx=5, pady=5, sticky='ew')
        self.NUM_4 = ctk.CTkButton(self, height=50, text='4', command=lambda: self.insert_entry('4'))
        self.NUM_4.grid(row=3, column=0, padx=(10, 5), pady=5, sticky='ew')
        self.NUM_5 = ctk.CTkButton(self, height=50, text='5', command=lambda: self.insert_entry('5'))
        self.NUM_5.grid(row=3, column=1, padx=5, pady=5, sticky='ew')
        self.NUM_6 = ctk.CTkButton(self, height=50, text='6', command=lambda: self.insert_entry('6'))
        self.NUM_6.grid(row=3, column=2, padx=5, pady=5, sticky='ew')
        self.NUM_7 = ctk.CTkButton(self, height=50, text='7', command=lambda: self.insert_entry('7'))
        self.NUM_7.grid(row=2, column=0, padx=(10, 5), pady=5, sticky='ew')
        self.NUM_8 = ctk.CTkButton(self, height=50, text='8', command=lambda: self.insert_entry('8'))
        self.NUM_8.grid(row=2, column=1, padx=5, pady=5, sticky='ew')
        self.NUM_9 = ctk.CTkButton(self, height=50, text='9', command=lambda: self.insert_entry('9'))
        self.NUM_9.grid(row=2, column=2, padx=5, pady=5, sticky='ew')
        self.DIVITION = ctk.CTkButton(self, height=50, text='÷', command=lambda: self.insert_entry('/'))
        self.DIVITION.grid(row=2, column=3, padx=(5, 10), pady=5, sticky='ew')
        self.MULTIPLY = ctk.CTkButton(self, height=50, text='×', command=lambda: self.insert_entry('*'))
        self.MULTIPLY.grid(row=3, column=3, padx=(5, 10), pady=5)
        self.SUM = ctk.CTkButton(self, height=50, text='+', command=lambda: self.insert_entry('+'))
        self.SUM.grid(row=4, column=3, padx=(5, 10), pady=5, sticky='ew')
        self.MINUS = ctk.CTkButton(self, height=50, text='-', command=lambda: self.insert_entry('-'))
        self.MINUS.grid(row=5, column=3, padx=(5, 10), pady=(5, 20), sticky='ew')
        self.DOT = ctk.CTkButton(self, height=50, text='.', command=lambda: self.insert_entry('.'))
        self.DOT.grid(row=5, column=2, padx=5, pady=(5, 20))
        
        
    
    def clear_entry(self):
        self.entry.configure(state='normal')
        self.entry.delete(0, 'end')
        self.entry.configure(state='readonly')
        
    def back_space(self):
        self.entry.configure(state='normal')
        self.entry.delete(len(self.entry.get())-1, 'end')
        self.entry.configure(state='readonly')
    
    def insert_entry(self, text):
        self.entry.configure(state='normal')
        self.entry.insert('end', text)
        self.entry.configure(state='readonly')
    
    def calculate(self):
        try:
            self.results = eval(self.entry.get())
            self.clear_entry()
            self.entry.configure(state='normal')
            self.entry.insert(0, self.results)
            self.entry.configure(state='readonly')
        except ZeroDivisionError:
            self.clear_entry()
            self.entry.configure(state='normal')
            self.entry.insert(0, 'Error!')
            self.entry.configure(state='readonly')
            
    def f(self, text):
        return get_display(reshape(text))


if __name__ == "__main__":
    app = App()
    app.mainloop()
s