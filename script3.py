# Parte 3
numero = int(input("Ingrese número ACL: "))

if (1 <= numero <= 99) or (1300 <= numero <= 1999):
    print("ACL Estándar")
elif (100 <= numero <= 199) or (2000 <= numero <= 2699):
    print("ACL Extendida")
else:
    print("Número inválido")
