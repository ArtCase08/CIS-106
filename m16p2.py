
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

SALES_TAX_RATE = 0.07

# results file is saved in the same folder as this program
RESULTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "car_sales_results.txt")


# Returns the percent off MSRP for a car (same order as Module 10 code):
# all electric vehicles 30%, Honda Accord 10%, Toyota Rav4 15%, all others 5%
def get_pct_off(make, model, electric):
    if electric.upper() == "Y":
        pct_off = 0.30
    elif make.lower() == "honda" and model.lower() == "accord":
        pct_off = 0.10
    elif make.lower() == "toyota" and model.lower() == "rav4":
        pct_off = 0.15
    else:
        pct_off = 0.05
    return pct_off


# Computes the out-the-door price: MSRP minus the discount, then add 7% sales tax.
# Same function as Module 10 Problem 3 - returns the total
def compute_otd_price(msrp, make, model, electric):
    pct_off = get_pct_off(make, model, electric)
    new_msrp = msrp - (msrp * pct_off)
    total = new_msrp * (1 + SALES_TAX_RATE)     # add 7% sales tax
    return total


# Saves one result row to the results file.
# If the file is new, creates it and writes the column header first.
# If the file already exists, appends the row to the end.
# Returns "created" or "appended" so the window can tell the user which happened
def save_result_to_file(header, row):
    file_exists = os.path.exists(RESULTS_FILE)
    if file_exists:
        with open(RESULTS_FILE, "a") as results_file:
            results_file.write(row)
        return "appended"
    else:
        with open(RESULTS_FILE, "w") as results_file:
            results_file.write("Car Out-the-Door Price Results\n")
            results_file.write(f"File created {datetime.now():%m/%d/%Y %I:%M %p}\n\n")
            results_file.write(header)
            results_file.write(row)
        return "created"


