# Programa para registrar 5 estudiantes

mayor_calificacion = -1
menor_calificacion = 6
est_mayor = ""
est_menor = ""
suma_calificaciones = 0

for i in range(5):
    print("Estudiante", i + 1)
    
    nombre = input("Ingrese el nombre: ")
    
    # Validar edad
    edad = int(input("Ingrese la edad: "))
    while edad < 5 or edad > 100:
        print("Edad inválida. Intente nuevamente.")
        edad = int(input("Ingrese la edad: "))
    
    # Validar calificación
    calificacion = float(input("Ingrese la calificación (0 a 5): "))
    while calificacion < 0 or calificacion > 5:
        print("Calificación inválida. Intente nuevamente.")
        calificacion = float(input("Ingrese la calificación (0 a 5): "))
    
    # Acumular calificaciones
    suma_calificaciones += calificacion
    
    # Mayor calificación
    if calificacion > mayor_calificacion:
        mayor_calificacion = calificacion
        est_mayor = nombre
    
    # Menor calificación
    if calificacion < menor_calificacion:
        menor_calificacion = calificacion
        est_menor = nombre

# Promedio
promedio = suma_calificaciones / 5

print("\nResultados:")
print("Estudiante con mayor calificación:", est_mayor, "-", mayor_calificacion)
print("Estudiante con menor calificación:", est_menor, "-", menor_calificacion)
print("Calificación promedio:", promedio)