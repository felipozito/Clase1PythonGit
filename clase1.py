print("hola mundo")
# Variable
"""
string => texto el cual siempre debe estar entre comillas
int => entero solo se coloca el numero
float => decima numero.decimal
boolean => True o False
"""
nombre = 'felipe'
numero = 5
decimal = 4.5
estado = False

"""
el nombre de una variable 
no puede empezar con numeros
no puede llevar espacios
no puede llevar caracteres especiales como @!
si desean se sustituye los espacion por _
"""
nombre = "Felipe"
nombre = "Juan"
nombre = "Hector"

#PRINT => print("hola"), print(nombre)
nombre = "Felipe"
edad = 29
salario = 450.50
print(nombre)
print(edad)
print(salario)
# CONCATENACION
# 1.Forma separar los elementos que deseo con 1 coma
print(nombre, edad, salario)
# 2.format f"todo el texto que deseo {nombre}"
print(f"hola. bienvenido , {nombre}")
print(f"hola mi nombre es {nombre} mi edad {edad} es mi salario es {salario}")

# crear la variable hobbie con hobbie que desean
# crear la varaible curso con el valor python
# crear la variable nombre y apellido con sus valor 
# Mostrar un mensaje que diga
# mi nombre es _____ esto en el curso _____  y mi hobbie es ______

nombre = "Felipe"
apellido = "Asimbaya"
hobbie = "Futbol"
curso = "Python"

print(f"mi nombre es {nombre} {apellido} estoy en el curso {curso}  y mi hobbie es {hobbie}")

#INPUT es una funcion que me permite interactuar e ingresar un valor por consola o con el teclado
# ! inputs siempre sera un texto por defecto

texto = input("Ingrese una palabra: ")
print(texto)


#CONVERTIR TIPOS DE DATOS
# type(variable) => me da el tipo de dato que es 
numero = 50
texto = "hola"

print(type(numero))
print(type(texto))
# conversion
numero = "5"
print(type(numero))
numero = int(numero)
print(numero)
print(type(numero))
# str - int 
# str - float
# int, float - str

variable = "hola"
variable = int(variable)
