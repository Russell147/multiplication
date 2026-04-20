def Table():
    number = int(input("Enter your number: "))
    
    for i in range(1, 21):
        print(f"{number} x {i} = {number * i}")

Table()