import tkinter as tk
window = tk.Tk()
window.title("AI Club")
window.geometry("600x800")
window.config(bg="#075500")

def checkform():
    namemsg = inputname.get()
    agemsg = inputage.get()
    jobmsg = inputjob.get()
    if namemsg == "" or agemsg == "" or jobmsg == "":
        statuslabel.config(text= "заполните все поля", fg="#567890")
    else:
        statuslabel.config(text= "анкета принята\n имя: {namemsg}\n возраст: {agemsg}\n область ии: {jobmsg}", fg="#90C793")
def clearform():
    inputname.delete(0, tk.END)
    inputage.delete(0, tk.END)
    inputjob.delete(0, tk.END)


AiClublabel = tk.Label(window, text="AI CLUB", font=('Arial', 40, 'bold'), fg="#000000", padx=10, pady=10, bg="#075500")
AiClublabel.pack()
Userformlabel = tk.Label(window, text="анкета участника", font=("Arial", 16), fg="#FFFFFF", padx=10, bg="#00FFCC")
Userformlabel.pack()

yournamelabel = tk.Label(window, text="ваше имя", font=("Arial", 14, "bold"), fg="#2A8181", padx=10, pady=20, bg="#293D33")
yournamelabel.pack()
inputname = tk.Entry(window, width=70)
inputname.pack()

yournamelabel = tk.Label(window, text="ваш возраст", font=("Arial", 14, "bold"), fg="#B6CFC2", padx=10, pady=20, bg="#325738")
yournamelabel.pack()
inputage = tk.Entry(window, width=70)
inputage.pack()

yourjoblabel = tk.Label(window, text="интересующая область ии", font=("Arial", 14, "bold"), fg="#411335", padx=10, pady=20, bg="#FF00FF")
yourjoblabel.pack()
inputjob = tk.Entry(window, width=70)
inputjob.pack()

statuslabel = tk.Label(window, text="заполните анкету и нажмите кнопку", font=("Arial", 14, "bold"), fg="#FFFFFF", padx=10, pady=10, bg="#0011FF")
statuslabel.pack(pady=20)

sendformbtn = tk.Button(window, text="отправить анкету", font=("Arial", 15, "bold"), fg="#C4CF22", bg="#9DFF00", width=27, height=1, command=checkform)
sendformbtn.pack()

clearformbtn = tk.Button(window, text="очистить поле", font=("Arial", 15, "bold"), fg="#2BFF00", bg="#FF006A", width=27, height=1, command=clearform)
clearformbtn.pack()
window.mainloop()