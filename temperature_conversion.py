# Task-01: Temperature Conversion Program
# Internship Domain: Software Development
# Company: Prodigy Infotech 

temperature = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C / F / K): ").upper()

if unit == "C":
    fahrenheit = (temperature * 9/5) + 32
    kelvin = temperature + 273.15
    print("Fahrenheit:", fahrenheit)
    print("Kelvin:", kelvin)

elif unit == "F":
    celsius = (temperature - 32) * 5/9
    kelvin = celsius + 273.15
    print("Celsius:", celsius)
    print("Kelvin:", kelvin)

elif unit == "K":
    celsius = temperature - 273.15
    fahrenheit = (celsius * 9/5) + 32
    print("Celsius:", celsius)
    print("Fahrenheit:", fahrenheit)

else:
    print("Invalid unit! Please enter C, F, or K.")   