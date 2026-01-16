# il carattere # serve per i commenti
# in questo programma useremo l'assegnazione

# in python non ci sono dichiarazioni, python fa
# dynamic type checking (controllo dinamico dei tipi)
# sulla base dei valori asegnati alle variabili

a = input("Scrivi qualcosa -> ")    # é simile a scanf
# input restituisce sempre stringhe!
# facciamo una print con una f-string
print(f"Hai inserito {a} che é di tipo {type(a)}")
