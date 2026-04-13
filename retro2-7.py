#EAAP
#RETROALIMENTACION GA2
#Ejercicio 7
precio=input("Introduce el precio del producto con dos decimales: ")
print(precio[:precio.find(".")], "quetzales y", precio[precio.find(".")+1:], "centavos")