import datetime
import csv
from main import mainPage

def bookedFlight(username):
    roles = []
    Tickets = []
    numberTicket = int(input('Enter number of ticket: '))
    origin = input('Enter origin: ')
    destination = input('Enter Destination: ')
    way = int(input('One-Way(0)/ Round-Trip(1): '))
    if way == 0:
        departure = input('Departure date (DD-MM-YYYY): ')
        input_format = "%d-%m-%Y"
        departureDay = datetime.datetime.strptime(departure, input_format).date()
        returnDay = None
    else:
        departure = input('Departure date (DD-MM-YYYY): ')
        returnD = input('Return date (DD-MM-YYYY): ')
        input_format = "%d-%m-%Y"
        departureDay = datetime.datetime.strptime(departure, input_format).date()
        returnDay = datetime.datetime.strptime(returnD, input_format).date()

    while numberTicket > 0:
        ticketDetail = []
        ticketDetail.extend([username,origin,destination,departureDay,returnDay])
        nameInput = input(f'Enter Name ans Surname: ')
        age = int(input(f'Enter age: '))
        if age > 18:
            role = 'Adult'
        else:
            role = 'Kid'
        roles.append(role)
        ticketDetail.extend([nameInput,age])
        Tickets.append(ticketDetail)
        numberTicket -= 1

    if 'Adult' not in roles:
        print('You need adult to go with you atleast 1 person.')
    else:
        for ticket in Tickets:
            with open('ticketInform.csv','a',newline='') as Afile:
                csv_append = csv.writer(Afile)
                csv_append.writerows([ticket])
        print('Finished booked.')
    mainPage(username)
    
def reviewTicket(username):
    user = []
    with open('ticketInform.csv','r') as Rfile:
        csv_reader = csv.reader(Rfile)
        for row in csv_reader:
            user.append(row[0])
            if username not in user:
                print('Didn\'t find ticket.')
            else:
                print(row)
    mainPage(username)