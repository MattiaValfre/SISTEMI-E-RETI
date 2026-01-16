# crea un programma in python che chiede all'utente un numero intero
#e stampa se il numero è divisibile per 2 per 3 o per 5

a = int(input("Inserisci un numero intero: "))

due = a % 2
tre = a % 3
cinque = a % 5

if due == 0:
    print(f"{a} e' divisibile per 2")
elif tre == 0:
    print(f"{a} e' divisibile per 3")
elif cinque == 0:
    print(f"{a} e' divisibile per 5")
else 
    print(f"{a} non e' divisibile per nessuno dei tre numeri")
