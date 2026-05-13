Salario=int(input("INGRESE SU SALARIO BASE: "))
Año=int(input("INGRESE SUS AÑOS DE ANTIGUEDAD: "))
if Año > 10 or Salario < 2500:
    bono=Salario*0.20
    Salario2=Salario+bono
    print("SU BONO DEL 20%:",int(Salario2))
elif Año > 5 and Año < 10 and Salario >=2500 and Salario <= 5000:
        bono=Salario*0.10
        Salario2=Salario+bono
        print("SU BONO DEL 10%",int(Salario2))
else:
    bono=Salario*0.5
    Salario2=Salario+bono
    print("SU BONO DEL 5%:",int(Salario2))