from tkinter import *
root = Tk()

root.title("Визуализатор родословной")
root.geometry('400x300')

menu = Menu(root)
item = Menu(menu)
item.add_command(label='New')
item.add_command(label='Open')
item.add_command(label='Save')
menu.add_cascade(label='File', menu=item)
root.config(menu=menu)

btn = Button(root, text = "Показать схему" ,
             fg = "blue",)
btn.grid(column=1, row=0)
btn = Button(root, text = "Сохранить" ,
             fg = "red",)
btn.grid(column=2, row=0)
btn = Button(root, text = "Загрузить" ,
             fg = "black",)
btn.grid(column=3, row=0)
root.mainloop()