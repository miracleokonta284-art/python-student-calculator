
import tkinter as tk


def click_button(value):
    current = display.get()

    if value == "C":
        display.delete(0, tk.END)

    elif value == "=":
        try:
            result = eval(current, {"__builtins__": {}}, {})
            display.delete(0, tk.END)
            display.insert(0, str(result))

        except Exception:
            display.delete(0, tk.END)
            display.insert(0, "Error")

    else:
        display.insert(tk.END, value)


window = tk.Tk()
window.title("Student Calculator")
window.geometry("320x450")
window.resizable(False, False)

display = tk.Entry(
    window,
    font=("Arial", 24),
    justify="right"
)
display.pack(fill="x", padx=10, pady=20, ipady=10)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"],
    ["="]
]

for row in buttons:
    frame = tk.Frame(window)
    frame.pack(expand=True, fill="both")

    for value in row:
        button = tk.Button(
            frame,
            text=value,
            font=("Arial", 18),
            command=lambda v=value: click_button(v)
        )
        button.pack(
            side="left",
            expand=True,
            fill="both",
            padx=2,
            pady=2
        )

window.mainloop()
