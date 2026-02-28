age=input("veuillez saisir l'age : ")
ages=int(age)

if(ages>=0 and ages<=12):
    print("tu a un enfant")
elif(ages>=13 and ages<=17):
    print ("tu a un adolescent")
elif(ages>=18 and ages<=64):
    print("tu a adulte")
elif(ages>64):
    print("tu a senior")
else:
    print("impossible")