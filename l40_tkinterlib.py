from tkinter import *
window=Tk()
window.geometry("600x600")
window.config(background="blue")

window.title("App-1")
heading=Label(window,text="WELCOME TO MY APP",fg="yellow",bg="blue",font=("Garamond",30))
heading.place(x=200,y=0)


name=Label(window,text="Enter Your Name")
name.place(x=40,y=60)
name_entry=Entry(window)
name_entry.place(x=40,y=85)

button1=Button(window,text="Click Here To Exit",background="purple",command=window.destroy)
button1.place(x=0,y=0)


window.mainloop()
