def convert_temperature():
    temperature = float(input("Enter temperature value: "))
    unit = input("Enter unit (C for Celsius, F for Fahrenheit): ")

    if unit.upper() == "C":
        converted_temperature = temperature * 9/5 + 32
        print(f"{temperature}°C is equal to {converted_temperature}°F")
    elif unit.upper() == "F":
        converted_temperature = (temperature - 32) * 5/9
        print(f"{temperature}°F is equal to {converted_temperature}°C")
    else:
        print("Invalid unit. Please enter C for Celsius or F for Fahrenheit.")

convert_temperature()
 