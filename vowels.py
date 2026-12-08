##a=input()
##found=False
##for ch in a:
##    if a.count(ch)==1:
##        print(ch)
##        found=True
##        break
##if not found:
##     print("no unique character")


##s = input("Enter a string: ")
##
##result = ""
##
##for i in s:
##    if i not in result:
##        result = result + i
##
##print("After removing duplicates:", result)


##s = input("Enter a string: ")
##
##result = ""
##
##for i in s:
##    if i.isupper():
##        result = result + i.lower()
##    else:
##        result = result + i.upper()
##
##print(result)


##
##s = input("Enter a string: ")
##
##letters = 0
##digits = 0
##special = 0
##spaces = 0
##
##for i in s:
##    if i.isalpha():
##        letters += 1
##    elif i.isdigit():
##        digits += 1
##    elif i == " ":
##        spaces += 1
##    else:
##        special += 1
##
##print("Letters:", letters)
##print("Digits:", digits)
##print("Spaces:", spaces)
##print("Special characters:", special)

##s = input("Enter your name: ")
##
##words = s.split()
##k=""
##for i in words:
##    k+=i[0].upper()+"."
##print(k[:-1])


##
##s=input()
##m=s.split()
##for i in m:
##    print(i[::-1],end=" ")

##
##s = input("Enter a sentence: ")
##
##words = s.split()
##
##longest = ""
##for i in words:
##    if len(i) > len(longest):
##        longest = i
##
##print("Longest word:", longest)

s = input("Enter a string: ")

max_count = 0
ch = ""

for i in s:
    if s.count(i) > max_count:
        max_count = s.count(i)
        ch = i

print(ch)













