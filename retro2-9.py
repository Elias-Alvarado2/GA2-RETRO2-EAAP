#EAAP
#RETROALIMENTACION 2 GA2
#Ejercicio 9
#SOLUCION 1
print("Solución 1")
cesta=input("Introduce los productos de la cesta separados por comas: ")
print(cesta.replace(",", "\n"))

#SOLUCION 2
print("Solución 2")
print("\n".join(cesta.split(",")))