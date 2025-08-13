print("Hola mundo desde python")
# Variables numericas
edad = 25 # Entero
altura = 1.75 # Flotante
bandera = True # Booleano
nombre = "Bruno Diaz" # String
print("\nprint tradicional")
print("--------------------------")
print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Estoy vivo:", bandera)
# Segunda forma de imprimir
print("\nprint moderno")
print("--------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")

# Entrada de datos
print("\nEntrada de datos")
print("--------------------------")
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
altura= float(input("Ingresa tu altura: "))
bandera = input("Estoy vivo? (True/False):")
# Segunda forma de imprimir
print("\nprint moderno")
print("--------------------------")
print(f"Mi nombre es: {nombre}")
print(f"Mi edad es: {edad}")
print(f"Mi altura es: {altura}")
print(f"Estoy vivo: {bandera}")