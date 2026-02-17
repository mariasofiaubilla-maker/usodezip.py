# for i in range(5):
#     print(i+1)
 
# contador = 1
# while contador <= 5:
#     print("Iteracion: " + str(contador))
#     contador += 1
#     if contador == 3:
#         break
# else:
#     print("El ciclo ha terminado")
 
# frutas = ["manzana", "banana", "naranja"]
# i = 0
# print(len(frutas))
# while i < len(frutas):
#     print(frutas[i])
#     i += 1
# estudiantes = {"Juan": 20, "Maria": 22, "Pedro": 19}
# for nombre, edad in estudiantes.items():
#     print(nombre," tiene ", edad, " años")
 
# colores = ["rojo", "verde", "azul"]
# for indice, color in enumerate(colores):
#     print(f"Indice {indice} es {color}")
 
# nombres = ["Juan", "Ana", "Pedro"]
# edades = [20, 22, 19]
# for nombre, edad in zip(nombres, edades):
#     print(f"{nombre} tiene {edad} años")
 
# for i in range(1, 4):
#     for j in range(1, 6):
#         print(f"Iteracion: {i} x {j} = {i * j}")
#     print()
 
# for num in range(1, 6):
#     if num % 2 == 0:
#         print(f"{num} es par")
#     else:
#         print(f"{num} es impar")



nombres = ["Juan","Ana","Pedro","Luis","María"]
edades = [20, 22, 19, 21, 23]
calificaciones = [8, 6, -1, 9, 5]

contador = 0
acumulador = 0

for nombre, edad, calificacion in zip(nombres, edades, calificaciones):


    if calificacion < 6:
        print(f"{nombre} Es estudiante reprobado.")
        continue

    if calificacion == -1:
        print(f"{nombre} es estudiante retirado.")
        break

    acumulador += calificacion
    contador += 1

    for indice, nombres in enumerate(nombre):
     print(f"{indice+1}-{nombre} {calificacion}")

promedio = acumulador/contador
print ("promedio:" , promedio )

   
    
    
        

