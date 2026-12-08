n = int(input("Enter a number: "))

n = n + 1

while True:
    temp = n
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    if n == rev:
        print("Next palindrome =", n)
        break

    n = n + 1
    
