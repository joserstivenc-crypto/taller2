list=["carlos", "andres", "raul", "fernando", "esteban"]
 

print(list) #imrpimir lista completa
print(list[0]) 
print(list[4]) #impreso primer y ultimo elemento

print(list[2]) #posicion 2
# print(list[5]) no se le puede poner 5 elementos porque corresden solo 4

list.append("miguel") #agregando elemento al final de la lista
print(list)

list.insert(4, "jose") #elemento en posicion expecifica
print(list)

list.remove("andres") #elimando utilizando nombre
print(list)

list.pop() #elimine el ultimo elemento
print(list)

list.pop(0) #elimine elemento utlizando su posicion
print(list)

list[2] = "luis" #cambie un elemento del nombre de la lista
print(list)

list.extend(["natalia", "sofia", "andrea"]) #agregue varios elementos al final de la lista
print(list)

print(len(list)) #imprimir cuantos elementos tiene