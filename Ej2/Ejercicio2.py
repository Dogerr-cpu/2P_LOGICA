Edad=int(input("INGRESE SU EDAD: "))
if Edad < 0:
    print("INGRESE UNA EDAD VALIDA")
elif Edad == 0:
    print("ES UN RECIEN NACIDO")
elif Edad >= 18:
    print("ACCESO CONCEDIDO AL SISTEMA")
else:
    print("ERES MENOR DE EDAD")