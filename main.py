import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from watermark_visible import add_visible_watermark
import os

selected_image_path = None
preview_label = None
text_entry = None
metadata_label = None
font_size_entry = None
position_var = None
repeat_var = None


def load_image():
    global selected_image_path

    file_path = filedialog.askopenfilename(
        title="Pasirink paveikslėlį",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")]
    )

    if file_path:
        selected_image_path = file_path
        show_preview(file_path)
        show_metadata(file_path)


def show_preview(image_path):
    global preview_label

    img = Image.open(image_path)
    img.thumbnail((300, 300))
    tk_img = ImageTk.PhotoImage(img)

    preview_label.config(image=tk_img)
    preview_label.image = tk_img


def show_metadata(image_path):
    img = Image.open(image_path)

    file_name = os.path.basename(image_path)
    img_format = img.format
    img_mode = img.mode
    img_size = img.size

    metadata_text = (
        f"Failas: {file_name}\n"
        f"Formatas: {img_format}\n"
        f"Dydis: {img_size[0]} x {img_size[1]}\n"
        f"Spalvų režimas: {img_mode}"
    )

    metadata_label.config(text=metadata_text)


def apply_visible_watermark():
    if not selected_image_path:
        messagebox.showerror("Klaida", "Pirmiausia pasirink paveikslėlį.")
        return

    text = text_entry.get().strip()
    if not text:
        messagebox.showerror("Klaida", "Įvesk vandens ženklo tekstą.")
        return

    try:
        font_size = int(font_size_entry.get().strip())
    except ValueError:
        messagebox.showerror("Klaida", "Šrifto dydis turi būti skaičius.")
        return

    position = position_var.get()
    repeat = bool(repeat_var.get())

    os.makedirs("results", exist_ok=True)
    output_path = os.path.join("results", "visible_watermark_output.png")

    try:
        add_visible_watermark(
            selected_image_path,
            output_path,
            text,
            font_size=font_size,
            position=position,
            repeat=repeat
        )
        messagebox.showinfo("Sėkmė", f"Vandens ženklas pridėtas.\nIšsaugota:\n{output_path}")
        show_preview(output_path)
        show_metadata(output_path)
    except Exception as e:
        messagebox.showerror("Klaida", f"Nepavyko uždėti watermark:\n{e}")


root = tk.Tk()
root.title("Watermarking and Steganography System")
root.geometry("600x750")

title_label = tk.Label(root, text="Image Watermarking Tool", font=("Arial", 16))
title_label.pack(pady=10)

load_button = tk.Button(root, text="Pasirinkti paveikslėlį", command=load_image)
load_button.pack(pady=10)

metadata_label = tk.Label(root, text="Metaduomenys bus rodomi čia", justify="left")
metadata_label.pack(pady=10)

text_label = tk.Label(root, text="Vandens ženklo tekstas:")
text_label.pack()

text_entry = tk.Entry(root, width=40)
text_entry.pack(pady=5)

font_size_label = tk.Label(root, text="Šrifto dydis:")
font_size_label.pack()

font_size_entry = tk.Entry(root, width=10)
font_size_entry.insert(0, "30")
font_size_entry.pack(pady=5)

position_var = tk.StringVar(value="bottom-right")

position_label = tk.Label(root, text="Pozicija:")
position_label.pack()

position_menu = tk.OptionMenu(
    root,
    position_var,
    "top-left",
    "top-center",
    "top-right",
    "center",
    "bottom-left",
    "bottom-center",
    "bottom-right"
)
position_menu.pack(pady=5)

repeat_var = tk.IntVar()

repeat_checkbox = tk.Checkbutton(root, text="Pasikartojantis watermark", variable=repeat_var)
repeat_checkbox.pack(pady=5)

watermark_button = tk.Button(root, text="Uždėti matomą watermark", command=apply_visible_watermark)
watermark_button.pack(pady=10)

preview_label = tk.Label(root)
preview_label.pack(pady=20)

root.mainloop()