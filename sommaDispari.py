# programma che, richiesto n numeri in input, restituisce la somma dei numeri primi

import math

n = int(input("Quanti numeri primi vuoi? "))
somma = 0
if n >= 0:
    for i in range(1, 2 * n + 1, 2):
        print(i)
        somma += i

radice_intera = math.isqrt(somma)
print(f"La somma e': {somma}, Quadrato perfetto: {radice_intera **2 == somma}")
