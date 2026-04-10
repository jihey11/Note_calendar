import tkinter as tk

app = tk.Tk()
app.title("Note")
app.geometry("300x400")

def click():
    text = entry.get()
    if text:
        list_box.insert(tk.END, text)
        entry.delete(0, tk.END)
        save_list()

def delete_list():
    selected = list_box.curselection()
    if selected:
        list_box.delete(selected[0])
        save_list()

def save_list():
    with open("todo.txt", "w", encoding="utf-8")as f:
        for i in range(list_box.size()):
            f.write(list_box.get(i) + "\n")

entry = tk.Entry(app)
entry.pack()

button_add = tk.Button(text="추가", command=click)
button_add.pack()
button_delete = tk.Button(text="삭제", command=delete_list)
button_delete.pack()

list_box = tk.Listbox(app)
list_box.pack(fill=tk.BOTH, expand=True)

try:
    with open("todo.txt", "r", encoding="utf-8") as f:
        for line in f:
            list_box.insert(tk.END, line.strip())
except:
    pass

app.mainloop()
