print("Premi A per inserire.")
print("Premi B per modificare.")
print("premi C per cancellare.")

tasto = input("-> ")
tasto = tasto.upper()   # trasforma tasto in maiuscolo   #.lower() trasforma tutto in minuscolo


if tasto == "A":
    print("L'utente vuole inserire")
elif tasto == "B":
    print("L'utente vuole modificare")
elif tasto == "C":
    print("L'utente vuole cancellare")
else:
    print("Tasto non valido")