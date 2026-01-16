file = open("./dati.csv", "r") # oggetto file
righe = file.readlines() # lista di stringhe che contiene le righe
file.close()

# unpacking (=spacchettamento)
titolo1, titolo2, titolo3 = righe[0][:-1].split(",") # prima prendi solo la prima riga, elimina l'ultimo carttere e la divide
print(titolo1)

# aggiungi tutte le altre righe del file e stamparle, usare un ciclo for pythonico (NO RANGE)