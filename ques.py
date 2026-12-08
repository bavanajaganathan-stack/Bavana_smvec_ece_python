w=input()
result= " "
for ch in w:
    if 'a'<= ch<='z':
        result+= chr(ord(ch)-32)
    elif 'A'<= ch<= 'Z':
        result+=chr(ord(ch)+32)
    else:
        result+= ch
print(result)
