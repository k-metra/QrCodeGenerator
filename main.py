from generate import generate_qr_code
import tkinter as tk
from tkinter import *;
from tkinter import messagebox as mb
from PIL import Image, ImageTk


def format_string(string):
    if len(string) < 4:
        string = "https://youneedtopasteaurltomakeaqrcode.com/"
        return string

        ''' if not string.startswith("https://") or not string.startswith("http://"):
        string = "https://" + string

    return string'''

def format_filename(filename):
    if not filename.endswith(".png") and not filename.endswith(".jpg"):
        filename += ".png"
    
    return filename

def on_mouse_click(e):
    user_url = format_string(url.get())
    user_filename = format_filename(file_name.get())

    try:
        img = Image.open(user_filename)

        if img is not None:
            mb.showwarning(title="File exists!", message="That file already exists!")
            return
    except FileNotFoundError:
        print("File doesn't exist.")

    generate_qr_code(user_url, user_filename)
    img = Image.open(user_filename)

    if not img:
        print("Something went wrong and the filename " + file_name + " couldn't be found.")
        return
    
    img.thumbnail((250, 250))
    
    tk_image = ImageTk.PhotoImage(img)
    image_label.config(image=tk_image, text="")
    image_label.image = tk_image
    print("Created")





window = tk.Tk() 
window.minsize(320,300)
window.maxsize(320,300)
window.title("QR Code Generator")
Label(window, text="URL: ").grid(row=0)
Label(window, text="File Name: ").grid(row=1)


url = Entry(window)
file_name = Entry(window)
button = Button(window, text="Generate QR Code")
image_frame = Frame(window, height=250, width=250, bg="lightgrey", relief="sunken", borderwidth=2)
image_frame.grid_propagate(False)
image_label = Label(image_frame, bg="white", text="no QR yet", fg="gray")
image_label.pack(expand=True, fill="both")
image_label.config(height=250,width=250)

button.bind("<Button-1>", on_mouse_click)

button.grid(row=1,column=2, sticky="e")
url.grid(row=0, column=1, padx=5, pady=5)
file_name.grid(row=1, column=1, padx=5,pady=5)
image_frame.grid(row=2,column=0,columnspan=3, pady=10, sticky="nsew")

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

window.mainloop()