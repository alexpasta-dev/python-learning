print("La cassaforte del caveau")

Print("Sei un ladro, hai 3 tentativi per indovinare una combinazione di 3 numeri")

print("Buona fortuna")



num = input("Prova con il primo tentativo: ")

if num == "400":
    print("Hai indovinato, bravo!")

elif num > 400:
    print("Il numero scelto è troppo grande")

    print("Indizio: 350 >= num >= 422")

    num_2 = input("Riprova: ")

elif num < 400: 
    print("Il numero scelto è troppo piccolo")

    print("Indizio: 384 > num > 401")

    num_21 = input("Riprova ancora: ")

if num_2 == 400:

    print("Bravo, cel hai fatta finalmente")

elif num_2 > 400:

    print("Il numero da te scelto è ancora troppo Grande!")

    print("Secondo indizio: 394 > num > 402")

    num_3 = input("Ultimo tentativo: ")

elif num_21 < 400:

    print("IL numero è ancora troppo piccolo!")

    print("Secondo indizio: 394 > num > 401")

    num_31 = input("Ultimo tentativo: ")

if num_3 == 400:

    print("Era ora! Bravo!")

elif num_31 == 400:

    print("Era ora! Bravo!") 

else:

    print("Peccato, andrà meglio la prossima volta")