import tkinter as tk
import random as rnd

colors = ["red", "black", "#90EDFD", "#FFAE00", "#0011FF", "#873397"]
window = tk.Tk()
window.config(padx=26, pady=26)
window.config(background="#000000")
window.geometry("800x600")
window.resizable(height=False, width=False)
window.title("Random Project")
hellolabel = tk.Label(window, text="статус", background="white", foreground="#546786", font=("Arial", 26, "bold"), padx=60, pady=20)
hellolabel.pack(expand=True)
def click1():
    hellolabel.config(text="кнопка")
    print("нажата кнопка 1")
def click2():
    hellolabel.config(text="кнопка сброса")
    print("нажата кнопка 2")
def click3():
    number = rnd.randint(1,200)
    bg_color = rnd.choice(colors)
    hellolabel.config(text=number)
    window.config(background=bg_color)
    print(f"кнопка рандом нажата, цвет: {bg_color}, число: {number}")
button1 = tk.Button(window, text="нажми", command=click1)
button1.pack()
button2 = tk.Button(window, text="для сброса", command=click2)
button2.pack()
button3 = tk.Button(window, text="рандом", command=click3)
button3.pack()
window.mainloop()