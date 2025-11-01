import math

def imprimir_hola_mundo():
    print("hola mundo!")

print("\n--- actividad 1 ---")
imprimir_hola_mundo()

# -----------------------------------------------------------------

def saludar_usuario(nombre):
    return f"hola {nombre}!"

print("\n--- actividad 2 ---")
nombre_usuario = input("por favor, introduce tu nombre: ")
saludo = saludar_usuario(nombre_usuario)
print(saludo)

# -----------------------------------------------------------------

def informacion_personal(nombre, apellido, edad, residencia):
    print(f"soy {nombre} {apellido}, tengo {edad} anos y vivo en {residencia}.")

print("\n--- actividad 3 ---")
nombre_p = input("introduce tu nombre: ")
apellido_p = input("introduce tu apellido: ")
edad_p = input("introduce tu edad: ")
residencia_p = input("introduce tu residencia: ")

informacion_personal(nombre_p, apellido_p, edad_p, residencia_p)

# -----------------------------------------------------------------

def calcular_area_circulo(radio):
    return math.pi * (radio ** 2)

def calcular_perimetro_circulo(radio):
    return 2 * math.pi * radio

print("\n--- actividad 4 ---")
try:
    radio_u = float(input("introduce el radio del circulo: "))

    area = calcular_area_circulo(radio_u)
    perimetro = calcular_perimetro_circulo(radio_u)

    print(f"area del circulo: {area:.2f}")
    print(f"perimetro del circulo: {perimetro:.2f}")
except valueerror:
    print("error: por favor, introduce un numero valido para el radio.")

# -----------------------------------------------------------------

def segundos_a_horas(segundos):
    return segundos / 3600

print("\n--- actividad 5 ---")
try:
    segundos_u = int(input("introduce una cantidad de segundos: "))

    horas = segundos_a_horas(segundos_u)
    print(f"{segundos_u} segundos equivalen a {horas:.4f} horas.")
except valueerror:
    print("error: por favor, introduce un numero entero valido para los segundos.")

# -----------------------------------------------------------------

def tabla_multiplicar(numero):
    print(f"\n--- tabla del {numero} ---")
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")

print("\n--- actividad 6 ---")
try:
    numero_u = int(input("introduce un numero para ver su tabla de multiplicar: "))
    tabla_multiplicar(numero_u)
except valueerror:
    print("error: por favor, introduce un numero entero valido.")

# -----------------------------------------------------------------

def operaciones_basicas(a, b):
    suma = a + b
    resta = a - b
    multiplicacion = a * b
    division = a / b
    return (suma, resta, multiplicacion, division)

print("\n--- actividad 7 ---")
try:
    num1 = float(input("introduce el primer numero (a): "))
    num2 = float(input("introduce el segundo numero (b): "))
    
    if num2 == 0:
        print("error: no se puede dividir por cero.")
    else:
        suma_r, resta_r, mult_r, div_r = operaciones_basicas(num1, num2)
        
        print("\n--- resultados de operaciones basicas ---")
        print(f"suma: {num1} + {num2} = {suma_r}")
        print(f"resta: {num1} - {num2} = {resta_r}")
        print(f"multiplicacion: {num1} * {num2} = {mult_r}")
        print(f"division: {num1} / {num2} = {div_r:.4f}")
        
except valueerror:
    print("error: por favor, introduce numeros validos.")

# -----------------------------------------------------------------

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

print("\n--- actividad 8 ---")
try:
    peso_u = float(input("introduce tu peso en kilogramos (ej: 70.5): "))
    altura_u = float(input("introduce tu altura en metros (ej: 1.75): "))
    
    if altura_u <= 0:
        print("error: la altura debe ser un valor positivo.")
    else:
        imc = calcular_imc(peso_u, altura_u)
        print(f"tu indice de masa corporal (imc) es: {imc:.2f}")
except valueerror:
    print("error: por favor, introduce valores numericos validos.")

# -----------------------------------------------------------------

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

print("\n--- actividad 9 ---")
try:
    celsius_u = float(input("introduce la temperatura en grados celsius: "))
    fahrenheit = celsius_a_fahrenheit(celsius_u)
    print(f"{celsius_u}*c equivalen a {fahrenheit:.2f}*f.")
except valueerror:
    print("error: por favor, introduce un valor numerico valido para la temperatura.")

# -----------------------------------------------------------------

def calcular_promedio(a, b, c):
    return (a + b + c) / 3

print("\n--- actividad 10 ---")
try:
    num_a = float(input("introduce el primer numero: "))
    num_b = float(input("introduce el segundo numero: "))
    num_c = float(input("introduce el tercer numero: "))
    
    promedio = calcular_promedio(num_a, num_b, num_c)
    print(f"el promedio de los tres numeros es: {promedio:.2f}")
except valueerror:
    print("error: por favor, introduce valores numericos validos.")