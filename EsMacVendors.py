def main():
    file = open("./mac-vendors-export.csv", "r", encoding = 'utf-8')
    righe = file.readlines()
    file.close()

    mac = input("Inserisci il mac address ->")
    #mac = "00:00:0D"

    for riga in righe:
        if riga[0:8] == mac:
            print(riga)
            #print(f"{mac} {riga[]}")


if __name__=="__main__":
    main()
