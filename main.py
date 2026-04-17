# variables
variable_entera = 45 # se conocen como (int)
variable_decimal = 120.30 # se conocen como (float)
variable_texto = "Hola Mundo" # se conocen como string (str)
variable_logica = True # se conocen como booleanas (bool)

# edad = int(input("Ingrese Edad:"))
# estatura = float(input("Ingrese Estatura:"))
# nombre = input("Ingrese Nombre:")
# esCasado = bool(input("¿Esta Casado?:")) # solo acepta True / False

# crear una aplicacion que promedie 3 notas
promedio = 0.0
try:
    nota1 = float(input("Ingrese Nota 1:"))
    nota2 = float(input("Ingrese Nota 2:"))
    nota3 = float(input("Ingrese Nota 3:"))
    promedio = (nota1+nota2+nota3) / 3
    print("Su promedio es:",promedio)
    if promedio >= 4.0 :
        print("aprobo")
    else:
        print("reprobado")
except Exception:
    print("no sea simio")    
# operadores
# > mayor , < menor, >= mayor o igual, <= menor o ingual, == igual
# != distinto, ! negar

# operadores de relacion
# y --> AND
# o --> OR

if promedio >=4.0 and promedio <= 7.0 :
    print("Aprobo el Curso")

if promedio < 4.0 :
    print("Eso es todos amigos, reprobo")
    
if promedio > 7.0 :
    print("Di la verdad Rosa.. esas son tus notas")
    

mensaje = input("Ingrese Mensaje:")
print("el largo del mensaje es:", len(mensaje))
print("En Mayuscula:",mensaje.upper())
print("En Minuscula:", mensaje.lower())
print("Cambio de texto:", mensaje.replace("a","X"))
