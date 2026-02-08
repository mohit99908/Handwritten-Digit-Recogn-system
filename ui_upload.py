# ui_upload.py
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageOps
import numpy as np

class UploadUI:
    def __init__(self, app):
        self.app = app

        self.label = ctk.CTkLabel(app, text="Upload a digit image (0-9)")
        self.label.place(x=50, y=50)

        self.upload_btn = ctk.CTkButton(app, text="Upload Image", command=self.open_file)
        self.upload_btn.place(x=50, y=100)

        self.back_btn = ctk.CTkButton(app, text="Back", command=self.go_back)
        self.back_btn.place(x=50, y=150)

    def go_back(self):
        self.app.open_home()

    def preprocess_image(self, path):
        img = Image.open(path).convert("L")
        img = ImageOps.invert(img)
        img = img.resize((28,28), Image.LANCZOS)
        img_array = np.array(img)/255.0
        img_array = img_array.reshape(1,28,28,1)
        return img_array

    def open_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
        if not file_path:
            return

        try:
            x_in = self.preprocess_image(file_path)
            probs = self.app.model.predict(x_in)[0]
            pred = np.argmax(probs)
            conf = float(np.max(probs))
            top3_idx = np.argsort(probs)[-3:][::-1]
            top3 = [(i, float(probs[i])) for i in top3_idx]
            self.app.update_prediction(pred, conf, top3, source="upload")
        except Exception as e:
            messagebox.showerror("Prediction Error", str(e))
