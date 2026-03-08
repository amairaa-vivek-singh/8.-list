n = input("enter n space seperated numbers")
numbers =[]
for amairaa in n.split():
    numbers.append(int(amairaa))
    
for avi in numbers:
    if avi % 2 ==0:
        print(avi)