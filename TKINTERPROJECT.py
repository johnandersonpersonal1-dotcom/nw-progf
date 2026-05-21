import tkinter as tk
import random
import string

def generate_password():
    # Define characters to use: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate an 12-character password
    password = "".join(random.choice(characters) for i in range(12))
    # Display password in the label
    result_label.config(text=password)

# Create the main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("300x200")

# UI Elements
title_label = tk.Label(root, text="Random Password Generator", font=("Arial", 12, "bold"))
title_label.pack(pady=10)

gen_button = tk.Button(root, text="Generate Password", command=generate_password)
gen_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Courier", 12), fg="blue")
result_label.pack(pady=20)

# Run the application
root.mainloop()
