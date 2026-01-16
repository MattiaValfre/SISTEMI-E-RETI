# In python abbiamo le collezioni, Tra le collezioni abbiamo:
# liste, tuple, dizionari, Set

# vediamo le liste

# creare una lista
l = [3, 3.13, 10, "ciao", True]

# per accedere aglii elementi vigono le stesse regole 
#di INDICIZZAZIONE e SLICING delle stringhe

print(l)
print(f"L'ultimo elemento della lista è {l[-1]}")
print(f"Tutta la lista senza il primo e l'ultimo elemento è {l[1:-1]}")

# aggiunta di un elemento
l.append("NUOVO") # non restituisce NULLA, MA MODIFICA!!
print(l)

# rimozione di un elemento
l.pop() # rimuove l'ultimo elemento della lista
print(l)
l.pop()
print(l)

