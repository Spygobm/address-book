import tkinter as tk

window = tk.Tk()
window.geometry("650x550")
window.title("Addres Book") 

top_frame = tk.Frame(window,bg = "red")
top_frame.pack(fill = tk.BOTH,expand = True)
middle_frame = tk.Frame(window,bg = "green")
middle_frame.pack(fill = tk.BOTH,expand = True)
bottom_frame = tk.Frame(window,bg = "orange")
bottom_frame.pack(fill = tk.BOTH,expand = True)

addres_book_label = tk.Label(top_frame,text = "My Addres Book")
addres_book_label.place(x = 50,y = 10)

addres_book_listbox = tk.Listbox(window,width = 30,height = 25)
#addres_book_listbox.place(x = 30,y = 50)

window.mainloop()