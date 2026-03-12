from game import start_jeu, afficher_score, quitter_programme, choisir_option

def afficher_menu():
    print("1. Lancer le jeu")
    print("2. Afficher le tableau des scores")
    print("3. Quitter le programme")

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