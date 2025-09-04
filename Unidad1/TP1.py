#EJERCICIO 1
print("Hola Mundo!!!") 
# EJERCICIO 2
print ("Hola, cual es tu nombre?")
nombre = input ()
print("Hola " + nombre )
# EJERCICIO 3
print("Hola, cual es tu nombre?")
nombre = input()
print("Cual es tu apellido?")
apellido = input()
print("Cuantos años tenes?")
edad = input()
print("De donde sos?")
origen = input()
print("Hola mi nombre es " + nombre + " " + apellido + ", tengo " + edad + " años y soy de " + origen + ".")
# EJERCICIO 4
print("Hola, ingrese el radio de un círculo")
radio = input()
print("El área del círculo es: " + str(3.14 * float(radio) ** 2))
print("El perímetro del círculo es: " + str(2 * 3.14 * float(radio)))
# EJERCICIO 5
print("Hola, ingrese una cantidad de segundos")
segundos = input()
print("La cantidad de horas es: " + str(int(segundos) // 3600))
# EJERCICIO 6
print("Hola, ingrese un número")
numero = input()
print("La tabla de multiplicar del " + numero + " es:")
for i in range(1, 11):
    print(numero + " x " + str(i) + " = " + str(int(numero) * i))
    # EJERCICIO 7
    print("Hola, ingrese dos números enteros que no sean 0")
num1 = input()
num2 = input()
print("La suma de " + num1 + " y " + num2 + " es: " + str(int(num1) + int(num2)))
print("La resta de " + num1 + " y " + num2 + " es: " + str(int(num1) - int(num2)))
print("La multiplicación de " + num1 + " y " + num2 + " es: " + str(int(num1) * int(num2)))
print("La división de " + num1 + " y " + num2 + " es: " + str(int(num1) / int(num2)))
# EJERCICIO 8
print("Hola, ingrese su peso (kg) y su altura (m)")
peso =input()
altura = input()
print("Su IMC es: " + str(float(peso) / (float(altura) ** 2)) + ".")
# EJERCICIO 9
print("Hola, ingrese una temperatura en °Celsius")
celsius = input()
print("La temperatura en °Fahrenheit es: " + str((float(celsius) * 9/5) + 32) + ".")
# EJERCICIO 10
print("Hola, ingrse 3 números")
num1 = input()
num2 = input()
num3 = input()
print("El promedio de " + num1 + ", " + num2 + " y " + num3 + " es: " + str((int(num1) + int(num2) + int(num3)) / 3))
