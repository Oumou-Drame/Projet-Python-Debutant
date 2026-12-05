def main():
    while True:
        afficher_menu()
        choix = int(input("Entrez votre choix ").strip())
        match choix : 
            case 1 : 
                print("Ajouter une action")
            case 2 : 
                print("Supprimer une action")
            case 3 : 
                  print("3. Afficher le portfolio")
            case 4 : 
                print("4. Afficher les performances")
            case 5 : 
                  print("5. Quitter")
                  break
            case _ : 
                print("Choix invalide")
                
            



def afficher_menu():
    print("----------------------- Gestion de Portfolio----------------------------")
    print("1. Ajouter une action")
    print("2. Supprimer une action")
    print("3. Afficher le portfolio")
    print("4. Afficher les performances")
    print("5. Quitter")

main()
