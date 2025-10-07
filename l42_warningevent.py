from tkinter import *
from tkinter import messagebox


window=Tk()
window.geometry("500x600")
window.title("Warning Message")
window.config(background="red")

def warning_message():
    messagebox.showwarning("ALERT!" , "Nuclear Threat")
    

button1=Button(window,font="500" , text=" Click here to view Warning ",command= warning_message )
button1.place(x=80,y=300)

def bunker_show():
    bunker=Label(window,text="No Bunker found nearby")
    bunker.place(x=90,y=400)

button2=Button(window,font= "400" ,text="Show nearest Bunker" , command=bunker_show)
button2.place(x=80,y=400)



window.mainloop()


