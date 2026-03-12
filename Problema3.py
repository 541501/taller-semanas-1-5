import random

while True:
    # Validar longitud
    longitud = int(input("Ingrese la longitud de la contraseña (8 a 20): "))
    
    while longitud < 8 or longitud > 20:
        print("Longitud inválida.")
        longitud = int(input("Ingrese la longitud de la contraseña (8 a 20): "))
    
    # Caracteres posibles
    mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    minusculas = "abcdefghijklmnopqrstuvwxyz"
    numeros = "0123456789"
    especiales = "!@#$%"
    
    todos = mayusculas + minusculas + numeros + especiales
    
    # Generar contraseña
    contraseña = ""
    for i in range(longitud):
        contraseña += random.choice(todos)
    
    print("Contraseña generada:", contraseña)
    
    # Preguntar si desea otra
    otra = input("¿Desea generar otra contraseña? (s/n): ")
    
    if otra.lower() != "s":
        print("Programa finalizado.")
        break