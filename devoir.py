import json
import utils.fonctions as fonction
import utils.fonction_console as console
class Livre:
    def __init__(self, titre,auteur,annee,idlivre, disponibiliter):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.idlivre = idlivre
        self.disponibiliter = disponibiliter
class bibliothecair:
    def __init__(self, idpersonel, nom, tel):
        self.idpersonel = idpersonel
        self.name = nom
        self.tel = tel
        
def main():
    console.affiche_menu()
    try:
        index = int(input("Reponse: "))
    except ValueError:
        main() 
    match index:
        case 1:
            tab = console.demande_info(1)
            livre = fonction.create_livre(tab[0], tab[1], tab[2], tab[3], tab[4])
            fonction.add_livre(livre)
        case 2:
            sous_index = console.demande_info(2)
            if sous_index == 1:
                fonction.affiche_livres()
            if sous_index == 2:
                fonction.livres_disponible()
            if sous_index == 3:
                fonction.livres_emprunter()
            if sous_index == 00:
                main()
            if sous_index == 0:
                return
        case 3:
            idlivre = console.demande_info(3)
            fonction.delete_livre(idlivre)
        case 4:
            idlivre, dispo = console.demande_info(4)
            fonction.update_diponibiliter(idlivre, dispo)
            print(dispo)
            
        case 0:
            print("***--- fin de programme---***")
            return
        case _:
            main()
    main()

#-----------debut programme----
main()
        

