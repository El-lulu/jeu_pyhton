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

def choisir_option_valid(min_val, max_val, message):

    print(message)

    choix = input("Entrez un choix :") 


def main():
    #afficher menu 
    afficher_menu()
    # demander de choisir
    choix_utilisateur = choisir_option_valid(1,3, "Veuillez Choisir une option !") 
    # lancer choix 1
    start_jeu()
    # lancer choix 2
    afficher_score()
    # lancer choix 3
    quitter_jeu()
    
main()