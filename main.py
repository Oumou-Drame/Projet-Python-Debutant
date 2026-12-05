from donnees_csv import symbole_existe_dans_csv
from supprimer import supprimer_action
from afficher import afficher_portfolio
def main():
    portfolio = {
    "AAPL": {"quantite": 5, "prix_achat": 180.0},
    "MSFT": {"quantite": 2, "prix_achat": 410.0},
}
    while True:
        afficher_menu()
        choix = int(input("Entrez votre choix ").strip())
        match choix : 
            case 1 : 
                print("Ajouter une action")
            case 2 : 
                supprimer_action(portfolio)
            case 3 : 
                  afficher_portfolio(portfolio)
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
