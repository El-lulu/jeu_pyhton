import os
from pymongo import MongoClient
from dotenv import load_dotenv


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

def username(): 

    print("---Choix du Pseudonyme---")
    while True: 
        username = input("Entrez un Pseudo :")   
        if len(username) < 3 or len(username) > 20:
            print(f"Veuillez utilisez un nom avec plus 3 caractères et moins de 20 caractère")
        else:
            print(f"Votre nom d'utilisateur est : {username}")
            return username

def personnage_Disponible():
    print(
        f"--------------Nombre de héros dipsonible: {Personnage_Dispo.count_documents({})}--------------"
    ) 
    for personnage in Personnage_Dispo.find(
        {}, {"_id": 0, "id": 0}
    ): 
        print(personnage)

def create_equipe():

    min_val = 1
    max_val = Personnage_Dispo.count_documents({})

    while True :
    # demander a l'utilisateur de choisir un personnage 
        choix_perso = input("Choissisez 3 personnages pour votre équipe :")
    # verifier si le choix est valide
        if isvalid_number(choix_perso,min_val, max_val ) is False:
            print(f"Veuillez entrez un nombre valide entre {min_val} et {max_val}")


        
    # stocker les personnages dans une équipe





def start_jeu(): 
    print("Lancement du jeu")
# demander un nom d'utilisateur valide
    username()
# lister les personnages disponible
    personnage_Disponible()
# Creer une équipe avec 3 personnages
    create_equipe()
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