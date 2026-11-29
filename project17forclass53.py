
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

window = tk.Tk()
window.title("My Photo Album")
window.geometry("450x500")
window.config(bg="lavender")

title_label = tk.Label(
    window,
    text="My Photo Album",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="purple",
)

title_label.pack(pady=15)

photo = None
photo_path = Path(__file__).resolve().parent / "photo.jpg"

try:
    photo = tk.PhotoImage(file=str(photo_path))
except (FileNotFoundError, tk.TclError):
    photo = None

image_label = tk.Label(
    window,
    image=photo,
    text="Photo not available" if photo is None else "",
    compound="center",
    bg="lavender",
)
image_label.pack(pady=10)

def show_reaction():
    messagebox.showinfo("Photo Reaction",
                        "This is a beautiful memory!")

def open_photo_details():
    details_window = tk.Toplevel(window)
    details_window.title("Photo Details")
    details_window.geometry("350x250")
    details_window.config(bg="lightyellow")

    heading = tk.Label(
        details_window,
        text="Photo Details",
        font=("Arial", 16, "bold"),
        bg="lightyellow",
        fg="purple",
    )

    heading.pack(pady=15)

    details = tk.Label(
        details_window,
        text="Photo Name: My Favourite Memory\n"
             "Category: Personal Album\n"
             "Description: A special photo saved in my album.",
        bg="lightyellow",
        justify="left",
        wraplength=300,
    )

    details.pack(pady=10)

    close_button = tk.Button(
        details_window,
        text="Close",
        bg="purple",
        fg="white",
        command=details_window.destroy,
    )

    close_button.pack(pady=10)

reaction_button = tk.Button(
    window,
    text="React to Photo",
    bg="blue",
    fg="white",
    command=show_reaction,
)

reaction_button.pack(pady=10)

details_button = tk.Button(
    window,
    text="View Photo Details",
    bg="green",
    fg="white",
    command=open_photo_details,
)

details_button.pack(pady=10)

window.mainloop()
