import tkinter as tk

def convert_length():
    try:
        inches = float(entry_inch.get())
        cm = inches * 2.54
        result_label.config(text=f"{cm:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number")

window = tk.Tk()
window.title("Length converter app")
window.geometry("400x400")

# Label
label_inch = tk.Label(window, text="Enter length in inches:")
label_inch.pack(pady=10)

# widget
entry_inch = tk.Entry(window)
entry_inch.pack(pady=5)

# Button to convert
convert_btn = tk.Button(window, text="Convert", command=convert_length)
convert_btn.pack(pady=10)

# Result label
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=20)

window.mainloop()