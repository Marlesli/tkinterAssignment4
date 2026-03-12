import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

print("FILES IN THIS FOLDER:", os.listdir())

class FoodViewer:

    def __init__(self, root):
        self.root = root
        self.root.title("Food Viewer")
        self.root.geometry("400x300")

        # get correct folder path
        self.script_dir = os.path.dirname(os.path.abspath(__file__))

        # frames- one for image and one for radio button 
        self.img_frame = tk.Frame(self.root)
        self.img_frame.pack()

        self.rbdBtn_frame = tk.Frame(self.root)
        self.rbdBtn_frame.pack()

        
        self.var = tk.IntVar()
        self.var.set(1)

        # imaged loaded
        self.imgOne   = self.load_image("chicken.jpg", 400, 300)
        self.imgTwo   = self.load_image("pie.jpg", 400, 300)
        self.imgThree = self.load_image("pizza.jpg", 350, 300)
        self.imgFour  = self.load_image("steak.jpg", 300, 300)
        self.lbl = tk.Label(self.img_frame, image=self.imgOne)
        self.lbl.pack()

        # radio buttons 
        tk.Radiobutton(self.rbdBtn_frame, text="Chicken",
                       variable=self.var, value=1,
                       command=self.on_radio_select).pack(side="left", padx=10)

        tk.Radiobutton(self.rbdBtn_frame, text="Pie",
                       variable=self.var, value=2,
                       command=self.on_radio_select).pack(side="left", padx=10)

        tk.Radiobutton(self.rbdBtn_frame, text="Pizza",
                       variable=self.var, value=3,
                       command=self.on_radio_select).pack(side="left", padx=10)

        tk.Radiobutton(self.rbdBtn_frame, text="Steak",
                       variable=self.var, value=4,
                       command=self.on_radio_select).pack(side="left", padx=10)


    def load_image(self, filename, w, h):
        full_path = os.path.join(self.script_dir, filename)
        img = Image.open(full_path)
        img = img.resize((w, h))
        return ImageTk.PhotoImage(img)


    def on_radio_select(self):
        choice = self.var.get()

        if choice == 1:
            self.lbl.config(image=self.imgOne)
        elif choice == 2:
            self.lbl.config(image=self.imgTwo)
        elif choice == 3:
            self.lbl.config(image=self.imgThree)
        elif choice == 4:
            self.lbl.config(image=self.imgFour)


# where to run program 
if __name__ == "__main__":
    root = tk.Tk()
    app = FoodViewer(root)
    root.mainloop()