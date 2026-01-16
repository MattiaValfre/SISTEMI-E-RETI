# In python possiamo delimitare con "" oppure con ''
stringa = "Ciao mondo!"

print(stringa)
#esempio di indicizzazione della stringa
# indicizzare significa estrarre un carattere da una stringa
print(f"L'ultimo cartterre della stringa è {stringa[-1]}")

# esempio di slicing delle stringhe
# in questo caso prende tutti i caratteri compresi tra 2(incluso) e 5(escluso)
print(f"La sottostringa 2-5 è {stringa[2:5]}.")

# assegnazione multipla (vale per ogni tipo di dato)
nome, cognome = "Mario", "Rossi"

# concatenazione tra stringhe
x = nome + " " + cognome
print(x)

# concatenazione di una stringa con se stessa più volte
y = nome*5
print(y)

y 0 (nome+" ")*5