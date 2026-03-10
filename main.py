import os
from pymongo import MongoClient
from dotenv import load_dotenv


def get_db_connection():
    load_dotenv()
    password = os.getenv('MONGO_URI')
    uri = f"mongodb+srv://lulucriseo_db_user:{password}@cluster0.24du5sp.mongodb.net/?appName=Cluster0"
    client = MongoClient(uri)
    return client, client["bdd"]



def afficher_menu():
    print("1. Lancer le jeu")
    print("2. Afficher le tableau des scores")
    print("3. Quitter le programme")


def isvalid(choix,min_val, max_val): 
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
        if isvalid(choix,min_val, max_val) is False:
            # afficher erreur 
            print(f"Veuillez entrez un nombre valide entre {min_val} et {max_val}")

        # Si il est valide sortir de la boucle
        else: 
        # retourner le choix
            return choix
        
def username():
    
def start_jeu(): 
    print("Lancement du jeu")
# demander un nom d'utilisateur valide
    username()
# lister les personnages disponible
    liste_personnage()
# Creer une équipe avec 3 personnages
    create_equpie()
# lancer le combat
    start_combat()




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