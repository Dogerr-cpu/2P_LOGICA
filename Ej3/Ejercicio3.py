Clave="python2026"
intento=input("INGRESE LA CLAVE: ")
if intento != Clave:
        print("INGRESE LA CLAVE BIEN")
else:
        print("ACCESO CONCEDIDO")

while intento != Clave:
    intento=input("INGRESE OTRA VEZ LA CLAVE: ")
    if intento != Clave:
        print("INGRESE LA CLAVE BIEN")
    else:
        print("ACCESO CONCEDIDO")
