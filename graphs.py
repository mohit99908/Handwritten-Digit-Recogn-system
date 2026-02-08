# graphs.py
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import customtkinter as ctk
import numpy as np

def show_graphs_window(parent, cm):
    top = ctk.CTkToplevel(parent)
    top.geometry("720x360")
    top.title("Graphs - Confusion Matrix & Per-class accuracy")
    fig = Figure(figsize=(8,3.5), dpi=100)
    ax1 = fig.add_subplot(121)
    ax2 = fig.add_subplot(122)

    ax1.imshow(cm, interpolation="nearest")
    ax1.set_title("Confusion Matrix")
    ax2.bar(range(len(cm)), np.diag(cm)/cm.sum(axis=1))
    ax2.set_ylim(0,1)
    ax2.set_title("Per-class accuracy")

    canvas = FigureCanvasTkAgg(fig, master=top)
    canvas.get_tk_widget().pack(fill="both", expand=True)
    canvas.draw()
