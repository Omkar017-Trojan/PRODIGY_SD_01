# Temperature Conversion Program

A Python GUI application that converts temperatures between Celsius, Fahrenheit, and Kelvin scales.

## Features

- Converts temperatures between Celsius (°C), Fahrenheit (°F), and Kelvin (K)
- User-friendly graphical interface
- Real-time validation of input values
- Clear display of conversion results
- Support for multiple conversions

## Requirements

- Python 3.6 or higher
- Tkinter (included with standard Python installation)

## Installation

No external packages are required. The application uses only built-in Python libraries:
- `tkinter` - GUI framework
- `tkinter.ttk` - Themed widgets

## Usage

### Running the Application

```bash
python temperature_converter.py
```

### How to Use

1. Enter the temperature value in the input field
2. Select the source unit (Celsius, Fahrenheit, or Kelvin) from the dropdown
3. Click the **CONVERT** button
4. View the converted values in the Results section

### Conversion Formulas

- **Celsius to Fahrenheit**: °F = (°C × 9/5) + 32
- **Celsius to Kelvin**: K = °C + 273.15
- **Fahrenheit to Celsius**: °C = (°F - 32) × 5/9
- **Fahrenheit to Kelvin**: K = (°F + 459.67) × 5/9
- **Kelvin to Celsius**: °C = K - 273.15
- **Kelvin to Fahrenheit**: °F = K × 9/5 - 459.67

## Example Conversions

| Input | Celsius | Fahrenheit | Kelvin |
|-------|---------|------------|--------|
| 0°C   | 0 °C    | 32 °F      | 273.15 K |
| 100°C | 100 °C  | 212 °F     | 373.15 K |
| 32°F  | 0 ℃     | 32 °F      | 273.15 K |
| 273.15K | 0 °C  | 32 °F      | 273.15 K |

## Program Structure

```
temperature_converter.py
├── TemperatureConverterGUI Class
│   ├── __init__()          - Initialize window and widgets
│   ├── create_widgets()    - Build UI elements
│   ├── get_input()         - Retrieve and validate user input
│   ├── convert()           - Trigger conversion process
│   ├── convert_temperature() - Perform actual temperature conversions
│   ├── display_results()   - Show converted values
│   └── reset_fields()      - Clear all input fields
├── Conversion Functions
│   └── Built into convert_temperature() method
└── main()                 - Application entry point
```

## GUI Layout

```
┌─────────────────────────────────────┐
│  Temperature Converter             │
├─────────────────────────────────────┤
│  Input                              │
│  Temperature: [_______]  [C/F/K]  │
├─────────────────────────────────────┤
│  Results                            │
│  Celsius:    [_________]           │
│  Fahrenheit: [_________]           │
│  Kelvin:     [_________]           │
├─────────────────────────────────────┤
│  [ CONVERT ]   [ RESET ] [ EXIT ]   │
└─────────────────────────────────────┘
```

## Error Handling

- Displays error message if temperature field is empty
- Displays error message if temperature value is not a valid number
- Input validation prevents non-numeric entries

## Keyboard Shortcuts

- **Enter**: Convert temperature
- **Escape** or **Window Close button**: Exit application

## License

This project is provided for educational purposes as part of an internship task.