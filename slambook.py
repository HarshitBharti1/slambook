# importing the module :)
import sys

# this function will be the first function to execute
def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts: ")), 5

    # we are getting initial number the user has/wants to insert
    #phonebook stuff
    
    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d details in the following order (ONLY):"% (i + 1))
        print("NOTE : * indicates mandatory fields")

print(".........................................................................................................................")

temp = []
for j in range(cols):
    #we have taken conditions of values of BANKS you have the money in
    #emails, phone numbers, EVEN YOUR DOG WE TOOK :)
    if j == 0:
        temp.append(str(input("Enter Name*: ")))

    #we need to check if the user has left the name empty as its mentioned that
    #numbers and name is important

    if temp[j] == '' or temp[j] == ' ':
        sys.exit
        "Name is a mandatory field. process exiting due to blank field..."
        #this willexit the process if a blank field is encountered

        if j == 1:
            temp.append(int(input("Enter number*: ")))
            #we dont need to check if the user has entered their number bc int automatically takes care of it :)
            #int values cannot accept a blank as that counts as a string

        if j == 2:
            temp.append(str(input("Enter e-mail address: ")))
        
        if temp[j] == '' or temp[j] == ' ':
            temp[j] = None

        if j == 3:
            temp.append(str(input("Enter date of your birth(dd/mm/yy): ")))
            #whatever the format the user enters dob in, it wont make a difference to the compiler
            #only while sreaching the user will have to enter the query
            if temp[j] == '' or temp[j] == ' ':
                #even if this field is left as blank, none will take place
                temp[j] = None
            
            if j == 4:
                temp.append(
                    str(input("Enter category(Family/Work/Others): "))
                    #even if this field is leeft as blank, none will take place
                )
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
                
                phone_book.append(temp)
                #by this step we are appending a list temp into a phone_Book
                #that means phone_book is 2d-ARAYY and temp is a 1d array

                print(phone_book)
                return phone_book
            
            def menu():
                # we created this simple function
                # code reisability & also for an interactive console
                # menu func will work only when callled
