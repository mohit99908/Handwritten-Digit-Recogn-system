# app.py
import customtkinter as ctk
import csv, time
from pathlib import Path
from model import load_model, MODEL_PATH
from ui_home import HomeUI
from ui_upload import UploadUI
from graphs import show_graphs_window
from tkinter import messagebox

LOG_PATH = Path("predictions_log.csv")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class DigitApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Digit Recognition - Upload Only")
        self.geometry("820x520")
        self.resizable(False, False)

        self.model = None
        self._last_cm = None
        self._last_test = None

        if not LOG_PATH.exists():
            with open(LOG_PATH, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["timestamp","source","prediction","top3","confidence"])

        self.home = HomeUI(self)

        self.status_lbl = ctk.CTkLabel(self, text="Status: Ready")
        self.status_lbl.place(x=520, y=18)

        try:
            if MODEL_PATH.exists():
                self.model = load_model()
                self.set_status("Loaded saved model")
            else:
                self.set_status("No saved model")
                messagebox.showwarning("Model not found", "Place a pre-trained CNN model at MODEL_PATH")
        except Exception as e:
            self.set_status("Failed to load model")
            messagebox.showerror("Model Load Error", str(e))

    def clear_screen(self):
        for widget in list(self.winfo_children()):
            if widget is self.status_lbl:
                continue
            widget.destroy()

    def open_home(self):
        self.clear_screen()
        self.home = HomeUI(self)
        self.status_lbl.place(x=520, y=18)

    def open_upload(self):
        self.clear_screen()
        UploadUI(self)
        self.status_lbl.place(x=520, y=18)

    def set_status(self, text):
        self.status_lbl.configure(text=f"Status: {text}")

    def show_graphs_thread(self):
        if self._last_cm is None:
            messagebox.showinfo("No data", "Train / Eval first to get graphs.")
            return
        show_graphs_window(self, self._last_cm)

    def update_prediction(self, pred, conf, top3, source="upload"):
        self.set_status(f"Pred: {pred} ({conf*100:.2f}%) from {source}")
        with open(LOG_PATH, "a", newline="") as f:
            writer = csv.writer(f)
            top3_s = ";".join([f"{d}:{p:.4f}" for d,p in top3])
            writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), source, int(pred), top3_s, f"{conf:.4f}"])
        messagebox.showinfo("Prediction", f"Predicted: {pred}\nConfidence: {conf*100:.2f}%")

if __name__ == "__main__":
    app = DigitApp()
    app.mainloop()
