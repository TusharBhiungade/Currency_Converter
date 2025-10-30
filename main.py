
import tkinter as tk  
from tkinter import ttk, messagebox  # Themed widgets and popup dialogs
import requests                      # For making API requests
# Define the main application class
class CurrencyConverterApp:
    def __init__(self, root):
        self.root = root                           # Reference to the main Tkinter window
        self.root.title("💱 Currency Converter")  
        self.root.geometry("350x300")              
        self.root.resizable(False, False)          # Prevent resizing

        # API endpoint to get latest exchange rates (base currency is USD)
        self.api_url = "https://api.exchangerate-api.com/v4/latest/USD"

        # Load currency codes from API
        self.currencies = self.get_currencies()

        

        # Label for "From Currency"
        ttk.Label(root, text="From Currency:").pack(pady=5)
        
        # Dropdown for selecting the source currency
        self.from_currency = ttk.Combobox(root, values=self.currencies, state="readonly")
        self.from_currency.pack()

        # Label for "To Currency"
        ttk.Label(root, text="To Currency:").pack(pady=5)
        
        # Dropdown for selecting the target currency
        self.to_currency = ttk.Combobox(root, values=self.currencies, state="readonly")
        self.to_currency.pack()

        # Label for "Amount"
        ttk.Label(root, text="Amount:").pack(pady=5)
        # Entry box for the user to enter the amount to convert
        self.amount_entry = ttk.Entry(root)
        self.amount_entry.pack()

        # Button to perform conversion
        self.convert_button = ttk.Button(root, text="Convert", command=self.convert_currency)
        self.convert_button.pack(pady=15)

        # Label to show conversion result
        self.result_label = ttk.Label(root, text="", font=("Arial", 12, "bold"))
        self.result_label.pack()

    # Method to get list of available currencies from the API
    def get_currencies(self):
        try:
         # Send GET request to the API
            response = requests.get(self.api_url)
            data = response.json()                    # Parse JSON response
            return list(data['rates'].keys())         # Return list of currency codes
        except Exception as e:
         # If error occurs, show an error message box
            messagebox.showerror("Error", f"Failed to load currencies.\n{e}")
            return []                                 # Return empty list if failed

    # Method to convert currency based on user input
    def convert_currency(self):
        from_curr = self.from_currency.get()           # Get selected "from" currency
        to_curr = self.to_currency.get()               # Get selected "to" currency
        amount = self.amount_entry.get()               # Get the amount to convert

        # Check if all fields are filled
        if not from_curr or not to_curr or not amount:
            messagebox.showwarning("Input Error", "Please fill all fields.")
            return

        try:
            amount = float(amount)                    # Convert input to float
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid number.")
            return

        try:
            # Make API call to get rates based on selected "from" currency
            response = requests.get(f"https://api.exchangerate-api.com/v4/latest/{from_curr}")
            data = response.json()
            rate = data['rates'][to_curr]              # Get exchange rate to target currency
            result = amount * rate                     # Perform conversion

            # Display result in result label
            self.result_label.config(text=f"{amount} {from_curr} = {result:.2f} {to_curr}")
        except Exception as e:
            # Show error if conversion fails
            messagebox.showerror("Conversion Error", f"Failed to convert currency.\n{e}")

# Main program execution
if __name__ == "__main__":
    root = tk.Tk()                                    # Create main window
    app = CurrencyConverterApp(root)                  # Instantiate the app
    root.mainloop()                                   # Run the Tkinter event loop





 