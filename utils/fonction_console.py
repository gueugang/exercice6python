
def affiche_menu():
    print("***************************************")
    print("                        M  E  N  U")
    print("\n 1. Ajouter un livre(Et sauvegarder)")
    print(" 2. Afficher livre")
    print(" 3. Supprimer livre")
    print(" 4. Modifier livre")
    print(" 0. quitter")

def Afficharge_sousmenu():
    print("***** MENU AFFICHAGE ************")    
    print("\n 1. Afficher tous les livres")
    print(" 2. Afficher les livres disponibles")
    print(" 3. Afficher les livres emprunter")
    print(" 00. Menu precedent")
    print(" 0. quitter")
    try:
        sous_index = int(input("reponse: "))
    except ValueError:
        sous_index = Afficharge_sousmenu()
    return sous_index

def demande_info(index):
    print("******  recuperation d'information *********")
    tab = []
    if index == 1:
        tab.append(input("Titre livre: "))
        tab.append(input("Auteur: "))
        tab.append(input("Annee: "))
        if len(tab[2]) != 4:
            tab.append(input("Corriger annee: "))
        try:
            tab.append(int(input("idlivre: ")))
        except ValueError:
            tab = demande_info(1)
        try:
            tab.append(bool(input ("Disponibiliter: ")))
        except ValueError:
            tab = demande_info(1)
        
        return tab
    if index == 2:
        sous_index = Afficharge_sousmenu()
        return sous_index
    if index == 3:
        try:
            idlivre = int(input("Idlivre: "))
        except ValueError:
            idlivre = demande_info(index)
        return idlivre
    if index == 4:
        try:
            idlivre = int(input("Idlivre: "))
        except ValueError:
            idlivre, dispo = demande_info(index)
        try:
            val = int(input("Disponibiliter(1:true, 0:false): "))
            if val == 1:
                dispo = True
            elif val == 0:
                dispo = False
            else:
                idlivre, dispo = demande_info(index)
        except ValueError:
            idlivre, dispo = demande_info(index)
        return idlivre, dispo
     