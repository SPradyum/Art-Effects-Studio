import cv2
import numpy as np
import os
import customtkinter as ctk
from tkinter.filedialog import askopenfilename, asksaveasfilename
from PIL import Image, ImageTk

# ----------------- Effect Functions -----------------

def create_pencil_sketch(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inverted = 255 - gray
    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
    inverted_blurred = 255 - blurred
    pencil = cv2.divide(gray, inverted_blurred, scale=256.0)
    return cv2.cvtColor(pencil, cv2.COLOR_GRAY2BGR)

def cartoonize(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 5)
    edges = cv2.adaptiveThreshold(blur, 255,
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 9)
    color = cv2.bilateralFilter(image, 9, 300, 300)
    return cv2.bitwise_and(color, color, mask=edges)

def hdr_effect(image, sigma_s=12, sigma_r=0.15):
    return cv2.detailEnhance(image, sigma_s=sigma_s, sigma_r=sigma_r)

def edge_effect(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 80, 150)
    return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

# --------------- Helper Functions -------------------

def update_preview(img):
    resized = cv2.resize(img, (500, 500))
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
    im = ImageTk.PhotoImage(Image.fromarray(rgb))
    preview_label.configure(image=im)
    preview_label.image = im

def save_output():
    if current_image is None:
        return
    file = asksaveasfilename(defaultextension=".png",
                             filetypes=[("PNG Files", "*.png")])
    if file:
        cv2.imwrite(file, current_image)

def choose_file():
    global original_image, current_image
    path = askopenfilename(title="Select image",
                           filetypes=[("Images", "*.jpg *.png *.jpeg")])
    if path:
        original_image = cv2.imread(path)
        current_image = original_image.copy()
        update_preview(current_image)

def apply_effect(effect):
    global current_image
    if original_image is None:
        return
    if effect == "Sketch":
        current_image = create_pencil_sketch(original_image)
    elif effect == "Cartoon":
        current_image = cartoonize(original_image)
    elif effect == "HDR":
        current_image = hdr_effect(original_image)
    elif effect == "Edge":
        current_image = edge_effect(original_image)
    update_preview(current_image)

# ---------------- GUI DESIGN ---------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

root = ctk.CTk()
root.title("🎨 Ultimate Art Effects Studio")
root.geometry("1100x650")

original_image = None
current_image = None

btn_frame = ctk.CTkFrame(root)
btn_frame.pack(side="left", fill="y", padx=20, pady=20)

preview_frame = ctk.CTkFrame(root)
preview_frame.pack(side="right", padx=20, pady=20)

preview_label = ctk.CTkLabel(preview_frame, text="Preview will appear here", width=500, height=500)
preview_label.pack()

ctk.CTkLabel(btn_frame, text="🎨 Art Effects", font=("Arial", 22, "bold")).pack(pady=20)

ctk.CTkButton(btn_frame, text="📁 Open Image", command=choose_file, width=200).pack(pady=10)
ctk.CTkButton(btn_frame, text="✏ Pencil Sketch", command=lambda: apply_effect("Sketch"), width=200).pack(pady=10)
ctk.CTkButton(btn_frame, text="🎭 Cartoon", command=lambda: apply_effect("Cartoon"), width=200).pack(pady=10)
ctk.CTkButton(btn_frame, text="🌄 HDR Effect", command=lambda: apply_effect("HDR"), width=200).pack(pady=10)
ctk.CTkButton(btn_frame, text="🖊 Edge Art", command=lambda: apply_effect("Edge"), width=200).pack(pady=10)
ctk.CTkButton(btn_frame, text="💾 Save Result", command=save_output, width=200).pack(pady=40)

root.mainloop()
