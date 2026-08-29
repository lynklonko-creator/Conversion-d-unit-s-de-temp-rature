#Les différentes définitions de convertions des températures
def convert_Celsius_to_kelvin(Celsius):
    kelvin = Celsius + 273.15
    return kelvin
def convert_kelvin_to_Celsius(Celsius):
    kelvin = Celsius + 273.15
    return kelvin
def convert_kelvin_to_Fahrenheit(kelvin):
    fahrenheit = (kelvin - 273.15) * 9 / 5 + 32
    return fahrenheit
def convert_Fahrenheit_to_Celsius(fahrenheit):
    Celsius = (fahrenheit - 32) * 5 / 9
    return Celsius
def convert_Celsius_to_Fahrenheit(Celsius):
    fahrenheit = (Celsius * 9 / 5) + 32
    return fahrenheit
def convert_Fahrenheit_to_kelvin(Fahrenheit):
    Kelvin = (Fahrenheit - 32) * 5 / 9 + 273.15
    return Kelvin

#Propositions des types de convertions
print("CONVERTISSEUR DE TEMPERATURE")
choices= int(input("CHOISISSEZ VOTRE CHOIX DE CONVERSION"
                   "1. De Celsius à Kelvin "
                   "2. De Celsius à Fahrenheit "
                   "3. De Kelvin à Fahrenheit "
                   "4. De Kelvin à Celsius "
                   "5. De Fahrenheit à Celsius "
                   "6. De Fahrenheit à Kelvin "
                  ))
#Application de la convertions choisis et affichage du résultat
if choices == 1:
    Celsius=float(input("Quelle est la température en Celsius? "))
    kelvin=convert_Celsius_to_kelvin(Celsius)
    print("La température en Kelvin est", kelvin)
elif choices == 2:
    Celsius=float(input("Quelle est la température en Celsius ? "))
    Fahrenheit = convert_Celsius_to_Fahrenheit(Celsius)
    print("La température en Kelvin est : ",Fahrenheit)
elif choices == 3:
    kelvin=float(input("Quelle est la température en Kelvin ? "))
    Fahrenheit = convert_kelvin_to_Fahrenheit(kelvin)
    print("La température en Fahrenheit est : ",Fahrenheit)
elif choices == 4:
    kelvin=float(input("Quelle est la température en Kelvin ? "))
    Celsius= convert_Celsius_to_kelvin(kelvin)
    print("La température en Celsius est : ",Celsius)
elif choices == 5:
    Fahrenheit = float(input("Quelle est la température en Fahrenheit ? "))
    Celsius = convert_Fahrenheit_to_Celsius(Fahrenheit)
    print("La température en Celsius est : ",Celsius)
else:
    Fahrenheit = float(input("Quelle est la température en Fahrenheit ? "))
    kelvin=convert_Fahrenheit_to_kelvin(Fahrenheit)
    print("La température en kelvin est : ",kelvin)
