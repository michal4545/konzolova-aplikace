vybaveni = []
zakaznici = []

def menu():
    print("\n hlavni menu")
    print("1 - pridat vybaveni")
    print("2 - vypsat vybaveni")
    print("3 - registrovat zakaznika")
    print("4 - vypsat zakazniky")
    print("5 - pujcit vybaveni")
    print("6 - statistika")
    print("7 - konec")

def pridat_vybaveni():
    nazev = input("nazev vybaveni: ")
    kategorie = input("kategorie: ")
    try:
        cena = float(input("cena za den: "))
    except ValueError:
        print("mas zadat cislo")
        return
    vybaveni.append({
        "nazev": nazev,
        "kategorie": kategorie,
        "cena": cena,
        "dostupnost": True,
        "pujceno": 0
    })
    print("vybaveni pridano")

def vypsat_vybaveni():
    if not vybaveni:
        print("nic tu neni")
        return
    print("seznam vybaveni")
    for i in range(len(vybaveni)):
        v = vybaveni[i]
        if v["dostupnost"] == True:
            stav = "Ano"
        else:
            stav = "ne"
        print(f"{i + 1}.{v['nazev']} | {v['kategorie']} | {v['cena']} kc/den | dostupne {stav} | pujceno: {v['pujceno']}x")

def registrovat_zakaznika():
    jmeno = input("jmeno: ")
    prijmeni = input("prijmeni: ")
    zakaznici.append({
        "jmeno": jmeno,
        "prijmeni": prijmeni,
        "pujcene": []
    })
    print("zakaznik zaregistrovan")

def vypsat_zakazniky():
    if not zakaznici:
        print("nejsou zadni zakaznici")
        return
    print("seznam zakazniku")
    for i in range(len(zakaznici)):
        z = zakaznici[i]
        print(f"{i + 1}. {z['jmeno']} {z['prijmeni']} | pujcene {len(z['pujcene'])}")

def pujcit_vybaveni():
    vypsat_zakazniky()
    if not zakaznici:
        return
    try:
        zak_id = int(input("ID zakaznika: ")) - 1
        if not (0 <= zak_id < len(zakaznici)):
            print("Chybny vyber")
            return
    except:
        print("Chybny vstup")
        return

    vypsat_vybaveni()
    try:
        vyb_id = int(input("ID vybaveni: ")) - 1
        if not (0 <= vyb_id < len(vybaveni)) or not vybaveni[vyb_id]["dostupnost"]:
            print("Neni dostupne.")
            return
    except:
        print("Chybny vstup.")
        return

    vybaveni[vyb_id]["dostupnost"] = False
    vybaveni[vyb_id]["pujceno"] += 1
    zakaznici[zak_id]["pujcene"].append(vyb_id)
    print(f"Pujceno za {vybaveni[vyb_id]['cena']} kc/den.")

def statistika():
    celkem = len(vybaveni)
    dostupne = sum(1 for v in vybaveni if v["dostupnost"])
    print(f"Celkem polozek: {celkem}")
    print(f"Dostupnych: {dostupne}")
    print(f"Zakazniku: {len(zakaznici)}")





while True:
    menu()
    volba = input("Zadejte volbu: ")

    if volba == "1":
        pridat_vybaveni()
    elif volba == "2":
        vypsat_vybaveni()
    elif volba == "3":
        registrovat_zakaznika()
    elif volba == "4":
        vypsat_zakazniky()
    elif volba == "5":
        pujcit_vybaveni()
    elif volba == "6":
        statistika()
    elif volba == "7":
        print("Konec programu.")
        break
    else:
        print("Neplatná volba.")    