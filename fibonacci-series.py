number = int(input("Enter A number of fibonacci series you want to print :"))
if number<=0:
    print("please enter pitive integer ")
else :
    a= 0
    b= 1 
    # used these var to store first two fibonacci numbers
    counter = 0
    #Thir variable will keep track of how many numbers have been printed
    print("Fibonacci series :")
    while  counter < number:
        print(a)
        
        c = a + b 
        a = b 
        b= c
        counter = counter + 1 




