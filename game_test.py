import tkinter

def move_rect(event):
    if event.keysym == "Up":
        cv.move("REC1", 0, -10)




root = tkinter.Tk()
root.title("테스트")

cv = tkinter.Canvas(width=400, height=400, bg="white")
cv.pack()

root.bind("<Up>", move_rect)


x1 = 150
y1 = 150
w1 = 100
h1 = 100
cv.create_rectangle(x1, y1, x1+w1, y1+h1, fill="blue", tag="REC1")
root.mainloop()