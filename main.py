
from management import (
    add_equipement,
    delete_equipement,
    updat_equipement_quantity,
    load_equipements
)

from display import (
    search_equipement,
    display_most_available,
    display_equipements,
    display_category,
    save_equipements
)
def display_menu():
    print("========== LABORATORY MANAGEMENT MENU ==========")
    print("1. Ajouter un équipement")
    print("2. Supprimer un équipement")
    print("3. Rechercher un équipement")
    print("4. Afficher l'équipement le plus disponible")
    print("5. Afficher tous les équipements")
    print("6. Modifier la quantité disponible")
    print("7. Afficher la catégorie dominante")
    print("0. Quitter")
    print("=================================================")


def main():
    load_equipements()
   
    while True:
        
        display_menu()
        choice = input("Enter your choice: ")

        match choice:

            case "1":
                equipment_id = input("Enter Code équipement: ")
                name = input("Enter Nom de l'appareil: ")
                category = input("Enter Catégorie: ")
                quantity = int(input("Enter Nombre disponible: "))
                condition = input("Enter l'état: ")
                last_check = input("Enter date du dernier contrôle: ")

                equipment = {
                    "equipment_id": equipment_id,
                    "name": name,
                    "category": category,
                    "quantity": quantity,
                    "condition": condition,
                    "last_check": last_check
                }

                add_equipement(equipment)

            case "2":
                equipment_id = input("Enter Code équipement: ")
                delete_equipement(equipment_id)

            case "3":
                equipment_id = input("Enter Code équipement: ")
                search_equipement(equipment_id)

            case "4":
                
                display_most_available()

            case "5":
               
                display_equipements()
    


            case "6":
                equipment_id = input("Enter Code équipement: ")
                change = int(input("Enter le changement de quantité: "))
                updat_equipement_quantity(equipment_id, change)

            case "7":
              
                display_category()

            case "0":
                save_equipements()
                print("Goodbye!")
                break

            case _:
                print("Invalid choice")


main()