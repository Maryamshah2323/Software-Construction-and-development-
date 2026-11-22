import tkinter as tk
from tkinter import messagebox


# Custom Exceptions
class TooHotCoffeeCupException(Exception):
    pass


class TooColdCoffeeCupException(Exception):
    pass


# Main Function
def check_temperature():

    try:
        temperature = float(temp_entry.get())

        if temperature >= 85:
            raise TooHotCoffeeCupException(
                "Too Hot Coffee Cup Exception!"
            )

        elif temperature <= 65:
            raise TooColdCoffeeCupException(
                "Too Cold Coffee Cup Exception!"
            )

        else:
            result_label.config(
                text="✓ Coffee Served Successfully!\nTemperature is Normal.",
                fg="#2ECC71"
            )

    except TooHotCoffeeCupException as e:
        result_label.config(
            text=str(e),
            fg="#FF5252"
        )

    except TooColdCoffeeCupException as e:
        result_label.config(
            text=str(e),
            fg="#4FC3F7"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid temperature!"
        )


# Main Window
root = tk.Tk()
root.title("Coffee Temperature Checker")
root.geometry("550x450")
root.configure(bg="#14213D")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="☕ COFFEE TEMPERATURE CHECKER",
    font=("Arial", 19, "bold"),
    bg="#14213D",
    fg="#FCA311"
)
heading.pack(pady=30)


# Instruction
instruction = tk.Label(
    root,
    text="Enter Coffee Temperature (°C)",
    font=("Arial", 13),
    bg="#14213D",
    fg="white"
)
instruction.pack(pady=10)


# Input Box
temp_entry = tk.Entry(
    root,
    font=("Arial", 18),
    justify="center",
    width=18,
    bg="#E5E5E5",
    fg="#14213D"
)
temp_entry.pack(pady=10)


# Button
check_button = tk.Button(
    root,
    text="CHECK TEMPERATURE",
    font=("Arial", 12, "bold"),
    bg="#FCA311",
    fg="#14213D",
    activebackground="#FFD166",
    command=check_temperature,
    width=22,
    height=2,
    cursor="hand2"
)
check_button.pack(pady=20)


# Result
result_label = tk.Label(
    root,
    text="Waiting for Temperature...",
    font=("Arial", 13, "bold"),
    bg="#14213D",
    fg="white",
    wraplength=450
)
result_label.pack(pady=20)


# Footer
footer = tk.Label(
    root,
    text="Standard Temperature: 66°C - 84°C",
    font=("Arial", 10),
    bg="#14213D",
    fg="#ADB5BD"
)
footer.pack(pady=10)


root.mainloop()