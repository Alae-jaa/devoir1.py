contacts = ["Bouchra", "Ahmed", "Sara"]

while True:
    print(" MENU ")
    print("1- Ajouter un contact")
    print("2- Afficher les contacts")
    print("3- Quitter")
    
    choix = input("Choisissez une option : ")

    if choix == "1":
        nom = input("Entrez le nom du contact : ")
        contacts.append(nom)
    elif choix == "2":
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. {contact}")
    elif choix == "3":
        break
    else:
        print("Option invalide.")