a = float(input("Entrez le premier nombre : "))
b = float(input("Entrez le deuxième nombre : "))

print("\nChoisissez une opération :")
print("1 : addition\n2 : soustraction\n3 : multiplication\n4 : division")
choix = input("Votre choix (1/2/3/4) : ")

if choix == '1':
    print(f"Résultat : {a + b}")
elif choix == '2':
    print(f"Résultat : {a - b}")
elif choix == '3':
    print(f"Résultat : {a * b}")
elif choix == '4':
    if b != 0:
        print(f"Résultat : {a / b}")
    else:
        print("Erreur : Division par zéro impossible.")
else:
    print("Choix invalide.")