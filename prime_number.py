

number = int(input("enter a number You want to check if it is prime or not :"))
if number <= 1 :
    print(f"{number} is not a prime number")

else:
    number_is_prime = True

    for i in range(2,number):
        if number % i == 0:
            number_is_prime = False
            break 
    
    if number_is_prime:
        print(f"{number} is a prime number")    
    else:
        print(f"{number} is not prime number"  )



