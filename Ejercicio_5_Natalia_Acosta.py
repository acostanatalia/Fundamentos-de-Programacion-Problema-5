
# Problema 5: Clasificación de jornada laboral
# Estudiante: Natalia Acosta
# Grupo: 213022_947

#------------------Matriz----------------------
# Inicialización de la matriz vacía
matriz_empleados = []


# Función para registrar los Recursos (nombre de empleados) y las horas trabajadas
def registrar_empleados(matriz):

    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    for i in range(4):

        print(f"\nRegistro del empleado {i + 1}")

        # Validación del nombre
        nombre: str = input("Ingrese el nombre del empleado: ").strip()

        while nombre == "" or not nombre.replace(" ", "").isalpha():

            print("Error: ingrese un nombre válido, únicamente con letras.")
            nombre = input("Ingrese el nombre del empleado: ").strip()
        
        fila = [nombre]

        # Registro de las horas trabajadas
        for dia in dias:

            while True:
                try:
                    horas = float(input(f"Horas trabajadas el {dia}: "))

                    if 0 <= horas <= 24:
                        fila.append(horas)
                        break
                    else:
                        print("Ingrese un valor entre 0 y 24 horas.")

                except ValueError:
                    print("Error: debe ingresar un valor numérico.")

        # Agregar el empleado a la matriz
        matriz.append(fila)


# Función para calcular y clasificar la jornada laboral
def clasificar_jornada(matriz):

    for empleado in matriz:

        nombre = empleado[0]
        total_horas = sum(empleado[1:])

        # Clasificación de la jornada laboral
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        # Mostrar los resultados
        print(f"\nNombre del empleado: {nombre}")
        print(f"Total de horas semanales: {total_horas:g}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 45)


# Programa principal
print("=" * 45)
print("REGISTRO SEMANAL DE HORAS TRABAJADAS")
print("=" * 45)

registrar_empleados(matriz_empleados)

print("\n" + "=" * 45)
print("REPORTE SEMANAL DE JORNADAS LABORALES")
print("=" * 45)

clasificar_jornada(matriz_empleados)
