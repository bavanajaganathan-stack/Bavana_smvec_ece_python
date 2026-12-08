##amt = float(input("Enter purchased amount: "))
##
##if amt > 10000:
##    discount = amt * 20 / 100
##elif amt >= 5000:
##    discount = amt * 10 / 100
##elif amt >= 2000:
##    discount = amt * 5 / 100
##else:
##    discount = 0
##
##final_bill = amt - discount
##
##print("Purchased amount:", amt)
##print("Discount amount:", discount)
##print("Final bill:", final_bill)
##

##eng=int(input("enter mark:"))
##math=int(input("enter mark:"))
##sci=int(input("enter mark:"))
##hin=int(input("enter mark:"))
##arab=int(input("enter mark:"))
##total=eng+math+sci+hin+arab
##avg=(eng+math+sci+hin+arab)/5
##print("total:",total)
##print("average:",avg)
##if 90<=avg<=100:
##    print("A")
##elif 80<= avg<=89:
##    print("B")
##elif 70<=avg<=79:
##    print("C")
##elif 50<=avg<=59:
##    print("E")
##else:
##    print("fail")
##    
  
##sal=int(input("enter salary:"))
##exp=int(input("enter yrsof exp:"))
##if exp > 10:
##    dis=sal * 20/100
##elif exp < 10:
##    dis=sal * 15/100
##elif exp < 5:
##    dis=sal * 10/100
##else:
##    dis=sal * 5/100
##bonus=sal *dis
##final=sal+bonus
##print("salary:",sal)
##print("final:",final)



age= int(input("Enter age: "))
ticket= int(input("Enter cost: "))

if age < 12:
    discount = age * 50 / 100
elif age < 25:
    discount = age * 20 / 100
elif age < 59:
    discount = 0
elif age > 60:
    discount = age * 30/100
else:
    print("no discount")
final=ticket-discount

print("after disxount:", final)

