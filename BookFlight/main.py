import csv
import airport

def register():
    attemp = 3
    Pattemp = 3
    usernameExist = []
    with open('userInform.csv', 'r') as Rfile:
        csv_reader = csv.reader(Rfile)
        for row in csv_reader:
            usernameExist.append(row[0])
    while attemp > 0:
        usernameInput = input('Enter username: ')
        if usernameInput in usernameExist:
            print(f'username already in use, please try another.\n{attemp} attemp left.')
            attemp -= 1
        else:
            while Pattemp > 0:
                passwordInput = input('Enter passsword: ')
                if len(passwordInput) < 4:
                    print('Password lenght under 4 characters. \nUse stronger password.')
                    Pattemp -= 1
                else:
                    userInput = [usernameInput, passwordInput]
                    with open('userInform.csv','a',newline='') as Afile:
                        csv_append = csv.writer(Afile)
                        csv_append.writerows([userInput])
                    break
            break

def login():
    attemp = 3
    with open('userInform.csv','r') as Rfile:
        csv_reader = csv.reader(Rfile)
        while attemp > 0:
            usernameInput = input('Enter username: ')
            passwordInput = input('Enter password: ')
            userInput = [usernameInput,passwordInput]
            if userInput in csv_reader :
                print('login.')
                mainPage(usernameInput)
                break
            else:
                print(f'wrong username or password.\n{attemp} attemp left.')
                attemp -= 1

def mainPage(username):
    print(f'you are in main page {username}.\nWhat you want boss.')
    status = int(input('Booked Flight(0)/ Review Ticket(1)/ Logout(2): '))
    if status == 0:
        airport.bookedFlight(username)
    elif status == 1:
        airport.reviewTicket(username)
    else:
        print('Logout.')

if __name__ == '__main__':
    status = int(input('Register(0)/ Login(1): '))
    if status == 0:
        register()
    else:
        login()