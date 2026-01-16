password = input("Inserisci la password: ")
password_blanked = password[0] + "*" * (len(password)-2) + password[-1]
print(f"La password è {password_blanked}")