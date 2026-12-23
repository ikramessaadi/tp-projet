
from data import equipements
from management import existe


def search_equipement(equipement_id):
  
    v = existe(equipement_id)

    if v == -1:
        print("L'equipement n'existe pas")
    else:
        print("equipment_id :", equipements[v]["equipment_id"])
        print("name:", equipements[v]["name"])
        print("category:", equipements[v]["category"])
        print("quantity:", equipements[v]["quantity"])
        print("condition:", equipements[v]["condition"])
        print("last_check:", equipements[v]["last_check"])


def display_most_available():
    
    if len(equipements) == 0:
        print("La liste est vide")
    else:
        maximum = equipements[0]["quantity"]

        for i in range(len(equipements)):
            if equipements[i]["quantity"] > maximum:
                maximum = equipements[i]["quantity"]

        print("Les equipements les plus disponibles:")

        for i in range(len(equipements)):
            if equipements[i]["quantity"] == maximum:
                print("ID:", equipements[i]["equipment_id"])
                print("Name:", equipements[i]["name"])
                print("Quantity:", equipements[i]["quantity"])
                print("------------------------")


def display_equipements():
    
    if len(equipements) == 0:
        print("La liste est vide")
    else:
        for i in range(len(equipements)):
            print("equipment_id:", equipements[i]["equipment_id"])
            print("name:", equipements[i]["name"])
            print("category:", equipements[i]["category"])
            print("quantity:", equipements[i]["quantity"])
            print("condition:", equipements[i]["condition"])
            print("last_check:", equipements[i]["last_check"])
            print("------------------------")


def display_category():
    
    if len(equipements) == 0:
        print("La liste est vide")
    else:
        category = []

        for i in range(len(equipements)):
            if equipements[i]["category"] not in category:
                category.append(equipements[i]["category"])

        nb = []

        for nom in category:
            p = 0

            for i in range(len(equipements)):
                if equipements[i]["category"] == nom:
                    p += 1

            nb.append(p)

        maximum = max(nb)

        print("La categorie dominante:")

        for i in range(len(category)):
            if nb[i] == maximum:
                print("Category:", category[i])
                print("Nombre d'equipements:", nb[i])


def save_equipements():
   
    with open("equipements.txt", "w", encoding="utf-8") as f:
        for equipement in equipements:
            line = f"{equipement['equipment_id']},{equipement['name']},{equipement['category']},{equipement['quantity']},{equipement['condition']},{equipement['last_check']}\n"
            f.write(line)