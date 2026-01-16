#modificare il codice sotto per stampare la mesia di ognuno
#stampare il numero di voti per ognuno
#stampare il voto massimpo e il voto minimo
def main():
    lista_nomi = ["Alice", "Luca", "Giovanni", "Mario"]
    lista_voti = [[6, 10, 5],
                  [7, 6],
                  [8, 10, 9, 9],
                  [5, 8]]



    # voglio stampare il voto a fianco di ogni nome

    for nome, voti in zip(lista_nomi, lista_voti):
        somma = 0
        nVoti = len(voti)
        votoMax = 0
        votoMin = 10
        for voto in voti:
            somma = somma + voto
            if(voto > votoMax):
                votoMax = voto
            if(voto < votoMin):
                votoMin = voto
        media = somma / nVoti 
        print(f"{nome}: {voti}\t Media: {media}\t Numero di voti: {nVoti}\t Voto più alto: {votoMax}\t Voto più basso: {votoMin}")

    # zip() mi permette di ciclare in parallelo su due o più liste

if __name__=="__main__":
    main() 