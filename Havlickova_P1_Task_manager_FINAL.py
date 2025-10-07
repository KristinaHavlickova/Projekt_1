# Seznam úkolů
ukoly = []

# Funkce - pridani ukolu
def pridat_ukol():
    jmeno = input("Zadejte název úkolu: ")
    popis = input("Zadejte popis úkolu: ")
    while jmeno == "" or popis == "":
        print("Název ani popis úkolu nesmí být prázdné.")
        jmeno = input("Zadejte název úkolu znovu: ")
        popis = input("Zadejte popis úkolu znovu: ")
        
    ukol = {
        'jmena': jmeno,
        'popisy': popis
    }
    ukoly.append(ukol)

    print(f"Úkol '{jmeno}' byl přidán.\n")
    
# Funkce - zobrazeni seznamu ukolu
def zobrazit_ukoly():
    print("Seznam úkolů:")
    for i, ukol in enumerate(ukoly, start=1):
        print(f"{i}. {ukol['jmena']} - {ukol['popisy']}")
    print("")

# Funkce - odstraneni ukolu
def odstranit_ukol():
    zobrazit_ukoly()

    odstranit = input("Zadejte číslo úkolu, který chcete odstranit: ")
    
    try:
        cislice = int(odstranit)
    except ValueError:
        print("Neplatné číslo úkolu - musíte zadat celé kladné číslo.\n")
        return
           
    odstranit = cislice - 1

    if 0 <= odstranit < len(ukoly):
        odstraneny_ukol = ukoly.pop(odstranit)
        print(f"Úkol '{odstraneny_ukol['jmena']}' byl odstraněn.\n")
    else:
        print("Neplatné číslo úkolu.\n")

# Hlavní funkce - spusteni hlavniho menu
def hlavni_menu():
    while True:
        print("Správce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")

        volba = input("Vyberte možnost (1-4): ")
        print("")

        if volba == "1":
            pridat_ukol() 
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("Konec programu.\n")
            break
        else:
            print("Neplatná volba, zkuste to znovu.\n")

if __name__ == "__main__":
  hlavni_menu()
