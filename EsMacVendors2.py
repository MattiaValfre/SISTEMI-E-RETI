def main():
    file = open("./mac-vendors-export.csv", "r", encoding = 'utf-8')
    righe = file.readlines()
    file.close()

    mac_address = []
    vendor = []
    date = []
    for riga in righe[1:]:
        campi = riga.split(",")
        mac_address.append(campi[0])
        vendor.append(campi[1])
        date.append(campi[-1])
        

    mac = input("Inserisci il MAC address -> ").upper()
    if(mac[2] == "-"):
        macFin = mac.replace("-", ":")
    
    # gestire anche il carattere - come separatore dei byte del MAC
    # usare il metodo replace delle stringhe
    # usando l' IA: scrivere una funzione python che restituisca il MAC address
    # della scheda di rete wi-fi del mio pc
    for m, v, d in zip(mac_address, vendor, date):
        if m == macFin[0:8]:
            print(f"Il produttore è {v}")
            print(f"La data è {d}")



if __name__=="__main__":
    main()

from getmac import get_mac_address

def get_wifi_mac():
    # Prova a recuperare il MAC dell'interfaccia Wi-Fi più comune
    for iface in ["Wi-Fi", "wlan0", "wlp2s0", "en0"]:
        mac = get_mac_address(interface=iface)
        if mac:
            return mac

    return None

print(get_wifi_mac())
