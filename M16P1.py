# Module 16 - Problem 1
# Piotr Olechno
# GUI version of Module 11 Problem 3 (sales report).
# A window asks for the salesperson's last name and sales, then shows
# the commission and next year's target in aligned columns.

import tkinter as tk
from tkinter import messagebox


def compute_commission(sales):
    """Return the commission (10% over $100,000, else 5%) and next year's target."""
    if sales > 100000:
        commission = sales * 0.10
    else:
        commission = sales * 0.05
    target = sales * 0.05
    return commission, target


def build_report(last_name, sales, commission, target):
    """Return the results as text with the labels and amounts lined up."""
    target_label = "Next year's target:"
    return (f"{'Salesperson:':<22}{last_name:>15}\n"
            f"{'Sales:':<22}${sales:>14,.2f}\n"
            f"{'Commission:':<22}${commission:>14,.2f}\n"
            f"{target_label:<22}${target:>14,.2f}")


def calculate():
    """Runs when Calculate is clicked: read the inputs, compute, and show the results."""
    last_name = name_entry.get().strip()
    if last_name == "":
        messagebox.showerror("Input error", "Please enter a last name.")
        return

    try:
        sales = float(sales_entry.get().replace(",", ""))
    except ValueError:
        messagebox.showerror("Input error", "Sales must be a number.")
        return

    commission, target = compute_commission(sales)
    report = build_report(last_name, sales, commission, target)

    results_label.config(text=report)
    print(report)
    print()


def clear():
    """Runs when Clear is clicked: empty the boxes and the results."""
    name_entry.delete(0, tk.END)
    sales_entry.delete(0, tk.END)
    results_label.config(text="")
    name_entry.focus()


# ---- Build the window ----
window = tk.Tk()
window.title("Sales Report")

tk.Label(window, text="Salesperson's last name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
name_entry = tk.Entry(window, width=20)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(window, text="Sales ($):").grid(row=1, column=0, sticky="e", padx=5, pady=5)
sales_entry = tk.Entry(window, width=20)
sales_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Button(window, text="Calculate", width=10, command=calculate).grid(row=2, column=0, pady=5)
tk.Button(window, text="Clear", width=10, command=clear).grid(row=2, column=1, pady=5)

# Courier is a fixed-width font, so the columns line up
results_label = tk.Label(window, text="", font=("Courier", 10), justify="left")
results_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

name_entry.focus()
window.mainloop()
