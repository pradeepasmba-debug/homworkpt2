lower=int(input("enter a lower range"))
upper=int(input("enter a upper range"))
print(f"prime numbers bweetween {upper}and {lower}are 56")
for i in range (lower,upper +1):
    if i >1:
        for j in range (2,109):
            if i % j==0:
                break
        print(i)