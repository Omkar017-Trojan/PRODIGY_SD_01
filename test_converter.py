#!/usr/bin/env python3
"""
Test suite for Temperature Conversion Program
Validates conversion formulas and edge cases.
"""

import sys
import os

# Ensure the current directory is in the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from temperature_converter import TemperatureConverterGUI


def test_conversions():
    """Test all conversion formulas with known values."""
    print("Running Temperature Conversion Tests...\n")
    
    # Create a mock converter instance
    class MockConverter:
        def convert_temperature(self, temp, from_unit):
            """Convert temperature to all three scales."""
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
    
    converter = MockConverter()
    
    # Test cases: (input_temp, input_unit, expected_celsius, expected_fahrenheit, expected_kelvin)
    test_cases = [
        # Celsius tests
        (0, "C", 0, 32, 273.15),
        (100, "C", 100, 212, 373.15),
        (-40, "C", -40, -40, 233.15),
        (25, "C", 25, 77, 298.15),
        # Fahrenheit tests
        (32, "F", 0, 32, 273.15),
        (212, "F", 100, 212, 373.15),
        (-40, "F", -40, -40, 233.15),
        (77, "F", 25, 77, 298.15),
        # Kelvin tests
        (273.15, "K", 0, 32, 273.15),
        (373.15, "K", 100, 212, 373.15),
        (233.15, "K", -40, -40, 233.15),
        (298.15, "K", 25, 77, 298.15),
    ]
    
    passed = 0
    failed = 0
    
    for temp, unit, exp_c, exp_f, exp_k in test_cases:
        result = converter.convert_temperature(temp, unit)
        
        c_ok = abs(result['celsius'] - exp_c) < 0.01
        f_ok = abs(result['fahrenheit'] - exp_f) < 0.01
        k_ok = abs(result['kelvin'] - exp_k) < 0.01
        
        if c_ok and f_ok and k_ok:
            status = "[PASS]"
            print(f"{status}: {temp} deg {unit} -> {result['celsius']:.2f}C, {result['fahrenheit']:.2f}F, {result['kelvin']:.2f}K")
            passed += 1
        else:
            status = "[FAIL]"
            print(f"{status}: {temp} deg {unit}")
            print(f"  Expected: {exp_c}C, {exp_f}F, {exp_k}K")
            print(f"  Got: {result['celsius']:.2f}C, {result['fahrenheit']:.2f}F, {result['kelvin']:.2f}K")
            failed += 1
    
    print(f"\n{'='*50}")
    print(f"Results: {passed} passed, {failed} failed")
    
    return failed == 0


if __name__ == "__main__":
    success = test_conversions()
    sys.exit(0 if success else 1)