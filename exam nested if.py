attendance=input("do u have attendance over 75? (yes/no):")
hall=input("do u have hall ticket? (yes/no):")
id=input("do u have id card? (yes/no):")
if hall=="yes":
    if attendance=="yes":
        if id=="yes":
            print("entry allowed")
        else:
            print("bring id card")
    else:
        print(" bring hall ticket")
else:
    print("get lost")
      
