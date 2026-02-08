# ui_home.py
import customtkinter as ctk
from tkinter import messagebox

class HomeUI:
    def __init__(self, app):
        self.app = app

        self.label = ctk.CTkLabel(app, text="Welcome to Digit Recognition")
        self.label.place(x=50, y=50)

        self.upload_btn = ctk.CTkButton(app, text="Upload Image", command=self.open_upload)
        self.upload_btn.place(x=50, y=100)

        self.train_btn = ctk.CTkButton(app, text="Train Model", command=self.train_model)
        self.train_btn.place(x=50, y=150)

        self.graph_btn = ctk.CTkButton(app, text="Show Graphs", command=self.show_graphs)
        self.graph_btn.place(x=50, y=200)

    def open_upload(self):
        self.app.open_upload()

    def train_model(self):
        messagebox.showinfo("Notice", "Training is disabled. Please use pre-trained model.")

    def show_graphs(self):
        self.app.show_graphs_thread()
