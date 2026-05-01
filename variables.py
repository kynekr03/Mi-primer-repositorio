#Esto es un comentario de una sola linea
"""Esto es un comentario de 
varias lineas"""

#Inicializando variables
nombre="keynner Alexander Rojas Fandiño" 
edad=16
estado=True
nota=5.0

#Mostrar el contenido de las variables primt()
print("Nombre:", nombre)
print("Edad:", edad)
print("Estado:", estado)
print("Nota:", nota)

#Que tipo de dato contiene cada variable. 
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utilizar la funcion input() para recoger datos por medio del teclado.
nombre=input(" ¿como te llamas? ")
edad=input(" ¿que edad tienes? ")
estado=input(" ¿en que estado te encentras? ")
nota=input("cual es tu nota? ")

#para visualizar que guardamos en las variables anteriores 
print("Hola,", nombre, "un gusto conocerte")
print("Tu edad es:", edad)
print("Tu estado es:", estado)
print("Tu nota es:", nota)