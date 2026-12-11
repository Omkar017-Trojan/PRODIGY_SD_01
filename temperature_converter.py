#!/usr/bin/env python3
"""
Temperature Conversion Program with GUI
Converts temperatures between Celsius, Fahrenheit, and Kelvin scales.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class TemperatureConverterGUI:
    """GUI application for temperature conversion."""
    
    def __init__(self, root):
        """Initialize the main window and widgets."""
        self.root = root
        self.root.title("Temperature Converter")
        self.root.geometry("650x400")
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f0f0")
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create and arrange all widgets in the window."""
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="20 15 20 15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title label
        title_label = ttk.Label(
            main_frame,
            text="Temperature Converter",
            font=("Helvetica", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Input", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Temperature entry
        ttk.Label(input_frame, text="Temperature:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.temp_var = tk.StringVar()
        self.temp_entry = ttk.Entry(
            input_frame,
            textvariable=self.temp_var,
            width=15,
            font=("Helvetica", 11)
        )
        self.temp_entry.grid(row=0, column=1, padx=(0, 10))
        self.temp_entry.focus()
        
        # Unit combobox
        ttk.Label(input_frame, text="From Unit:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.unit_var = tk.StringVar(value="C")
        self.unit_combobox = ttk.Combobox(
            input_frame,
            textvariable=self.unit_var,
            values=["C", "F", "K"],
            width=5,
            state="readonly",
            font=("Helvetica", 11)
        )
        self.unit_combobox.grid(row=0, column=3, padx=(0, 10))
        self.unit_combobox.current(0)
        
        # Result section
        result_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        result_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Result labels and entries
        result_font = ("Helvetica", 10)
        readonly_state = "readonly"
        
        # Celsius result
        ttk.Label(result_frame, text="Celsius:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.celsius_result = tk.StringVar(value="—")
        self.celsius_entry = ttk.Entry(
            result_frame,
            textvariable=self.celsius_result,
            width=15,
            font=result_font,
            state=readonly_state
        )
        self.celsius_entry.grid(row=0, column=1, padx=(0, 20))
        
        # Fahrenheit result
        ttk.Label(result_frame, text="Fahrenheit:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.fahrenheit_result = tk.StringVar(value="—")
        self.fahrenheit_entry = ttk.Entry(
            result_frame,
            textvariable=self.fahrenheit_result,
            width=15,
            font=result_font,
            state=readonly_state
        )
        self.fahrenheit_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Kelvin result
        ttk.Label(result_frame, text="Kelvin:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.kelvin_result = tk.StringVar(value="—")
        self.kelvin_entry = ttk.Entry(
            result_frame,
            textvariable=self.kelvin_result,
            width=15,
            font=result_font,
            state=readonly_state
        )
        self.kelvin_entry.grid(row=0, column=5)
        
        # Button section
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=10)
        
        self.convert_btn = ttk.Button(
            button_frame,
            text="CONVERT",
            command=self.convert,
            width=12
        )
        self.convert_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.reset_btn = ttk.Button(
            button_frame,
            text="RESET",
            command=self.reset_fields,
            width=12
        )
        self.reset_btn.grid(row=0, column=1, padx=(0, 10))
        
        self.exit_btn = ttk.Button(
            button_frame,
            text="EXIT",
            command=self.root.destroy,
            width=12
        )
        self.exit_btn.grid(row=0, column=2)
        
        # Bind Enter key to convert
        self.temp_entry.bind("<Return>", lambda e: self.convert())
        self.root.bind("<Return>", lambda e: self.convert())
    
    def get_input(self):
        """
        Get and validate user input.
        
        """
        temp_str = self.temp_var.get().strip()
        unit = self.unit_var.get()
        
        if not temp_str:
            messagebox.showerror("Input Error", "Please enter a temperature value.")
            self.temp_entry.focus()
            return None, None
        
        try:
            temp = float(temp_str)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid number for temperature.")
            self.temp_entry.focus()
            return None, None
        
        return temp, unit
    
    def convert_temperature(self, temp, from_unit):
        """
        Convert temperature to all three scales.
        
        Args:
            temp: Temperature value
            from_unit: Source unit ('C', 'F', or 'K')
        
        Returns:
            dict: Dictionary with 'celsius', 'fahrenheit', 'kelvin' values
        """
        # First convert to Celsius
        if from_unit == "C":
            celsius = temp
        elif from_unit == "F":
            celsius = (temp - 32) * 5 / 9
        else:  # Kelvin
            celsius = temp - 273.15
        
        # Then convert Celsius to all other units
        fahrenheit = celsius * 9 / 5 + 32
        kelvin = celsius + 273.15
        
        return {
            'celsius': celsius,
            'fahrenheit': fahrenheit,
            'kelvin': kelvin
        }
    
    def display_results(self, celsius, fahrenheit, kelvin):
        """Update the result entry fields with formatted values."""
        # Format to 2 decimal places, but remove trailing zeros
        def format_temp(value):
            if value == int(value):
                return str(int(value))
            return f"{value:.2f}"
        
        self.celsius_result.set(f"{format_temp(celsius)} °C")
        self.fahrenheit_result.set(f"{format_temp(fahrenheit)} °F")
        self.kelvin_result.set(f"{format_temp(kelvin)} K")
    
    def convert(self):
        """Perform temperature conversion and display results."""
        temp, unit = self.get_input()
        
        if temp is None:
            return
        
        results = self.convert_temperature(temp, unit)
        
        self.display_results(
            results['celsius'],
            results['fahrenheit'],
            results['kelvin']
        )
    
    def reset_fields(self):
        """Clear all input and output fields."""
        self.temp_var.set("")
        self.unit_var.set("C")
        self.celsius_result.set("—")
        self.fahrenheit_result.set("—")
        self.kelvin_result.set("—")
        self.temp_entry.focus()


def main():
    """Application entry point."""
    root = tk.Tk()
    app = TemperatureConverterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()