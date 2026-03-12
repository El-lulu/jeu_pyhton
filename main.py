import os
from pymongo import MongoClient
from dotenv import load_dotenv
import random


def get_db_connection():
    load_dotenv()
    password = os.getenv('MONGO_URI')
    uri = f"mongodb+srv://lulucriseo_db_user:{password}@cluster0.24du5sp.mongodb.net/?appName=Cluster0"
    client = MongoClient(uri)
    return client, client["bdd"]

def get_collection(collection):
    client,db = get_db_connection()

    collection_db = db[collection]
    return collection_db

# variable qui stock tout les personnages de la bdd
Personnage_Dispo = get_collection("personnages")

Boss = get_collection("bosses")



def afficher_menu():
    print("1. Lancer le jeu")
    print("2. Afficher le tableau des scores")
    print("3. Quitter le programme")


def isvalid_number(choix,min_val, max_val): 
        if not choix.isnumeric():
            return False
        
        if int(choix) < min_val:
            return False
        
        if int(choix) > max_val:
            return False
        
        else:
            return choix
    
        
def choisir_option(min_val, max_val, message):
    # afficher message 
    print(message)
    # Boucle
    while True : 
        # demander a l'utilisateur d'entrer une option
        choix = input("Entrez un choix :") 
        # Verifier le nombre si il est pas valide
        if isvalid_number(choix,min_val, max_val) is False:
            # afficher erreur 
            print(f"Veuillez entrez un nombre valide entre {min_val} et {max_val}")

        # Si il est valide sortir de la boucle
        else: 
        # retourner le choix
            return choix

def ask_username(): 

    print("---Choix du Pseudonyme---")
    while True: 
        username = input("Entrez un Pseudo :")   
        if len(username) < 3 or len(username) > 20:
            print(f"Veuillez utilisez un nom avec plus 3 caractères et moins de 20 caractère")
        else:
            print(f"Votre nom d'utilisateur est : {username}")
            return username


def recuperer_liste_personnage():
    liste_personnage = list(Personnage_Dispo.find({}, {"_id": 0, "id": 0}))
    
    return liste_personnage

def recuperer_liste_boss():
    liste_boss = list(Boss.find({}, {"_id": 0, "id": 0}))
    
    return liste_boss


def afficher_personnage_Disponible(liste_personnages): 

    print(
        f"--------------Nombre de héros dipsonible: {len(liste_personnages)}--------------"
    ) 
    personnage = liste_personnages
    for i, perso in enumerate(personnage, 1):
        print(i, perso)


def recuperer_choix_perso_valid(liste_perso):
    min_val = 1
    max_val = len(liste_perso)

    while True :
    # demander a l'utilisateur de choisir un personnage 
        choix_perso = input("Choissisez 3 personnages pour votre équipe :")
    # verifier si le choix est valide
        if isvalid_number(choix_perso,min_val, max_val ):
            return choix_perso    
    # stocker les personnages dans une équipe
    
        print(f"Veuillez entrez un nombre valide entre {min_val} et {max_val}")    

    
        
def create_equipe(liste_personnages):

    equipe = []

    # Tant que equipe pas complete
    while len(equipe) < 3 :
        # afficher des personnages
        afficher_personnage_Disponible(liste_personnages)
        # recuperer un choix valide
        choix = int(recuperer_choix_perso_valid(liste_personnages))
        # le supprimer de la liste des personnage
        personnage_choisis = liste_personnages.pop(choix - 1)
        # ajouter le personnage dans l'équipe actuelle
        equipe.append(personnage_choisis)

    # afficher équipe 
    print("-----------Votre Equipe et leurs stats-----------")
    for i, equipe in enumerate(equipe, 1):
        print(i, equipe)
                
    return equipe



def choix_aleatoire(liste):
    return(random.choice(liste))



def attack_equipe(equipe, boss):
    # pour chaque personnage dans la liste 
    for personnage in equipe: 
        # on enleve le nombre hp en fonction de leurs attack
        boss["PV"] =  boss["PV"] =- personnage["ATK"] 
        print(f"{personnage['name']} attaque {boss['name']} il lui inflige {personnage['ATK']} de dégats")

def attack_boss(equipe, boss):
    # on choisis un perso aleatoire 
    cible = choix_aleatoire(equipe) 
        # on enleve le nombre hp en fonction de l'attack du boss
    cible["PV"] =  cible["PV"] =- boss 
    print(f"{boss["name"]} attaque {equipe["name"]} il lui inflige {boss["ATK"]} de dégats")


def checkpv_boss(new_hp_boss):
    if new_hp_boss <= 0:
        print("Le boss est mort !")
    return True


def start_combat(equipe_joueur):
    vague = 1
    # choissir aleatoire un boss a combatre
    liste_boss = recuperer_liste_boss()
    boss = choix_aleatoire(liste_boss) 
    hp_boss = boss["PV"]
    nom_boss = boss["name"]
    print(f"{nom_boss} apparait...")

    # Tant que l'équipe est en vie et le boss en vie
    while hp_boss > 0 and check_HP_equipe(equipe):
        #     attaquer le boss 
        attack_equipe(equipe_joueur, boss)
            # verfier si le boss est en vie
        checkpv_boss(boss["PV"])
                # si il est mort fin de la vague
            # le boss nous attaque 
        attack_boss(equipe_joueur, boss)
            #      verfier si pv equipe = 0
        check_PV(equipe_joueur)
            # si il est = 0 fin du combat
        finducombat()
    


    



def start_jeu(): 
    print("Lancement du jeu")
# demander un nom d'utilisateur valide
    ask_username()
# recuperer lister les personnages disponible
    liste_personnage = recuperer_liste_personnage()
# Creer une équipe avec 3 personnages
    equipe = create_equipe(liste_personnage)
# lancer le combat
    start_combat(equipe)




def afficher_score():
    print("SCORES")

def quitter_programme():
    print("Fermeture du programme...")
    quit



def main():
    #afficher menu 

    afficher_menu()
    # demander de choisir
    choix_utilisateur = choisir_option(1,3, "Veuillez Choisir une option !") 
    # lancer choix 1
    if choix_utilisateur == "1":
        start_jeu()
    # lancer choix 2
    if choix_utilisateur == "2":
        afficher_score()
    # lancer choix 3
    if choix_utilisateur == "3":
        quitter_programme()
    
main()