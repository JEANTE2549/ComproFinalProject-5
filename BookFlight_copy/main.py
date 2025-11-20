import csv
import air
import admin

'''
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
            if attemp == 0:
                contactAdmin()
        else:
            while Pattemp > 0:
                passwordInput = input('Enter passsword: ')
                if len(passwordInput) < 4:
                    print('Password lenght under 4 characters. \nUse stronger password.')
                    Pattemp -= 1
                    if Pattemp == 0:
                        contactAdmin()
                else:
                    userInput = [usernameInput, passwordInput]
                    with open('userInform.csv','a',newline='') as Afile:
                        csv_append = csv.writer(Afile)
                        csv_append.writerows([userInput])
                    break
            break
'''

def register():
    users = {}
    with open("userInform.csv", "r", newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 2:
                gmail, password = row
                users[gmail] = password

    register_attempt = 3
    print("=== REGISTER SYSTEM ===")
    while register_attempt > 0:
        gmail = input("Enter Gmail: ")
        if gmail in users:
            print("!Gmail already in use!")
            register_attempt -= 1
            print(f"เหลือโอกาสอีก {register_attempt} ครั้ง\n")
            continue
        password = input("Enter Password (ต้องมากกว่า 12 ตัว): ")
        if len(password) <= 12:
            print("Password must be more than 12 characters\n")
            continue
        users[gmail] = password
        with open("userInform.csv", "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for gmail, password in users.items():
                writer.writerow([gmail, password])
        print("Register Success")
        print(f"Welcome, {gmail}")
        return
    contactAdmin()

def login():
    attemp = 3
    with open('userInform.csv','r',newline='') as Rfile:
        csv_reader = csv.reader(Rfile)
        user_data = list(csv_reader)
        while attemp > 0:
            usernameInput = input('Enter username: ')
            passwordInput = input('Enter password: ')
            userInput = [usernameInput,passwordInput]
            if usernameInput == 'admin' and passwordInput == 'force':
                adminPage()
                break
            if userInput in user_data:
                print('login.')
                mainPage(usernameInput)
                break
            else:
                attemp -= 1
                print(f'wrong username or password.\n{attemp} attemp left.')
                if attemp == 0:
                    contactAdmin()
                    
def contactAdmin():
    with open('adminReport.csv','r') as Rfile:
        csv_reader = csv.reader(Rfile)
        for row in csv_reader:
            for i in row:
                i = int(i)
                i += 1
                i = str(i)
                with open('adminreport.csv','w',newline='') as Wfile:
                    csv_writer = csv.writer(Wfile)
                    csv_writer.writerows(i)

def adminPage():
        print(f'you are in admin page.')
        status = int(input('Report(0)/ Add Flight(1)/ view all tickets(2)/ Logout(3): '))
        if status == 0:
            admin.report()
        elif status == 1:
            admin.addPage()
        elif status == 2:
            admin.readTicket()
        else:
            print('logout.')

def mainPage(username):
    print(f'you are in main page {username}.')
    status = int(input('Booked Flight(0)/ Review Ticket(1)/ Logout(2): '))
    page = air.Bin(username)
    if status == 0:
        page.bookedFlight()
    elif status == 1:
        page.reviewTicket()
    else:
        print('Logout.')

if __name__ == '__main__':
    status = int(input('Register(0)/ Login(1): '))
    if status == 0:
        register()
    else:
        login()