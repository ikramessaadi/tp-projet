from data import equipements 

def add_equipement(equipement):
    for i in equipements :
        if i["equipment_id"]==equipement["equipment_id"]:
            print("impossible d'ajoute ce equipement")
            return
    equipements.append(equipement)
    print("l'equipement est ajoute")

def existe(equipement_id):
    for i in range(len(equipements)):
        if equipements[i]["equipment_id"]==equipement_id:
            return i
    return -1

def delete_equipement(equipement_id): 
    v=existe(equipement_id)
    if v==-1:
        print("l'equipement n'existe pas")
    else:
        equipements.pop(v)
        print("l'equipement est supprime")

def updat_equipement_quantity(equipement_id,quantity):
    for equipement in equipements :
        if equipement["equipment_id"] == equipement_id:
            if not isinstance(quantity, int) or quantity <= 0:
                print("impossible le nombre disponible est negatif .")
                return
            equipement["quantity"] = quantity
            print("le nombre d'equipement est modifie .")
            return  
    print("equipement n'exsiste pas .")

            
def load_equipements():
    
        with open("equipements.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        if len(lines) > 0:
            equipements.clear()

            for line in lines:
                data = line.strip().split(",")

                if len(data) == 6:
                    equipement = {
                        "equipment_id": data[0],
                        "name": data[1],
                        "category": data[2],
                        "quantity": int(data[3]),
                        "condition": data[4],
                        "last_check": data[5]
                    }

                    equipements.append(equipement)

    