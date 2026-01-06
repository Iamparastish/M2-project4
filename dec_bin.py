decimal = int(input("ENTER A DECIMAL NUMBER :"))

binary = ""

if decimal == 0 :
    binary = "0"
else:
    while decimal > 0 :
        remainder = decimal % 2 
        binary = str(remainder) + binary 
        decimal = decimal // 2

print("THE BINARY NUMBER IS :", binary) 