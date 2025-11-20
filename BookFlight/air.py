import datetime
import csv
from main import mainPage, contactAdmin

def selectedSeat(sessionSeatSelected):
    ROWS = range(1, 11)
    SEATS = ['A', 'B', 'C', 'D', 'E', 'F']
    selectedSeat = set()
    with open('ticketinform.csv', 'r', newline='') as Rfile:
        csv_reader = csv.reader(Rfile)
        for row in csv_reader:
            if row:
                selectedSeat.add(row[7])
    allTakenSeat = selectedSeat.union(sessionSeatSelected)
    print("\n--- Please Select a Seat ---")
    print("O = Available, X = Taken")
    print("      A B C   D E F")
    print("    -------------------")
    for r in ROWS:
        row_str = f"{r:>2} |  "
        for s in SEATS:
            seat_id = f"{r}{s}"
            if seat_id in allTakenSeat:
                row_str += "X "
            else:
                row_str += "O "
            
            if s == 'C':
                row_str += "  "
        print(row_str)
    while True:
        seatChoice = input('Enter seat (eg. 4A):').upper().strip()
        if not(1< len(seatChoice) < 4):
            print('Incorrect format.')
            continue
        numChoice = int(seatChoice[:-1])
        charChoice = (seatChoice[-1])
        if numChoice not in ROWS or charChoice not in SEATS:
            print('Seat not in range.')
        else:
            if seatChoice in allTakenSeat:
                print(f'seat {seatChoice} have been selected already.\n Please select another.')
            else:
                print(f'{seatChoice} selected fin.')
                return seatChoice

class Bin:
    def __init__(self, username):
        self.username = username

    def bookedFlight(self):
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
            if returnDay < departureDay:
                    print("Return date cannot be before departure date.")
                    mainPage(self.username)
                    return 
        uniqueSeat = set()
        for i in range(numberTicket):
            ticketDetail = []
            ticketDetail.extend([self.username,origin,destination,departureDay,returnDay])
            print(f'passenger {i+1} detail.')
            nameInput = input(f'Enter Name and Surname: ')
            age = int(input(f'Enter age: '))
            role = 'Adult' if age >= 18 else 'Kid'
            roles.append(role)
            seat = selectedSeat(uniqueSeat)
            uniqueSeat.add(seat)
            ticketDetail.extend([nameInput,age,seat])
            Tickets.append(ticketDetail)
        
        if 'Adult' not in roles:
            print('You need adult to go with you atleast 1 person.')
        else:
            for ticket in Tickets:
                with open('ticketInform.csv','a',newline='') as Afile:
                    csv_append = csv.writer(Afile)
                    csv_append.writerows([ticket])
            print('Finished booked.')
        mainPage(self.username)

    def reviewTicket(self):
        try:
            ticketAv = False
            with open("ticketinform.csv", 'r', newline='') as Rfile:
                csv_reader = csv.reader(Rfile)
                for row in csv_reader:
                    if self.username == row[0]:
                        print(row)
                        ticketAv = True
                if not ticketAv :
                        print('Ticket not found.')
                        contactAdmin()

        except FileNotFoundError:
            print("ticketinfrom.csv not found")
            return
        except KeyError:
            print("In ticketinfrom.csv there is no column 'username'")
            return