import random
import time as t

print("Welcome to the Random Password Generator")
print()

while True:

    t.sleep(2)
    print(''' Select the option from the below :
             1 : To generate a password
             2 : To exit''')
    print()
    
    choice = int(input("Enter your choice : "))
    print()

    if choice == 1:
        enter = int(input("Enter the length of password that you want to choose : "))
        print()
        ran = ("12edfbnsfgifghrtrydrutyuihytjuirtytsfgmfghaieebcibefr457"
                  "12354678670poiuuyiytutytrweqasdfgtgfgogjhjkfdhjhkjlmnbbv"
                  "vzzyalyudwvtyf26re7wbjccvgkudsagfssdgthghsdgtsdghtgagrah"
                  "j8347465874478gbhepdgadfgdgrghdgth3dbjiwdiusahabue6!@#RF"
                  "FEe#$$$$eeERRRGG$wWfgejwhfhruythreibfreutyruhfruythtWWDD"
                  "ASQWERTYUUIOPLKJHGFADSZCXVBNMNBVCZXSGWYEUIWUDHSPAWQP")
        
        a = "".join(random.choices(ran, k=enter))
        print("Here is your Randomly Generated password : ")
        print()
        print(a)
        print()

    elif choice  == 2:
        print("Thank you for using the Random Password Generator")
        print()
        break

    else:
        print("Invalid choice. Please try again.")
        print()
        
    
