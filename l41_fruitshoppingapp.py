from tkinter import *

window=Tk()
window.geometry("500x600")
window.title("Fruit App")
window.config(background="black")


def get_fruit():
    fruit=fruit_list.get()
    print("The selected fruit is " , fruit)
    return fruit




def get_quantity():
    quantity=int(quantity_list.get())
    print("The selected quantity is " , quantity)
    return quantity




def calculate_price():
    fruit=get_fruit()
    quantity=get_quantity()
    total_price=quantity*50
    print("The Total price of your order is " , total_price)
    price.config(text="Your Total is :- " + str(total_price))



heading=Label(window,text="Welcome To The World of Fruits",fg="white",bg="Purple",font=("Garamond",30))
heading.place(x=20,y=0)

fruit=Label(window,text="Select The Fruit")
fruit.place(x=40,y=60)

fruit_list=Spinbox(window,width=10, values=("Apple", "Mango" , "Cherry" ,"Banana" , "Pomelo" , "Lichi" , "Watermelon" , "Cantelope" , "Orange" , "Pinapple"))
fruit_list.place(x=40,y=85)




quantity=Label(window,text="Select The Quantity")
quantity.place(x=50,y=150)

quantity_list=Spinbox(window,width=5, values=(1,2,3,4,5,6,7,8,9,10,"more"))
quantity_list.place(x=50 ,y=180)



calculator=Button(window,font="20" , text="Calculate Total Price",command= calculate_price )
calculator.place(x=80,y=300)



price=Label(window,text="Your Total is :-")
price.place(x=90,y=400)

window.mainloop()