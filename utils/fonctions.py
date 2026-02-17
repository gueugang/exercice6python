import json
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
# -----creation dun livre
def create_livre(titre,auteur,annee,idlivre, disponibiliter) :
    livre = Livre(titre,auteur,annee,idlivre, disponibiliter)
    return livre

# --------------ajout livre    
def add_livre(livre):
    try:
        with open ("input/livres.json", "r") as file :
            livres = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Fichier inexistant ou fichier vide")
        livres = []
    livres.append({
        "titre": livre.titre,
        "auteur": livre.auteur,
        "annee": livre.annee,
        "idlivre": livre.idlivre,
        "disponibiliter": livre.disponibiliter
    })
    with open("input/livres.json", "w") as file:
        json.dump(livres, file, indent=4)

#-------------liste de tous les livres de la bibliotheque

def affiche_livres():
    try:
        with open("input/livres.json", "r") as file:
            livres = json.load(file)
            print ("les livres diponible sont")
            print(livres)
    except FileNotFoundError :
        print("fichier inexistant")
        
#def lire_livre(idlivre):

# ---------------suppression dun livre
    
def delete_livre(idlivre):
    try:
        with open("input/livres.json", "r") as file:
            livres = json.load(file)
    except FileNotFoundError:
        print("fichier inexistant")
    livres = [livre for livre in livres if livre["idlivre"] != idlivre]
    with open("input/livres.json", "w") as file:
        json.dump(livres, file, indent=4) 
    print("Fin de suppresion")
# ------------function de mise a jour ou de changement de la disponibiliter d'un livre
def update_diponibiliter(idlivre, dispo):
    try:
        with open ("input/livres.json", "r") as file:
            livres = json.load(file)
    except FileNotFoundError:
        print("Fichier inexistant")
        return
    trouve = False
    for livre in livres :
        if livre["idlivre"] == idlivre:
            print(dispo)
            livre["disponibiliter"] = dispo
            trouve = True
            break
    if trouve == True:
        with open("input/livres.json", "w") as file:
            json.dump(livres, file, indent=4)
        print("Disponibiliter modifier")
    else:
        print("Livre inexistant ") 
 
 # --------onction de tri des livres disponibles
        
def livres_disponible ():
    with open("input/livres.json", "r") as file:
        livres = json.load(file)
    livres_dispo = [livre for livre in livres if livre["disponibiliter"] == True]
    with open("input/livres.json", "w") as file:
        json.dump(livres, file, indent=4)
    
    if livres_dispo:
        with open("input/livres_dispo.json", "w") as file:
            json.dump(livres_dispo, file, indent=4)
            
        print("fin du trie")
    else:
        print("Pas de livre disponible")

# ------fonction 

def livres_emprunter():
    with open("input/livres.json", "r") as file:
        livres = json.load(file)
    livres_emprunt = [livre for livre in livres if livre["disponibiliter"] == False]
    with open("input/livres.json", "w") as file:
        json.dump(livres, file, indent=4)
    
    if livres_emprunt:
        with open("input/livres_emprunter.json", "w") as file:
            json.dump(livres_emprunt, file, indent=4)
            
        print("fin du trie")
    else:
        print("Pas de livre emprunter")
    