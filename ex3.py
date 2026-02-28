truepassword="python123"

password=input("veuillez saisir le mot de passe : ")
passwords=str(password)
while(passwords!=truepassword):
    print("mot de passe incorrecte ")
    passwords=input("resaisir le mot de passe : ")

print("le mot de passe est valide")