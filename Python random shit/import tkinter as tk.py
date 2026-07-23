import tkinter as tk




class MyGUI:
    #constructor
    def __init__(self):
        self.name_label.pack() 
        self.name_entry.pack()
        self.display_button.pack() 
     def display_output():
     name = name_entry.get()
     output_label.config(text= f"Your name is {name}.")

#screen

window = tk.Tk()
window.title("My first app")


#widget
name_label = tk.Label(window, text= "Enter your name: ")
name_entry = tk.Entry(window)
display_button = tk.Button(window, text= "Display", command=display_output)
output_label = tk.Label(window, text= "")

#packing widgets 
name_label.pack() 
name_entry.pack()
display_button.pack()
output_label.pack()

window.mainloop()
my_gui = MyGUI()