import tkinter as tk
from tkinter import filedialog, messagebox
import csv
import os
from random import choice
# Simulate AI prediction (replace with real ML model for production)
def classify_image(image_path):
    # Placeholder: mimic AI prediction by filename
    if "plastic" in image_path.lower():
        return "Plastic"
    elif "organic" in image_path.lower():
        return "Organic"
    elif "metal" in image_path.lower():
        return "Metal"
    elif "paper" in image_path.lower():
        return "Paper"
    else:
        return choice(["Plastic", "Organic", "Metal", "Paper"]) # Simulate AI guess

# List of green workforce workers
workers = ["Alice", "Bob", "Carlos", "Dana"]

CSV_FILE = "waste_classification_log.csv"

# Create CSV header if file doesn't exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Image", "Prediction", "Assigned Worker"])

def save_to_csv(image_path, prediction, worker):
    with open(CSV_FILE, "a", newline='') as f:
        writer = csv.writer(f)
        writer.writerow([os.path.basename(image_path), prediction, worker])

def select_image():
    file_path = filedialog.askopenfilename(title="Select an Image", filetypes=[("Image files", "*.jpg *.png *.jpeg")])
    if file_path:
        prediction = classify_image(file_path)
        worker = choice(workers)  # Assign to a random workforce member
        save_to_csv(file_path, prediction, worker)
        output_label.config(text=f"Prediction: {prediction}\nAssigned to: {worker}")
        messagebox.showinfo("Result", f"Image classified as: {prediction}\nAssigned to: {worker}\nSaved to CSV.")

root = tk.Tk()
root.title("Smart Waste Management: AI & Green Workforce")

tk.Label(root, text="Smart Waste Management System\n(AI + Green Workforce)", font=("Arial", 14)).pack(pady=10)
tk.Button(root, text="Select Waste Image", command=select_image, font=("Arial", 12)).pack(pady=10)
output_label = tk.Label(root, text="", font=("Arial", 12))
output_label.pack(pady=10)

root.mainloop()