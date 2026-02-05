#Elabore um programa que receba a temperatura em Celsius e exiba em Kelvin e Fahrenheit.
celsius = float(input("Digite a temperatura em Celsius: "))
kelvin = celsius + 273.15
fahrenheit = (celsius * 9/5) + 32
print(f"Temperatura em Kelvin: {kelvin}")
print(f"Temperatura em Fahrenheit: {fahrenheit}")