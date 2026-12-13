
# input e output


print("hello world")

# print serve per stampare dati su schermo
# per i numeri non servono le virgolette, per le parole si devono mettere le virgolette

# stampare numero
print(5)

# stampare numero con virgola
print(2.3)

#somma
print(5+3)

# sottrazione
print(10-2.2)

# moltiplicazione
print(10*3)

# divisione
print(10/3)

# divisione intera
print(10//3)

# divisione con resto
print(10%3)

# potenza
print(2**3)

# unire le stringhe
print("ciao" + " " + "mondo")
print("5" + "3")
print("ciao","mondo")

# input
nome = input("come ti chiami? ")

# variabili
name = input("come ti chiami? ")
print(name)


# stringa (str)
var = "ciao"
print(type(var))

# numeri in virgola mobile (float)
var = 3.5
print(type(var))


# tipo booleano, può essere True o False (bool)
var = False
print(type(var))

# convertire da un tipo di dato ad un altro (casting)

# da intero a stringa
Var = 5
var = str(Var)
print(type(var))

# da stringa a intero
var = "10"
var = int(var)
print(type(var))

# da stringa a float
var = "10.5"
var = float(var)
print(type(var))


# provare a convertire una stringa che non è un numero in un intero o in un float, ad esempio "ciao"
var = "ciao"
var = int(var)
# esce un errore, perché non è possibile convertire una stringa che non rappresenta un numero in un intero o in un float
# errore = eccezione


# gestite le eccezioni con try e except

num = input("inserisci un numero: ")
try:
    type(num)
    num = int(num)
    print("il numero che hai inserito è", num)

except ValueError:
    print("non hai inserito un numero valido")




# NON bigogna scrivere:
# cat = "Elon"
# age = 2
# print("il gatto si chiama " + cat + " e ha " + age + " anni") 
# perchè da errore, perchè non si possono unire stringhe e numeri usando il +, ma si possono unire usando la virgola


# Bisogna fare la formattazione:

cat = "Elon"
age = 2
weight = 5.678

print("Il mio gatto di chiama %s e ha %d anni e pesa %f.2f kg" % (cat, age, weight)) # %s per stringhe, %d per interi, %f per float

# si vuole stampare un float con due cifre decimali, si può fare così: %.2f
