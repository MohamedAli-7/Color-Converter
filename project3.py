import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk
import matplotlib.pyplot as plt


img_path = None
current_img = None


def update_status(msg):
    status_label.config(text=f"  Status: {msg}")

def show_image(img_array):
    global current_img
    current_img = img_array

    pil_img = Image.fromarray(img_array)
    pil_img.thumbnail((480, 400))
    tk_img = ImageTk.PhotoImage(pil_img)

    img_label.config(image=tk_img, text="")
    img_label.image = tk_img


def upload_image():
    global img_path
    path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
    )
    if path:
        img_path = path
        img = cv2.imread(img_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        show_image(img_rgb)
        update_status(f"Loaded image -> {path.split('/')[-1]}")


def reset_image():
    if img_path:
        img = cv2.imread(img_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        show_image(img_rgb)
        update_status("Reset to original RGB image")


def save_image():
    if current_img is not None:
        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg")]
        )
        if save_path:
            Image.fromarray(current_img).save(save_path)
            messagebox.showinfo("Saved", "Image saved successfully!")
            update_status(f"Saved -> {save_path.split('/')[-1]}")


def to_grayscale():
    if img_path:
        gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        show_image(gray)
        update_status("Lab 3: Converted to Grayscale")

def to_binary():
    if img_path:
        gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        thresh = 128
        binary = cv2.threshold(gray, thresh, 255, cv2.THRESH_BINARY)[1]
        show_image(binary)
        update_status(f"Lab 3: Converted to Binary (Threshold = {thresh})")

def resize_img():
    if img_path:
        img = Image.open(img_path).convert("RGB")
        img.thumbnail((340, 200))
        show_image(np.array(img))
        update_status("Lab 3: Resized image (max 340x200)")

def rotate_img():
    if current_img is not None:
        rotated_image = cv2.rotate(current_img, cv2.ROTATE_90_COUNTERCLOCKWISE)
        show_image(rotated_image)
        update_status("Lab 3: Rotated 90° Counter-Clockwise")


def to_cmy():
    if img_path:
        image = cv2.imread(img_path)
        image = image / 255.0
        B, G, R = cv2.split(image)
        C = 1 - R
        M = 1 - G
        Y = 1 - B
        cmy_image = cv2.merge([C, M, Y])
        cmy_image = (cmy_image * 255).astype(np.uint8)
        show_image(cmy_image)
        update_status("Lab 6: Converted to CMY")

def to_cmyk():
    if img_path:
        bgr_image = cv2.imread(img_path)
        rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
        rgb_image = rgb_image / 255.0
        r, g, b = cv2.split(rgb_image)

        k = 1 - np.maximum(np.maximum(r, g), b)
        c = (1 - r - k) / (1 - k + 1e-10)
        m = (1 - g - k) / (1 - k + 1e-10)
        y = (1 - b - k) / (1 - k + 1e-10)

        cmyk_image = cv2.merge([c, m, y, k])
        cmyk_image = (cmyk_image * 255).astype(np.uint8)

        pil_cmyk = Image.fromarray(cmyk_image, mode="CMYK").convert("RGB")
        show_image(np.array(pil_cmyk))
        update_status("Lab 6: Converted to CMYK")


def show_histogram():
    if current_img is not None:
        plt.figure(figsize=(7, 4))
        if current_img.ndim == 2:
            plt.hist(current_img.ravel(), bins=256, range=[0, 256], color="gray")
            plt.title("Grayscale / Binary Histogram")
        else:
            colors = ("red", "green", "blue")
            for i, col in enumerate(colors):
                plt.hist(current_img[:, :, i].ravel(), bins=256, range=[0, 256], color=col, alpha=0.5, label=col.upper())
            plt.legend()
            plt.title("RGB Histogram")
        plt.xlabel("Pixel Intensity")
        plt.ylabel("Frequency")
        plt.grid(True, alpha=0.3)
        plt.show()
        update_status("Displayed Histogram")


window = tk.Tk()
window.title("Color Converter")
window.geometry("900x680")
window.configure(bg="#181825")

header = tk.Label(
    window,
    text="Color Converter",
    font=("Segoe UI", 18, "bold"),
    bg="#181825",
    fg="#cdd6f4",
    pady=8
)
header.pack()


top_controls = tk.Frame(window, bg="#24273a", padx=12, pady=8)
top_controls.pack(pady=4, padx=20, fill=tk.X)

common_btn = {
    "font": ("Segoe UI", 10, "bold"),
    "bg": "#363a4f",
    "fg": "#cad3f5",
    "activebackground": "#494d64",
    "activeforeground": "#ffffff",
    "bd": 0,
    "padx": 12,
    "pady": 6,
    "cursor": "hand2"
}

tk.Button(top_controls, text="Upload Image", command=upload_image,
          bg="#8aadf4", fg="#181825", font=("Segoe UI", 10, "bold"), bd=0, padx=12, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=5)
tk.Button(top_controls, text="Reset", command=reset_image, **common_btn).pack(side=tk.LEFT, padx=5)
tk.Button(top_controls, text="Save Image", command=save_image,
          bg="#a6da95", fg="#181825", font=("Segoe UI", 10, "bold"), bd=0, padx=12, pady=6, cursor="hand2").pack(side=tk.LEFT, padx=5)
tk.Button(top_controls, text="Histogram", command=show_histogram, **common_btn).pack(side=tk.LEFT, padx=5)


labs_container = tk.Frame(window, bg="#181825")
labs_container.pack(pady=6, padx=20, fill=tk.X)


lab3_box = tk.Frame(labs_container, bg="#24273a", padx=12, pady=8)
lab3_box.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)

tk.Label(lab3_box, text="Lab 3", font=("Segoe UI", 11, "bold"),
         bg="#24273a", fg="#f5bde6").grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 6))

tk.Button(lab3_box, text="Grayscale", command=to_grayscale, **common_btn).grid(row=1, column=0, padx=4, pady=2)
tk.Button(lab3_box, text="Binary", command=to_binary, **common_btn).grid(row=1, column=1, padx=4, pady=2)
tk.Button(lab3_box, text="Resize", command=resize_img, **common_btn).grid(row=1, column=2, padx=4, pady=2)
tk.Button(lab3_box, text="Rotate 90°", command=rotate_img, **common_btn).grid(row=1, column=3, padx=4, pady=2)


lab6_box = tk.Frame(labs_container, bg="#24273a", padx=12, pady=8)
lab6_box.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X)

tk.Label(lab6_box, text="Lab 6", font=("Segoe UI", 11, "bold"),
         bg="#24273a", fg="#eed49f").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

tk.Button(lab6_box, text="CMY", command=to_cmy, **common_btn).grid(row=1, column=0, padx=4, pady=2)
tk.Button(lab6_box, text="CMYK", command=to_cmyk, **common_btn).grid(row=1, column=1, padx=4, pady=2)


display_frame = tk.Frame(window, bg="#1e1e2e", padx=10, pady=10)
display_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=8)

img_label = tk.Label(
    display_frame,
    text="اضغط Upload Image لرفع صورة والبدء في المعالجة",
    font=("Segoe UI", 12),
    bg="#11111b",
    fg="#a6adc8"
)
img_label.pack(expand=True, fill=tk.BOTH)


status_label = tk.Label(
    window,
    text="  Status: Ready",
    font=("Segoe UI", 10),
    bg="#11111b",
    fg="#a6adc8",
    anchor="w",
    pady=6
)
status_label.pack(fill=tk.X, side=tk.BOTTOM)

window.mainloop()