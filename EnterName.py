import tkinter
root=tkinter.Tk()
name_label = tkinter.Label(root,text = "Enter Name")
name_label.pack()

name_box = tkinter.Entry(root)
name_box.pack()

mail_Label = tkinter.Label(root,text="Enter the email")
mail_Label.pack()

mail_box = tkinter.Entry(root)
mail_box.pack()
root.mainloop()