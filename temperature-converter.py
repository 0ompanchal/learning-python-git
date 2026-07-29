

print("------------------------temperature Converter------------------------")
print("1. celcius to farhenheit.")
print("2. farhenheit to celcius.")
print("3. celcius to kelvin.")
print("4. kelvin to Celcius.")


User_Choice = int(input("Enter Your choice : "))
temperature = float(input("enter the temperature value :"))

if User_Choice == 1:
    ferhenheit = (temperature * 9/5) + 32
    print("The Temperature in farhenheit is L", ferhenheit,"C")

elif User_Choice == 2:
    celcius = (temperature - 32) * 5/9
    print("The Temperature in celcius is ", celcius ,"C")

elif User_Choice == 3:
    kelvin = temperature + 273.15
    print("the Temperature in kelvin is ", kelvin , "K")

elif User_Choice == 4:           
    celcius = temperature - 273.15               
    print("The Temperature in celcius is ", celcius , "C")

else:
    print("Ivalid choice by user , please select from the following choices :1,2,3,4.")


