import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from watermark_visible import add_visible_watermark
import os

selected_image_path = None
preview_label = None
text_entry = None


def load_image():
    global selected_image_path

    file_path = filedialog.askopenfilename(
        title="Pasirink paveikslėlį",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")]
    )

    if file_path:
        selected_image_path = file_path
        show_preview(file_path)


def show_preview(image_path):
    global preview_label

    img = Image.open(image_path)
    img.thumbnail((300, 300))
    tk_img = ImageTk.PhotoImage(img)

    preview_label.config(image=tk_img)
    preview_label.image = tk_img


def apply_visible_watermark():
    if not selected_image_path:
        messagebox.showerror("Klaida", "Pirmiausia pasirink paveikslėlį.")
        return

    text = text_entry.get().strip()
    if not text:
        messagebox.showerror("Klaida", "Įvesk vandens ženklo tekstą.")
        return

    if len(text) > 30:
        messagebox.showwarning(
            "Perspėjimas",
            "Tekstas labai ilgas, todėl gali netilpti. Geriau naudok trumpesnį."
        )

    os.makedirs("results", exist_ok=True)
    output_path = os.path.join("results", "visible_watermark_output.png")

    try:
        add_visible_watermark(selected_image_path, output_path, text)
        messagebox.showinfo("Sėkmė", f"Vandens ženklas pridėtas.\nIšsaugota:\n{output_path}")
        show_preview(output_path)
    except Exception as e:
        messagebox.showerror("Klaida", f"Nepavyko uždėti watermark:\n{e}")

root = tk.Tk()
root.title("Watermarking and Steganography System")
root.geometry("500x600")

title_label = tk.Label(root, text="Image Watermarking Tool", font=("Arial", 16))
title_label.pack(pady=10)

load_button = tk.Button(root, text="Pasirinkti paveikslėlį", command=load_image)
load_button.pack(pady=10)

text_label = tk.Label(root, text="Vandens ženklo tekstas:")
text_label.pack()

text_entry = tk.Entry(root, width=40)
text_entry.pack(pady=5)

watermark_button = tk.Button(root, text="Uždėti matomą watermark", command=apply_visible_watermark)
watermark_button.pack(pady=10)

preview_label = tk.Label(root)
preview_label.pack(pady=20)

root.mainloop()