# The main window: input boxes, buttons, the results table and the running totals
class CarPriceApp:

    # Builds all the widgets and sets the running totals to zero
    def __init__(self, window):
        self.window = window
        self.window.title("Car Out-the-Door Price Calculator")

        self.total_msrp = 0.0
        self.total_sales = 0.0
        self.car_count = 0

        # input section 
        input_frame = tk.LabelFrame(window, text="Enter Car Info", padx=10, pady=10)
        input_frame.pack(padx=10, pady=10, fill="x")

        tk.Label(input_frame, text="Make:").grid(row=0, column=0, sticky="e", pady=3)
        self.make_entry = tk.Entry(input_frame, width=25, bg="white", fg="black",
                                   insertbackground="black")
        self.make_entry.grid(row=0, column=1, sticky="w", pady=3)

        tk.Label(input_frame, text="Model:").grid(row=1, column=0, sticky="e", pady=3)
        self.model_entry = tk.Entry(input_frame, width=25, bg="white", fg="black",
                                    insertbackground="black")
        self.model_entry.grid(row=1, column=1, sticky="w", pady=3)

        tk.Label(input_frame, text="Electric vehicle?").grid(row=2, column=0, sticky="e", pady=3)
        self.electric = tk.StringVar(value="N")
        ev_frame = tk.Frame(input_frame)
        ev_frame.grid(row=2, column=1, sticky="w")
        tk.Radiobutton(ev_frame, text="Y", variable=self.electric, value="Y").pack(side="left")
        tk.Radiobutton(ev_frame, text="N", variable=self.electric, value="N").pack(side="left")

        tk.Label(input_frame, text="MSRP ($):").grid(row=3, column=0, sticky="e", pady=3)
        self.msrp_entry = tk.Entry(input_frame, width=25, bg="white", fg="black",
                                   insertbackground="black")
        self.msrp_entry.grid(row=3, column=1, sticky="w", pady=3)

        # buttons 
        button_frame = tk.Frame(window)
        button_frame.pack(pady=5)
        tk.Button(button_frame, text="Calculate", width=12,
                  command=self.calculate_price).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear Inputs", width=12,
                  command=self.clear_inputs).pack(side="left", padx=5)
        tk.Button(button_frame, text="Quit", width=12,
                  command=window.destroy).pack(side="left", padx=5)

        # pressing Enter does the same thing as clicking Calculate
        window.bind("<Return>", lambda event: self.calculate_price())

        # results table 
        results_frame = tk.LabelFrame(window, text="Results", padx=10, pady=10)
        results_frame.pack(padx=10, pady=10, fill="both", expand=True)
        self.results_text = tk.Text(results_frame, width=95, height=12, font=("Courier", 10))
        self.results_text.pack(fill="both", expand=True)
        self.results_text.insert("end", self.format_header())
        self.results_text.config(state="disabled")

        # running totals 
        self.totals_label = tk.Label(window, font=("Courier", 10, "bold"), justify="left")
        self.totals_label.pack(padx=10, pady=(0, 10), anchor="w")
        self.update_totals_label()

        # file status line 
        self.file_status_label = tk.Label(window, fg="lime green", justify="left", font=("Helvetica", 13, "bold"),
                                          text=f"Results will be saved to: {RESULTS_FILE}")
        self.file_status_label.pack(padx=10, pady=(0, 10), anchor="w")

        self.make_entry.focus()

    # Returns the column header lines for the results table
    def format_header(self):
        header = (f"{'Make':<13}{'Model':<16}{'EV':<4}{'MSRP':>12}{'Disc %':>8}"
                  f"{'Discount':>12}{'Tax':>11}{'Out-the-Door':>15}\n")
        return header + "-" * 91 + "\n"

    # Returns one aligned row of the results table for a car
    def format_result_row(self, make, model, electric, msrp, pct_off,
                          discount_amount, sales_tax, otd_price):
        # make and model are cut to fit their columns so the table stays lined up
        return (f"{make[:12]:<13}{model[:15]:<16}{electric:<4}{msrp:>12,.2f}{pct_off:>8.0%}"
                f"{discount_amount:>12,.2f}{sales_tax:>11,.2f}{otd_price:>15,.2f}\n")

    # Reads and checks the inputs, computes the price, adds a row to the table,
    # saves the row to the results file and updates the running totals. Shows an error box if an input is bad.
    def calculate_price(self):
        make = self.make_entry.get().strip()
        model = self.model_entry.get().strip()
        electric = self.electric.get()

        if make == "" or model == "":
            messagebox.showerror("Missing Input", "Please enter both a make and a model.")
            return

        try:
            msrp = float(self.msrp_entry.get().replace(",", "").replace("$", ""))
        except ValueError:
            messagebox.showerror("Invalid MSRP", "MSRP must be a number, like 32000 or 32000.50")
            return
        if msrp <= 0:
            messagebox.showerror("Invalid MSRP", "MSRP must be greater than 0.")
            return

        # compute_otd_price does the actual math (same as Module 10);
        # pct_off, discount and tax are worked out here just for the results table
        otd_price = compute_otd_price(msrp, make, model, electric)
        pct_off = get_pct_off(make, model, electric)
        discount_amount = msrp * pct_off
        sales_tax = (msrp - discount_amount) * SALES_TAX_RATE

        self.total_msrp += msrp
        self.total_sales += otd_price
        self.car_count += 1

        row = self.format_result_row(make, model, electric, msrp, pct_off,
                                     discount_amount, sales_tax, otd_price)
        self.results_text.config(state="normal")
        self.results_text.insert("end", row)
        self.results_text.see("end")
        self.results_text.config(state="disabled")

        try:
            file_action = save_result_to_file(self.format_header(), row)
            if file_action == "created":
                self.file_status_label.config(fg="lime green",
                                              text=f"Created new file and saved: {RESULTS_FILE}")
            else:
                self.file_status_label.config(fg="lime green",
                                              text=f"Appended to existing file: {RESULTS_FILE}")
        except OSError as error:
            self.file_status_label.config(fg="red", text=f"Could not save to file: {error}")

        self.update_totals_label()
        self.clear_inputs()

    # Refreshes the totals line under the table
    def update_totals_label(self):
        self.totals_label.config(
            text=f"Cars entered: {self.car_count}    "
                 f"Total MSRP: ${self.total_msrp:,.2f}    "
                 f"Total sale price: ${self.total_sales:,.2f}")

    # Empties the input boxes, resets EV to N and puts the cursor back in Make
    def clear_inputs(self):
        self.make_entry.delete(0, "end")
        self.model_entry.delete(0, "end")
        self.msrp_entry.delete(0, "end")
        self.electric.set("N")
        self.make_entry.focus()


# Starts the program by creating the window and running it
def main():
    window = tk.Tk()
    CarPriceApp(window)
    window.mainloop()


main()
