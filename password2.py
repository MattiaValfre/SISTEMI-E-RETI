# L'utente in input inserisce una password
# il programma la restituisce nascosta da * tranne la prima lettera

password = input("Inserisci la password -> ")
password_blanked = password[0] + "*" * (len(password)-1)
print(f"La password è: {password_blanked}")